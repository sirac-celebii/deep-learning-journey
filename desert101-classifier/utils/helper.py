import torch
import torchvision


from torch.utils.data import DataLoader

from torchvision import transforms, datasets

from typing import Literal

def prepare_data(train_dir : str, test_dir :str, train_transformer : transforms.Compose = None, test_transformer : transforms.Compose = None) -> torchvision.datasets.folder.ImageFolder:
    train_data = datasets.ImageFolder(
        root= train_dir,
        transform= train_transformer,
        target_transform= None
    )

    test_data = datasets.ImageFolder(
        root= test_dir,
        transform= test_transformer,
        target_transform= None
    )

    return train_data, test_data


def create_dataloaders(train_data : torchvision.datasets.folder.ImageFolder, test_data : torchvision.datasets.folder.ImageFolder, batch_size : int, num_workers : int, shuffle : bool = True) -> torch.utils.data.dataloader.DataLoader:
    train_dataloader = DataLoader(
        dataset= train_data,
        batch_size= batch_size,
        num_workers= num_workers,
        shuffle= shuffle
    )

    test_dataloader = DataLoader(
        dataset= test_data,
        batch_size= batch_size,
        num_workers= num_workers,
        shuffle= False
    )

    return  train_dataloader, test_dataloader

