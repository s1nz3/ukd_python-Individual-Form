import matplotlib.pyplot as plt


labels = ["Програмування", "Математика", "Англійська", "Інші предмети"]
sizes = [40, 30, 20, 10]

plt.pie(sizes, labels=labels)


plt.title("Розподіл навчального часу студентів")
plt.show()