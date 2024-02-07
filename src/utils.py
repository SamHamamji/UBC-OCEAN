import shutil
import os
from PIL import Image

from config import config

def get_tile(image: Image.Image, top_left: "tuple[int,int]"):
    return image.crop((
        top_left[0],
        top_left[1],
        top_left[0] + config.tiling.tile_size[0],
        top_left[1] + config.tiling.tile_size[1],
    ))

def create_empty_dir(directory: str):
    if os.path.exists(directory):
        shutil.rmtree(directory)
    os.makedirs(directory)

def background_percentage(image: Image.Image) -> float:
    histogram = image.convert("L").histogram()

    black_pixels = sum(histogram[: config.background.black_threshold])
    white_pixels = sum(histogram[config.background.white_threshold :])
    total_pixels = sum(histogram)

    return (black_pixels + white_pixels) / total_pixels

def is_mostly_background(image: Image.Image) -> bool:
    return background_percentage(image) > config.background.background_threshold
