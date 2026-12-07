import torch
import torch.nn as nn

from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from model import CNN

# Configuration
BATCH_SIZE = 64
EPOCHS = 10
LEARNING_RATE = 0.001

test_transform = transforms.ToTensor()

test_dataset = datasets.MNIST(
    root="./data",
    train=False,
    download=False,
    transform=test_transform
)

test_loader = DataLoader(
    test_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

model = CNN()

model.load_state_dict(torch.load('./models/mnist_cnn_bs64_lr0.001_ep10_wdropout.pth', weights_only=True))


model.eval()

# Evaluation
correct = 0
total = 0

with torch.no_grad():
    
    for images, labels in test_loader:
        
        output = model(images)
        predictions = torch.argmax(output, dim=1)
        
        total += labels.size(0)
        
        correct += (predictions == labels).sum().item()
        
accuracy = 100 * correct / total

print(f"Test Accuracy: {accuracy:.2f}%")
