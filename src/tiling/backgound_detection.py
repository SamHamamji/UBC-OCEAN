import cv2
import numpy as np

from config import config


def get_background_proportion(image: np.ndarray) -> float:
    non_background_pixels = cv2.inRange(
        cv2.cvtColor(image, cv2.COLOR_BGR2GRAY),
        np.array([config.background.black_threshold], dtype=np.uint8),
        np.array([config.background.white_threshold], dtype=np.uint8),
    )

    return 1 - cv2.countNonZero(non_background_pixels) / non_background_pixels.size


def is_mostly_background(image: np.ndarray) -> bool:
    return get_background_proportion(image) > config.background.background_threshold
