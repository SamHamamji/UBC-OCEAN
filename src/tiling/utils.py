import shutil
import os

from config import config

def create_empty_dir(directory: str):
    if os.path.exists(directory):
        shutil.rmtree(directory)
    os.makedirs(directory)

def get_masked_images_ids() -> "list[int]":
    masked_images_names = os.listdir(path=os.path.join(config.data.data_dir, "masks"))
    return list(map(lambda name: int(name.split(".")[0]), masked_images_names))
