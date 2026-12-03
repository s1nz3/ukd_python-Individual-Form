import pandas as pd
import numpy as np
from faker import Faker

fake = Faker("uk_UA")

def check_grades(x):
    if x >= 75:
        return "Pass"
    else:
        return "Fail"
    

df = pd.DataFrame({
    "Name":[fake.name() for _ in range(100)],
    "Age":[np.random.randint(15, 31) for _ in range(100)],
    "Math Grade":[np.random.randint(0, 100) for _ in range(100)],
    "Programming Grade":[np.random.randint(0, 100) for _ in range(100)],

})

df["Average Grade"] = df[["Math Grade", "Programming Grade"]].mean(axis=1).round(2)
df["Status"] = df["Average Grade"].apply(check_grades)
s = df["Status"].value_counts()
top_students = df[df["Average Grade"] >= 85]



print(df)
print(s)
print(top_students)

df.to_csv("students_results.csv", index=False)