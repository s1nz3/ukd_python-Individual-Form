import matplotlib.pyplot as plt
import numpy as np

data = np.random.randint(0, 101, 50)

plt.hist(data, bins=10, color="lightblue", edgecolor="b")

plt.title("Оцінки студентів з Англійської мови")
plt.xlabel("Бали")
plt.ylabel("Кількість студентів")
plt.savefig("histograma.png")
plt.show()