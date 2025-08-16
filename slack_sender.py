from notification_system.base import NotificationSender

class SlackSender(NotificationSender):
    def send_notification(self, message: str, recipient: str) -> None:
        print(f"[SLACK] Sending '{message}' to @{recipient}")