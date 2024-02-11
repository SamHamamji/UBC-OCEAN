import os
from PIL import Image
import time
import pandas

from config import *
from tiling.mask_tiling import mask_tile_dataset
# from tiling.grid_tiling import grid_tile_dataset

Image.MAX_IMAGE_PIXELS = 1000000000000000

def get_masked_images_ids() -> "list[int]":
    masked_images_names = os.listdir(path=os.path.join(config.data.data_dir, "masks"))
    return list(map(lambda name: int(name.split(".")[0]), masked_images_names))

if __name__ == "__main__":
    start_time = time.time()

    dataframe = pandas.read_csv(data_config.csv_path)

    # images = dataframe["image_id"].to_list()
    images = get_masked_images_ids()

    mask_tile_dataset(images)

    print(f"Total elapsed time: {time.time() - start_time} s")
