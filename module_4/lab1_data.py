
import torch
import torchvision
import torchvision.transforms as transforms
import matplotlib.pyplot as plt


transform = transforms.Compose([
    transforms.ToTensor(),                      # робимо список в один рядок
    transforms.Normalize((0.5,), (0.5,))        # робимо числа від -1 до 1
])

train_dataset = torchvision.datasets.MNIST(
    root='./data',              # папка, куди зберегти
    train=True,                 # тренувальні дані
    download=True,              # завантажити автоматично
    transform=transform         # як обробляти картинки
)


test_dataset = torchvision.datasets.MNIST(
    root="./data",
    train=False,                # тестові дані
    download=True,
    transform=transform     
)

