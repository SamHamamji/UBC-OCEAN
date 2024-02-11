import os
import time
from PIL import Image
from masks.mask_label import get_mask_labels

from utils import get_tile, is_mostly_background, create_empty_dir
from config import config

def mask_tile_image(image_id: int, tiles_dir: str):
    image_path = os.path.join(config.data.data_dir, "train_images", f"{image_id}.png")

    image = Image.open(image_path)

    if (config.tiling.scaling_factor is not None):
        image = image.resize((
            int(image.size[0] * config.tiling.scaling_factor),
            int(image.size[1] * config.tiling.scaling_factor),
        ))

    mask_path = os.path.join(config.data.data_dir, "masks", f"{image_id}.png")
    mask = Image.open(mask_path)
    mask_tile_size = (
        (config.tiling.tile_size[0] * mask.size[0]) // image.size[0],
        (config.tiling.tile_size[1] * mask.size[1]) // image.size[1],
    )

    # print(mask_tile_size)
    # print(config.tiling.tile_size)
    # print(mask.size)
    # print(image.size)

    num_horizontal_tiles = 1 + image.size[0] // config.tiling.tile_size[0]
    num_vertical_tiles = 1 + image.size[1] // config.tiling.tile_size[1]

    tiles_total = 0
    for i in range(num_horizontal_tiles):
        for j in range(num_vertical_tiles):
            if config.tiling.max_tiles_per_image is not None and tiles_total >= config.tiling.max_tiles_per_image:
                return

            top_left = (i * config.tiling.tile_size[0], j * config.tiling.tile_size[1])
            tile = get_tile(image, top_left, config.tiling.tile_size)

            if (is_mostly_background(tile)):
              continue

            print("test")
            mask_top_left = (i * mask_tile_size[0], j * mask_tile_size[1])
            print(get_tile(mask, mask_top_left, mask_tile_size).histogram())

            tile_path = os.path.join(tiles_dir, f"{top_left[0]}_{top_left[1]}.png")
            tile.save(tile_path)

            tiles_total += 1

def mask_tile_dataset(image_ids: "list[int]"):
    for i, image_id in enumerate(image_ids):
        if (config.tiling.max_images is not None) and (config.tiling.max_images <= i):
            break;
        
        start_time = time.time()

        image_tile_dir = os.path.join(config.data.output_dir, str(image_id))

        create_empty_dir(image_tile_dir)

        mask_tile_image(image_id, image_tile_dir)

        print(f"Tiled image {image_id} ({i+1}) in {time.time() - start_time} s")
