from notification_system.sms_sender import SMSSender
from notification_system.push_sender import PushNotificationSender
from notification_system.email_sender import EmailSender
from notification_system.slack_sender import SlackSender

def send_message(sender, message, recipient):
    sender.send_notification(message, recipient)

if __name__ == "__main__":
    email = EmailSender()
    sms = SMSSender()
    push = PushNotificationSender()
    slack = SlackSender()

    send_message(email, "Welcome to our service!", "Alice")
    send_message(sms, "Your otp is 123456", "Bob")
    send_message(push, "You have a new message", "charlie")
    send_message(slack, "Welcome to our service!", "vedant")
