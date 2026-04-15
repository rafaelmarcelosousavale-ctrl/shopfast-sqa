class PaymentService:

    def apply_coupon(self, user, cart, coupon):
        self._ensure_valid_coupon(coupon)
        self._ensure_sufficient_balance(user, cart)

        discount = self._calculate_discount(cart.total, coupon)
        return self._calculate_final_value(cart.total, discount)

    def _ensure_valid_coupon(self, coupon):
        if coupon is None or not coupon.is_valid():
            raise ValueError("Invalid coupon")

    def _ensure_sufficient_balance(self, user, cart):
        if user.balance < cart.total:
            raise ValueError("Insufficient balance")

    def _calculate_discount(self, total, coupon):
        return total * (coupon.percentage / 100)

    def _calculate_final_value(self, total, discount):
        return total - discount