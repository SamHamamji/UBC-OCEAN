from PIL import Image

from config import config

def get_background_percentage(image: Image.Image) -> float:
    histogram = image.convert("L").histogram()

    black_pixels = sum(histogram[: config.background.black_threshold])
    white_pixels = sum(histogram[config.background.white_threshold :])
    total_pixels = sum(histogram)

    return (black_pixels + white_pixels) / total_pixels

def is_mostly_background(image: Image.Image) -> bool:
    return get_background_percentage(image) > config.background.background_threshold
