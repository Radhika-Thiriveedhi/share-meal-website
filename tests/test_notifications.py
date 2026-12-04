from services.notification_service import NotificationService


def test_notification_unread_and_mark_all_read(test_data_dir):
    NotificationService.send_notification(
        user_id="user_n1",
        title="Pickup Ready",
        message="Your donation request was approved.",
        notif_type="success",
        link="/org/requests"
    )
    assert NotificationService.get_unread_count("user_n1") == 1

    NotificationService.mark_all_as_read("user_n1")
    assert NotificationService.get_unread_count("user_n1") == 0
