from payment import Payment


class Upi(Payment):

    def pay(self):
        print("payed through UPI")