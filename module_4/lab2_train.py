
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms

import time

from lab1_data import train_dataset, test_dataset

batch_size = 64         # скільки картинок ми даєм обробляти за раз


train_loader = torch.utils.data.DataLoader(
    train_dataset,           
    batch_size=batch_size,          # по скільки картинок за раз
    shuffle=True                    # перемішувати випадково картинки
)


test_loader = torch.utils.data.DataLoader(
    test_dataset,
    batch_size=batch_size,
    shuffle=False               # тестові дані не перемішуємо
)



class SimpleNet(nn.Module):
    def __init__(self):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(784, 256)       # input і hiden шари
        self.fc2 = nn.Linear(256, 128)        # input і hiden шари
        self.fc3 = nn.Linear(128, 10)         # input і hiden шари  
        #self.fc4 = nn.Linear(32, 10)         # останній hiden шар і результат (10, тому що в нашому dataset цифри від 0-9)
    
    def forward(self, x):
        x = x.view(-1, 784)
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        #x = F.relu(self.fc3(x))
        x = self.fc3(x)
        
        return x

model = SimpleNet()


criterion = nn.CrossEntropyLoss()


optimizer = optim.Adam(model.parameters(), lr=0.001)


num_epochs = 25

time_start = time.time()

for epoch in range(num_epochs):

    model.train()

    correct = 0         # кількість правильних відповідей моделі
    total = 0           # загальна кількість перевірених зображень

    for batch_idx, (images, labels) in enumerate(train_loader):         # images - пачка картинок, labels - правильні в-ді для них

        # обнуляємо градієнти
        # (це як стерти дошку перед новим прикладом)
        optimizer.zero_grad()

        # прямий прохід (Forward pass)
        # пропускаємо картинку через модель
        outputs = model(images)

        # обчислюємо помилку (Loss)
        # порівнюємо відповідь моделі з правильною
        loss = criterion(outputs, labels)

        # зворотній прохід (Backward pass)
        # модель розуміє де вона помилилась
        loss.backward()

        # обновлюємо ваги 
        # оптимізатор трохи змінює ваги, щоб модель стала кращою
        optimizer.step()

        _, predicted = torch.max(outputs.data, 1)
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

    percentage_learning = correct / total * 100

    print(f"Епоха {epoch + 1} / {num_epochs} - точність: {percentage_learning:.2f} %")

time_end = time.time()

sekund = time_end - time_start

print(f"Тривалість навчання: {sekund:.2f} сек | {sekund / 60:.2f} хв")


model.eval()

correct2 = 0
total2 = 0

with torch.no_grad():
    for images, labels in test_loader:
        outputs = model(images)

        _, predicted = torch.max(outputs.data, 1)
        total2 += labels.size(0)
        correct2 += (predicted == labels).sum().item()

test_percentage_learning = correct2 / total2 * 100

print(f"Точність тестової моделі: {test_percentage_learning:.2f} %")

torch.save(model, "mnist_model.pth")
