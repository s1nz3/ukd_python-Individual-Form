
import torch
import torch.nn as nn
import torch.nn.functional as F
import torchvision.transforms as transforms
from PIL import Image, ImageOps
import matplotlib.pyplot as plt


class SimpleNet(nn.Module):
    def __init__(self):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(784, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, 10)

    def forward(self, x):
        x = x.view(-1, 784)
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = self.fc3(x)
        return x


model = torch.load("mnist_model.pth", weights_only=False)

model.eval()



def load_image(image_path):
    print(f"📁 Завантажуємо картинку: {image_path}")

    # відкриваємо картинку
    img = Image.open(image_path)
    print(f"✅ Картинка відкрита! Розмір: {img.size}")

    # конвертуємо у відтінки сірого (чорно-біла)
    img = img.convert('L')
    print("✅ Конвертовано у чорно-білу")

    # змінюємо розмір до 28х28 (як у MNIST)
    img = img.resize((28, 28), Image.Resampling.LANCZOS)
    print("✅ Розмір змінено до 28х28 px")

    # інвертуємо кольори (MNIST має білі цифри на чорному фоні)
    # якщо малювали чорним по білому - треба інвертувати !!!
    img = ImageOps.invert(img)

    transform = transforms.Compose([
        transforms.ToTensor(),                  # робимо список в один рядок
        transforms.Normalize((0.5,), (0.5,))    # робимо числа від -1 до 1
    ])

    # додаємо batch (модель очікує пачку картинок)
    img_tensor = transform(img)     
    img_tensor = img_tensor.unsqueeze(0)        # додаємо batch розміром [1, 1, 28, 28]
    return img_tensor, img


def predict(image_path):
    img_tensor, original_img = load_image(image_path)
    
    with torch.no_grad():
        outputs = model(img_tensor)
        probabilities = F.softmax(outputs, dim=1)               # softmax() перетворює числові результати нейромережі на ймовірності, dim=1 означає, що softmax застосовується до класів цифр для кожного зображення в наборі
        predicted_digit = torch.argmax(probabilities, dim=1).item()     # torch.argmax() знаходить індекс найбільшого значення, dim=1 — шукаємо найбільше значення серед 10 цифр, .item() — перетворює результат із тензора на звичайне число Python
        confidence = probabilities[0][predicted_digit].item() * 100
    
    """
    fig — усе вікно з графіками
    plt.subplots() - функція яка дозволяє створити декілька графіків в одному вікні
    axes — самі області для відображення графіків 
    1 — один рядок 
    2 — два стовпці
    """

    fig, axes = plt.subplots(1, 2)
    transformed_img = img_tensor.squeeze().numpy()          # squeeze() — прибирає зайві розмірності, numpy() — перетворює тензор на масив NumPy, який розуміє matplotlib

    axes[0].imshow(original_img, cmap="gray")               # axes[0] — перша область (ліва), imshow() — показує зображення, cmap="gray" — відображає його у відтінках сірого
    axes[0].set_title("Оригінальне зображення")             # set_title() — додає заголовок
    
    axes[1].imshow(transformed_img, cmap="gray")            # axes[1] — друга область (права)
    axes[1].set_title("Перетворене зображення")

    fig.suptitle(f"Передбачена цифра: {predicted_digit} | Упевненість: {confidence:.2f}%")
    plt.show()
    





if __name__ == "__main__":
    predict("my_digit.png")