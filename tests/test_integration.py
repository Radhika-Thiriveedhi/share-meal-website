import pytest
from datetime import datetime, timedelta
from app import create_app
from storage.json_storage import storage
from services.auth_service import AuthService
from services.donation_service import DonationService
from services.request_service import RequestService
from services.volunteer_service import VolunteerService
from services.analytics_service import AnalyticsService
from config import Config

def test_complete_food_redistribution_lifecycle(test_storage, test_data_dir):
    """
    End-to-End Integration Test:
    Simulates complete 8-stage food redistribution pipeline:
    1. Donor Registration -> Admin Verification
    2. Surplus Donation Published -> Available
    3. Receiving Org Registration -> Admin Verification
    4. Receiving Org Requests 30 portions -> Request Received
    5. Donor Approves Request -> Quantity Reserved (30 reserved, 20 available)
    6. Volunteer Claims Task -> Volunteer Assigned
    7. Volunteer Confirms Pickup -> Picked Up
    8. Volunteer Confirms Delivery -> Delivered
    9. Org Confirms Receipt -> Receipt Confirmed & Completed
    10. Analytics dynamically updates distributed volume
    """
    now = datetime.utcnow()

    # Step 1: Register and Verify Donor
    d_ok, d_msg, donor = AuthService.register_user(
        email="grandbistro@culinary.com",
        password="SecurePass@123",
        name="Chef Antoine",
        role="donor",
        phone="555-0199",
        address="100 Grand Ave",
        city="Metropolis",
        postal_code="94105",
        org_name="Le Grand Bistro",
        org_type="restaurant",
        license_number="REST-2026-99"
    )
    assert d_ok is True
    storage.update(Config.USERS_FILE, donor["id"], {"verification_status": "verified", "is_verified": True})

    # Step 2: Donor Publishes 50 Portions of Cooked Stew
    donation_input = {
        "food_name": "Braised Beef & Root Vegetable Stew",
        "food_category": "cooked_meals",
        "quantity_published": 50,
        "unit": "portions",
        "preparation_datetime": (now - timedelta(hours=1)).isoformat()[:16],
        "collection_deadline": (now + timedelta(hours=6)).isoformat()[:16],
        "storage_conditions": "hot_held",
        "packaging_condition": "food_grade_containers",
        "pickup_address": "100 Grand Ave (Rear Kitchen Dock)",
        "pickup_instructions": "Ring buzzer at Dock B",
        "allergens": ["Celery"],
        "special_handling_notes": "Maintain 60°C or thermal box transport"
    }
    don_ok, don_err, donation = DonationService.create_donation(donor["id"], donation_input)
    assert don_ok is True
    assert donation["status"] == "available"
    assert donation["quantity_available"] == 50.0

    # Step 3: Register and Verify Charity Organization
    o_ok, o_msg, org = AuthService.register_user(
        email="hopehaven@shelter.org",
        password="SecurePass@123",
        name="Clara Oswald",
        role="organization",
        phone="555-0288",
        address="450 6th Street",
        city="Metropolis",
        postal_code="94103",
        org_name="Hope Haven Shelter",
        org_type="shelter",
        tax_id="EIN-88219-0"
    )
    assert o_ok is True
    storage.update(Config.USERS_FILE, org["id"], {"verification_status": "verified", "is_verified": True})

    # Step 4: Organization Requests 30 Portions
    req_ok, req_msg, request = RequestService.create_request(
        organization_id=org["id"],
        donation_id=donation["id"],
        quantity_requested=30,
        urgency="urgent",
        intended_beneficiaries="Shelter evening dinner (approx 30 families)"
    )
    assert req_ok is True
    assert request["status"] == "pending"

    # Step 5: Donor Approves Request (Reservations Recalculated)
    app_ok, app_msg = RequestService.approve_request(request["id"], donor["id"])
    assert app_ok is True

    # Validate Reservation Logic
    updated_donation = DonationService.get_donation_by_id(donation["id"])
    assert updated_donation["quantity_reserved"] == 30.0
    assert updated_donation["quantity_available"] == 20.0
    assert updated_donation["status"] in ["confirmed", "partially_fulfilled"]

    # Step 6: Register and Verify Volunteer Courier
    v_ok, v_msg, volunteer = AuthService.register_user(
        email="driver.sam@volunteers.org",
        password="SecurePass@123",
        name="Samuel Green",
        role="volunteer",
        phone="555-0377",
        address="12 Elm St",
        license_number="DL-NV-98218"
    )
    assert v_ok is True
    storage.update(Config.USERS_FILE, volunteer["id"], {"verification_status": "verified", "is_verified": True})

    # Volunteer Claims Dispatch Task
    claim_ok, claim_msg = VolunteerService.accept_task(request["id"], volunteer["id"])
    assert claim_ok is True

    req_after_claim = RequestService.get_request_by_id(request["id"])
    assert req_after_claim["status"] == "volunteer_assigned"
    assert req_after_claim["volunteer_id"] == volunteer["id"]

    # Step 7: Volunteer Confirms Pickup at Donor Address
    pickup_ok, pickup_msg = VolunteerService.confirm_pickup(
        request_id=request["id"],
        volunteer_id=volunteer["id"],
        pickup_notes="Picked up 2 large thermal Cambro containers. Temp tested: 65°C."
    )
    assert pickup_ok is True
    req_after_pickup = RequestService.get_request_by_id(request["id"])
    assert req_after_pickup["status"] == "picked_up"

    # Step 8: Volunteer Delivers Food to Receiving Organization
    deliv_ok, deliv_msg = VolunteerService.confirm_delivery(
        request_id=request["id"],
        volunteer_id=volunteer["id"],
        delivery_notes="Delivered to Hope Haven kitchen supervisor. Unloaded into kitchen."
    )
    assert deliv_ok is True
    req_after_deliv = RequestService.get_request_by_id(request["id"])
    assert req_after_deliv["status"] == "delivered"

    # Step 9: Receiving Organization Inspects & Confirms Food Receipt
    confirm_ok, confirm_msg = RequestService.confirm_receipt(
        request_id=request["id"],
        organization_id=org["id"],
        rating=5,
        feedback="Excellent hot stew, packaged securely, fed 32 shelter residents."
    )
    assert confirm_ok is True
    req_completed = RequestService.get_request_by_id(request["id"])
    assert req_completed["status"] == "receipt_confirmed"

    # Step 10: Verify Analytics & Distributed Quantity Update
    metrics = AnalyticsService.get_summary_metrics()
    assert metrics["total_distributed"] == 30.0
    assert metrics["completed_collections"] == 1
    assert metrics["co2_saved_kg"] > 0
