import torch
import torch.nn as nn
import torch.nn.functional as F

class SimpleNet(nn.Module):
    def __init__(self):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(784, 256)        # input і hiden шари
        self.fc2 = nn.Linear(256, 128)        # input і hiden шари
        self.fc3 = nn.Linear(128, 10)         # останній hiden шар і результат (10, тому що в нашому dataset цифри від 0-9)
        
            
    def forward(self, x):
        x = x.view(-1, 784)
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = self.fc3(x)
        
        return x



