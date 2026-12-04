# ShareMeal — Food Safety & Regulatory Compliance Standard

Food rescue operations must prioritize public health, thermal discipline, allergen traceability, and legal compliance. ShareMeal enforces strict digital and physical safety gates at every step of the surplus redistribution workflow.

---

## 1. Legal Protection: Good Samaritan Food Donation Act

Under the federal **Bill Emerson Good Samaritan Food Donation Act** (42 U.S. Code § 1791) and aligned state statutes:
- Donors and non-profit gleaners are shielded from civil and criminal liability arising from the nature, age, packaging, or condition of apparently wholesome food donated in good faith.
- Exceptions apply strictly in cases of gross negligence or intentional misconduct.
- To maintain liability protection, donors and receiving organizations must adhere to standard time and temperature controls outlined below.

---

## 2. Food Classification & Mandatory Information

Every donation listing on ShareMeal must capture:

1. **Food Category**:
   - `cooked_meals`: Hot prepared food, casseroles, stews, soups, banquets.
   - `bakery_bread`: Bread, bagels, rolls, pastries, dry baked goods.
   - `fresh_produce`: Raw uncut vegetables, whole fruits, greens.
   - `packaged_groceries`: Shelf-stable canned items, pasta, grains, dry cereals.
   - `dairy_chilled`: Pasteurized milk, yogurt, hard/soft cheeses.
   - `beverages`: Sealed juices, milk alternatives, bottled water.

2. **Preparation / Packaged Date & Time**:
   - Must be within acceptable culinary freshness windows.
   - Cooked hot foods must have been prepared or hot-held on the day of donation.

3. **Collection Deadline**:
   - Maximum window is 72 hours from preparation.
   - Perishable cooked meals must be collected within 4–6 hours unless rapidly blast-chilled to 4°C (40°F) or below.

4. **Storage Condition Specification**:
   - `room_temperature`: 15°C to 22°C (Ambient, dry, ventilated).
   - `refrigerated`: 0°C to 4°C (32°F to 40°F).
   - `frozen`: -18°C or below (0°F).
   - `hot_held`: 60°C or above (140°F).

5. **Packaging Requirements**:
   - Must be food-grade, clean, and covered or sealed.
   - High-risk items must be transported in insulated Cambro boxes or thermal cooler bags with ice packs or hot packs.

6. **Allergen Disclosures (The Big 9)**:
   - Donors must explicitly flag allergens: Milk, Eggs, Fish, Crustacean Shellfish, Tree Nuts, Peanuts, Wheat/Gluten, Soybeans, Sesame.

---

## 3. The 4-Hour / 2-Hour Temperature Rule (Danger Zone)

The **Temperature Danger Zone** is defined as **4°C to 60°C (40°F to 140°F)**, where rapid bacterial proliferation can occur.

| Time in Danger Zone | Operational Action |
| :--- | :--- |
| **0 to 2 Hours** | Safe for immediate transport or consumption, or rapid refrigeration. |
| **2 to 4 Hours** | Must be consumed immediately upon delivery; cannot be re-chilled or saved. |
| **Greater than 4 Hours** | **UNSAFE / MUST BE DISCARDED**. The listing must be cancelled or quarantined. |

---

## 4. Digital Quarantine & Incident Reporting

ShareMeal features an instantaneous quarantine protocol:
1. If a volunteer courier, charity supervisor, or donor detects signs of spoilage, container damage, or temperature failure, they can click **Report Safety Concern**.
2. Submitting this report **immediately locks the donation listing**:
   - The status switches to `safety_review`.
   - All pending requests are frozen.
   - No volunteer can accept or proceed with pickup.
   - The platform administrator receives an urgent alert.
3. An authorized platform administrator reviews the incident log, inspects photos or notes, contacts the parties, and formally records an outcome (`discarded_cancelled` or `cleared_safe`).

---

## 5. Explicit Compliance Notice

> **Important**: ShareMeal does NOT certify or claim that food is safe based solely on self-reported donor information. All participants must follow local public health ordinances, maintain clean storage containers, verify holding temperatures with calibrated digital food thermometers, and inspect every shipment upon arrival.
