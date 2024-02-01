import typing
from PIL import Image
import shutil
import os
import time
import sys

Image.MAX_IMAGE_PIXELS = 1000000000000000


class TilingConfig(typing.NamedTuple):
    images_dir: str
    output_dir: str
    tile_size: "tuple[int, int]"
    scaling_factor: float
    background_threshold: float
    black_threshold: int
    white_threshold: int


config = TilingConfig(
    images_dir="../../scratch/extracted/train_images",
    output_dir="../../scratch/tiles",
    # images_dir="data/images",
    # output_dir="data/tiles",
    tile_size=(256, 256),
    scaling_factor=0.1,
    background_threshold=0.75,
    black_threshold=20,
    white_threshold=236,
)


def create_empty_dir(directory: str):
    if os.path.exists(directory):
        shutil.rmtree(directory)
    os.makedirs(directory)


def background_percentage(tile: Image.Image) -> float:
    histogram = tile.convert("L").histogram()

    black_pixels = sum(histogram[: config.black_threshold])
    white_pixels = sum(histogram[config.white_threshold :])
    total_pixels = sum(histogram)

    return (black_pixels + white_pixels) / total_pixels


def grid_tile_image(image_path: str, tiles_dir: str, tile_size: "tuple[int, int]"):
    image = Image.open(image_path)
    image = image.resize((
        int(image.size[0] * config.scaling_factor),
        int(image.size[1] * config.scaling_factor),
    ))

    num_horizontal_tiles = 1 + image.size[0] // tile_size[0]
    num_vertical_tiles = 1 + image.size[1] // tile_size[1]

    for i in range(num_horizontal_tiles):
        for j in range(num_vertical_tiles):
            top_left = (i * tile_size[0], j * tile_size[1])

            tile = image.crop(
                (
                    top_left[0],
                    top_left[1],
                    top_left[0] + tile_size[0],
                    top_left[1] + tile_size[1],
                )
            )

            if background_percentage(tile) > config.background_threshold:
                continue

            tile_name = f"{top_left[0]}_{top_left[1]}.png"
            tile_path = os.path.join(tiles_dir, tile_name)
            tile.save(tile_path)


if __name__ == "__main__":
    i = int(sys.argv[1])
    initial_time = time.time()

    for image_name in os.listdir(config.images_dir)[:1]:
        start_time = time.time()

        image_tile_dir = os.path.join(config.output_dir, image_name.split(".")[0])
        if (os.path.exists(image_tile_dir)):
            i += 1
            continue

        create_empty_dir(image_tile_dir)

        image_path = os.path.join(config.images_dir, image_name)

        grid_tile_image(image_path, image_tile_dir, config.tile_size)

        print(f"Tile image {i} ({image_name}) in {time.time() - start_time} s")
        i += 1

    print(f"Total elapsed time: {time.time() - initial_time} s")
