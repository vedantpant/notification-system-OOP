from notification_system.base import NotificationSender

class PushNotificationSender(NotificationSender):
    def send_notification(self, message: str, recipient: str) -> None:
        print(f"[PUSH] Sending '{message}' to {recipient}'s app")

