class Calculator:
    def add(self, x, y):
        return x+y

    def divide(self, x, y):
        if y == 0:
            raise ZeroDivisionError
        return x/y
    def is_prime(self, x):
        if x % 2 == 0:
            return True
        return False