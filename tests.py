from vector_math import Vector

v1 = Vector(1, 2, 3)
v2 = Vector(4, 5, 6)

print(v1)
print(v2)

v3 = v1 + v2
print(v3)

print(v1 * 10)

print(v1 * v2)

v4 = Vector(3, 4)
print(v4.norm)