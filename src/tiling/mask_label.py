from enum import Enum
import cv2
import numpy as np


class MaskLabel(Enum):
    BACKGROUND = 0
    TUMOR = 1
    STROMA = 2
    NECROSIS = 3


def get_mask_label_proportions(image: np.ndarray) -> "dict[MaskLabel, float]":
    colors: np.ndarray = np.divide(
        np.sum(image, axis=(0, 1)), 255 * image.shape[0] * image.shape[1]
    )

    return {
        MaskLabel.BACKGROUND: 1 - np.sum(colors),  # Black
        MaskLabel.TUMOR: colors[0],  # Red
        MaskLabel.STROMA: colors[1],  # Green
        MaskLabel.NECROSIS: colors[2],  # Blue
    }


def get_mask_majority_label(image) -> MaskLabel:
    label_proportions = get_mask_label_proportions(image)

    return max(label_proportions, key=label_proportions.get)  # type: ignore
