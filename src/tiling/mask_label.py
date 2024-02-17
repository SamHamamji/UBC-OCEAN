from enum import Enum
from PIL import Image
import numpy as np

class MaskLabel(Enum):
    BACKGROUND = 0
    TUMOR = 1
    STROMA = 2
    NECROSIS = 3

def get_mask_label_proportions(image: Image.Image) -> "dict[MaskLabel, float]":
    colors: np.ndarray = np.sum(np.array(image.getdata()), axis=0) / (
        255 * image.width * image.height
    )

    return {
        MaskLabel.BACKGROUND: 1 - np.sum(colors),  # Black
        MaskLabel.TUMOR: colors[0],  # Red
        MaskLabel.STROMA: colors[1],  # Green
        MaskLabel.NECROSIS: colors[2],  # Blue
    }

def get_mask_majority_label(image: Image.Image) -> MaskLabel:
    label_proportions = get_mask_label_proportions(image)

    return max(label_proportions, key=label_proportions.get) # type: ignore
