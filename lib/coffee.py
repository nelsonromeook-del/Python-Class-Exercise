class Coffee:
    VALID_SIZES = ["Small", "Medium", "Large"]

    def __init__(self, size, price):
        # Validate size
        if size in self.VALID_SIZES:
            self._size = size
        else:
            print("size must be Small, Medium, or Large")
            self._size = "Medium"  # default size
        self._price = price

    # Property for size
    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    # Property for price
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = value

    # Method to tip (increase price by 1)
    def tip(self):
        print("This coffee is great, here’s a tip!")
        self._price += 1