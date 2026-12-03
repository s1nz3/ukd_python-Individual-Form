import numpy as np

a = np.random.randint(0, 101, size=(100, 3))

average = np.mean(a, axis=1)
print(a)
print("середні оцінки:")
print(average.round(2))