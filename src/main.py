from PIL import Image
import time
import pandas

from config import *
from tiling.grid_tiling import grid_tile_dataset

Image.MAX_IMAGE_PIXELS = 1000000000000000

if __name__ == "__main__":
    start_time = time.time()

    dataframe = pandas.read_csv(data_config.csv_path)

    grid_tile_dataset(dataframe["image_id"].to_list())

    print(f"Total elapsed time: {time.time() - start_time} s")
