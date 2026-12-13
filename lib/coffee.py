#!/usr/bin/env python3

class Coffee:
    """A coffee sold by the bookstore."""

    SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        # Default used if the size passed in is rejected by the setter
        self._size = None
        self.size = size
        self.price = price

    @property
    def size(self):
        """Cup size: Small, Medium, or Large."""
        return self._size

    @size.setter
    def size(self, value):
        # Only store a listed size; otherwise keep the current value
        if value in self.SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Leave a tip, which adds 1 to the price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1
