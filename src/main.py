import time

from tiling.tiling import mask_tile_images
from tiling.utils import get_masked_images_ids

if __name__ == "__main__":
    start_time = time.time()

    images_to_tile = [4, 13568]  # get_masked_images_ids()

    mask_tile_images(images_to_tile)

    print(f"Total elapsed time: {time.time() - start_time} s")
