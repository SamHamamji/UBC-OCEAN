from enum import Enum
from PIL import Image
from collections import Counter

class MaskLabel(Enum):
    BACKGROUND = 0
    TUMOR = 1
    STROMA = 2
    NECROSIS = 3

def get_mask_labels(image: Image.Image) -> 'dict[MaskLabel, int]':
    print(image.histogram())
    # TODO

    return {
        MaskLabel.BACKGROUND: 1,
        MaskLabel.NECROSIS: 1,
        MaskLabel.STROMA: 1,
        MaskLabel.TUMOR: 1,
    }
