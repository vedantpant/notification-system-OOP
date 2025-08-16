from abc import ABC, abstractmethod

class NotificationSender(ABC):
    def send_notification(self,message: str, recipient: str) -> None:
        pass