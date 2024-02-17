import os
import time
from PIL import Image

from config import config

from .backgound_detection import is_mostly_background
from .utils import create_empty_dir
from .mask_label import (
    MaskLabel,
    get_mask_label_proportions,
)

def get_tile(image: Image.Image, top_left: "tuple[int,int]", size: "tuple[int,int]"):
    return image.crop((
        top_left[0],
        top_left[1],
        top_left[0] + size[0],
        top_left[1] + size[1],
    ))

def mask_tile_image(image_id: int, tiles_dir: str):
    image_path = os.path.join(config.data.data_dir, "train_images", f"{image_id}.png")

    image = Image.open(image_path)

    if config.tiling.scaling_factor is not None:
        image = image.resize(
            (
                int(image.size[0] * config.tiling.scaling_factor),
                int(image.size[1] * config.tiling.scaling_factor),
            )
        )

    if config.tiling.use_masks:
        mask_path = os.path.join(config.data.data_dir, "masks", f"{image_id}.png")
        mask = Image.open(mask_path).resize(image.size)

    horizontal_tiles_num = 1 + image.size[0] // config.tiling.tile_size[0]
    vertical_tiles_num = 1 + image.size[1] // config.tiling.tile_size[1]

    tiles_total = 0
    for i in range(horizontal_tiles_num):
        for j in range(vertical_tiles_num):
            if (
                config.tiling.max_tiles_per_image is not None
                and tiles_total >= config.tiling.max_tiles_per_image
            ):
                return

            top_left = (i * config.tiling.tile_size[0], j * config.tiling.tile_size[1])
            tile = get_tile(image, top_left, config.tiling.tile_size)

            if is_mostly_background(tile):
                continue
            
            if config.tiling.use_masks:
                mask_tile = get_tile(mask, top_left, config.tiling.tile_size)
                if get_mask_label_proportions(mask_tile)[MaskLabel.TUMOR] < 0.5:
                    continue

            tile_path = os.path.join(tiles_dir, f"{top_left[0]}_{top_left[1]}.png")
            tile.save(tile_path)

            tiles_total += 1

def mask_tile_images(image_ids: "list[int]"):
    for i, image_id in enumerate(image_ids):
        if (config.tiling.max_images is not None) and (config.tiling.max_images <= i):
            break

        start_time = time.time()

        image_tile_dir = os.path.join(config.data.output_dir, str(image_id))

        create_empty_dir(image_tile_dir)

        mask_tile_image(image_id, image_tile_dir)

        print(f"Tiled image {image_id} ({i+1}) in {time.time() - start_time} s")
