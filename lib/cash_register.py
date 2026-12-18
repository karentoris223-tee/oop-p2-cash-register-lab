#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self._discount = 0
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    if type(value) is not int or value < 0 or value > 100:
      print("Not valid discount")
      return
    self._discount = value

  def add_item(self, item, price, quantity=1):
    line_total = price * quantity
    self.total = round(self.total + line_total, 2)

    for _ in range(quantity):
      self.items.append(item)

    self.previous_transactions.append({
      "item": item,
      "price": price,
      "quantity": quantity,
    })

  def apply_discount(self):
    if self.discount == 0 or not self.previous_transactions:
      print("There is no discount to apply.")
      return

    self.total = round(self.total * (100 - self.discount) / 100, 2)
    self.previous_transactions.pop()

    if self.total.is_integer():
      display_total = str(int(self.total))
    else:
      display_total = f"{self.total:.2f}".rstrip("0").rstrip(".")
    print(f"After the discount, the total comes to ${display_total}.")

  def _remove_items(self, item, quantity):
    removed = 0
    for index in range(len(self.items) - 1, -1, -1):
      if removed == quantity:
        break
      if self.items[index] == item:
        self.items.pop(index)
        removed += 1

  def void_last_transaction(self):
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    transaction = self.previous_transactions.pop()
    line_total = transaction["price"] * transaction["quantity"]
    self.total = round(self.total - line_total, 2)
    if abs(self.total) < 0.005:
      self.total = 0.0
    self._remove_items(transaction["item"], transaction["quantity"])
