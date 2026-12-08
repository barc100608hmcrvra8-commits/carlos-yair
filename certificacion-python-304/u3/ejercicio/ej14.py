import random
t=[random.randint(1,6) for _ in range(5)]
assert len(t) == 5
assert all(1<= v <= 6 for v in t)
print(len(t), "tiradas validas")