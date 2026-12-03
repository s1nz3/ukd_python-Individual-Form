import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from faker import Faker

fake = Faker("uk_UA")

df = pd.DataFrame({
    "Name":[fake.name() for _ in range(100)],
    "Math Grade":[np.random.randint(0, 101) for _ in range(100)],
    "Programming Grade":[np.random.randint(0, 101) for _ in range(100)],

})

plt.plot(df["Programming Grade"], label="Оцінка з програмування", color="blue")
plt.title("Графік середніх оцінок з програмування")
plt.xlabel("Номер студента")
plt.ylabel("Оцінка з програмування")
plt.grid(True)
plt.legend()

plt.show()

print(df)