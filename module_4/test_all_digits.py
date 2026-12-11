import torch
from lab3_test import predict

correct = 0

for digit in range(10):
    image_path = f"my_digits/digit_{digit}.png"

    predicted_digit, confidence = predict(image_path)

    print(f"Очікувана цифра: {digit}")
    print(f"Розпізнана цифра: {predicted_digit}")
    print(f"Упевненість: {confidence:.2f}%")

    if predicted_digit == digit:
        correct += 1

print("\n----Результат----")
print(f"Правильно розпізнано: {correct}/10")
print(f"Помилок: {10 - correct}")