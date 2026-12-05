import torch
import torchvision

from torch import nn

from utils.CNN_model import Desert101Classifier

MODEL_DIR = 

loaded_model = Desert101Classifier(
    input_shape= 3,
    hidden_units= 64,
    output_shape= 4
)

loaded_model.load_state_dict(torch.load(MODEL_DIR, weights_only= True))
    