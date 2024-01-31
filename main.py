import typing
from PIL import Image
import shutil
import os
import time

Image.MAX_IMAGE_PIXELS = 1000000000000000000


class TilingConfig(typing.NamedTuple):
    tile_size: "tuple[int, int]"
    images_dir: str
    output_dir: str
    background_threshold: float
    black_threshold: int
    white_threshold: int


config = TilingConfig(
    # tile_size=(4094, 4094),
    # tile_size=(53623, 38587),
    # images_dir="../../scratch/extracted/train_images",
    # output_dir="../../scratch/tiles",
    tile_size=(1024, 512),
    images_dir="data/images",
    output_dir="data/tiles",
    background_threshold=0.8,
    black_threshold=20,
    white_threshold=236,
)


def create_empty_dir(directory: str):
    if os.path.exists(directory):
        shutil.rmtree(directory)
    os.makedirs(directory)


def create_tile(image: Image.Image, left: int, up: int, width: int, height: int):
    return image.crop((left, up, left + width, up + height))


def background_percentage(tile: Image.Image) -> float:
    histogram = tile.convert("L").histogram()

    black_pixels = sum(histogram[: config.black_threshold])
    white_pixels = sum(histogram[config.white_threshold :])
    total_pixels = sum(histogram)

    return (black_pixels + white_pixels) / total_pixels


def grid_tile_image(image_path: str, tiles_dir: str, tile_size: "tuple[int, int]"):
    start_time = time.time()

    image = Image.open(image_path)

    elapsed_time = time.time()
    print(f"Loaded image in {elapsed_time - start_time} s")

    num_horizontal_tiles = 1 + image.size[0] // tile_size[0]
    num_vertical_tiles = 1 + image.size[1] // tile_size[1]

    for i in range(num_horizontal_tiles):
        for j in range(num_vertical_tiles):
            tile_name = f"{i * tile_size[0]}_{j * tile_size[1]}.png"

            start_time = time.time()

            tile = create_tile(
                image,
                i * tile_size[0],
                j * tile_size[1],
                tile_size[0],
                tile_size[1],
            )

            elapsed_time = time.time()
            print(f"Cropped {tile_name} in {elapsed_time - start_time} s")

            if background_percentage(tile) > config.background_threshold:
                print(f"Skipping...")
                continue

            start_time = time.time()

            tile_path = os.path.join(tiles_dir, tile_name)
            tile.save(tile_path)

            elapsed_time = time.time()
            print(f"Saved tile in {elapsed_time - start_time} s")


if __name__ == "__main__":
    start_time = time.time()

    for image_name in os.listdir(config.images_dir)[:1]:
        image_tile_dir = os.path.join(config.output_dir, image_name.split(".")[0])
        create_empty_dir(image_tile_dir)

        image_path = os.path.join(config.images_dir, image_name)

        grid_tile_image(image_path, image_tile_dir, config.tile_size)

    elapsed_time = time.time() - start_time
    print(f"Total elapsed time: {elapsed_time} s")
