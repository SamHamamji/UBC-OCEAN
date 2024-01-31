import typing
from PIL import Image
import shutil
import os
import time

Image.MAX_IMAGE_PIXELS = 1000000000000000000


class TilingConfig(typing.NamedTuple):
    images_dir: str
    output_dir: str
    tile_size: "tuple[int, int]"
    scaling_factor: float
    background_threshold: float
    black_threshold: int
    white_threshold: int


config = TilingConfig(
    # tile_size=(4094, 4094),
    # tile_size=(53623, 38587),
    # images_dir="../../scratch/extracted/train_images",
    # output_dir="../../scratch/tiles",
    images_dir="data/images",
    output_dir="data/tiles",
    tile_size=(1024, 512),
    scaling_factor=0.25,
    background_threshold=0.8,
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

    num_horizontal_tiles = (
        1 + int(image.size[0] * config.scaling_factor) // tile_size[0]
    )
    num_vertical_tiles = 1 + int(image.size[1] * config.scaling_factor) // tile_size[1]

    window_size = (
        int(tile_size[0] / config.scaling_factor),
        int(tile_size[1] / config.scaling_factor),
    )

    for i in range(num_horizontal_tiles):
        for j in range(num_vertical_tiles):
            top_left = (
                i * window_size[0],
                j * window_size[1],
            )

            # start_time = time.time()
            tile = image.crop(
                (
                    top_left[0],
                    top_left[1],
                    (i + 1) * window_size[0],
                    (j + 1) * window_size[1],
                )
            ).resize(tile_size)
            # print(f"Cropped tile in {time.time() - start_time} s")

            # start_time = time.time()
            if background_percentage(tile) > config.background_threshold:
                # print(f"Checked background percentage in {time.time() - start_time} s")
                # print(f"Skipping...")
                continue

            tile_name = f"{top_left[0]}_{top_left[1]}.png"
            tile_path = os.path.join(tiles_dir, tile_name)
            tile.save(tile_path)


if __name__ == "__main__":
    # start_time = time.time()
    i = 0

    for image_name in os.listdir(config.images_dir)[:1]:
        start_time = time.time()

        image_tile_dir = os.path.join(config.output_dir, image_name.split(".")[0])
        create_empty_dir(image_tile_dir)

        image_path = os.path.join(config.images_dir, image_name)

        grid_tile_image(image_path, image_tile_dir, config.tile_size)

        i += 1
        print(f"Tile image {i} ({image_name}) in {time.time() - start_time} s")

    # print(f"Total elapsed time: {time.time() - start_time} s")
