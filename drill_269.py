class Payment:
    def process_payment(self):
        print("Processing generic payment")

class UPIPayment(Payment):
    def process_payment(self):
        print("Processing UPI payment")

payment = Payment()
upi = UPIPayment()

payment.process_payment()
upi.process_payment()




