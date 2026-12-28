class Notification:
    def __init__(self, message):
        self.message = message
    def send(self): 
        print(f"Sending generic notification: {self.message}")

class EmailNotification(Notification):
    def send(self):
        super().send()
        print("Email notification sent!")

class SMSNotification(Notification):
    def send(self):
        super().send()
        print(f"SMS notification sent!")

email = EmailNotification("Welcome to our platform!")
sms = SMSNotification("Your OTP is 1234")

email.send()
sms.send()

        