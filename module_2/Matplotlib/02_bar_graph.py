from matplotlib import colors
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from faker import Faker

fake = Faker("uk_UA")

colors = ["red", "blue", "green", "orange", "purple"]


df = pd.DataFrame({
    "Name":[fake.name() for _ in range(100)],
    "Math Grade":[np.random.randint(0, 101) for _ in range(100)],
    "Programming Grade":[np.random.randint(0, 101) for _ in range(100)],
})


plt.figure(figsize=(12, 6))
plt.bar(df["Name"], df["Math Grade"], label="Оцінка з математики", color=colors)
plt.xlabel("Студент")
plt.ylabel("Оцінка")
plt.title("Графік оцінок з математики")
plt.legend()



plt.show()