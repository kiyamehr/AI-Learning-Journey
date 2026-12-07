import torch
import torch.nn as nn

from torch.utils.data import DataLoader
from torchvision import datasets, transforms

from model import CNN

# Configuration
BATCH_SIZE = 64
EPOCHS = 10
LEARNING_RATE = 0.001

train_transform = transforms.Compose([
    transforms.RandomRotation(degrees=10),
    transforms.RandomAffine(
        degrees=0,
        translate=(0.1, 0.1),
        scale=(0.9, 1.1)
    ),
    transforms.ToTensor(),
])

train_dataset = datasets.MNIST(
    root="./data",
    train=True,
    download=False,
    transform=train_transform
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

model = CNN()

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=LEARNING_RATE
)

# Training
for epoch in range(EPOCHS):

    model.train()
    running_loss = 0.0

    for batch_idx, (images, labels) in enumerate(train_loader):

        # Forward pass
        outputs = model(images)
        loss = criterion(outputs, labels)

        # Backpropagation
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        running_loss += loss.item()

        # Progress
        print(
            f"\rEpoch [{epoch + 1}/{EPOCHS}] "
            f"Batch [{batch_idx + 1}/{len(train_loader)}] "
            f"Loss: {loss.item():.4f}",
            end=""
        )

    epoch_loss = running_loss / len(train_loader)

    print(f"\nEpoch Loss: {epoch_loss:.4f}")
    

MODEL_NAME = f"mnist_cnn_bs{BATCH_SIZE}_lr{LEARNING_RATE}_ep{EPOCHS}_waugmentation.pth"

torch.save(model.state_dict(), f"models/{MODEL_NAME}")