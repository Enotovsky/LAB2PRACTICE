class Vector:
    def __init__(self, *vector1):
        self.vector1 = vector1

    def __str__(self):
        return f'Vector{self.vector1}'

    def __add__(self, other):
        if len(self.vector1) == len(other.vector1):
            values_sum = []
            for i in range(len(self.vector1)):
                values_sum.append(self.vector1[i] + other.vector1[i])
            return Vector(*values_sum)
        else:
            raise ValueError("Векторы разной размерности")

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            mul = []
            for i in range(len(self.vector1)):
                mul.append(self.vector1[i] * other)
            return Vector(*mul)
        elif isinstance(other, Vector):
            mul = []
            for i in range(len(self.vector1)):
                mul.append(self.vector1[i] * other.vector1[i])
            ssum = sum(mul)
            return ssum
        else:
            raise TypeError("Умножение возможно только на число или вектор")

    @property
    def norm(self) -> float:
        return (sum(x ** 2 for x in self.vector1)) ** 0.5
