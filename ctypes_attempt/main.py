import ctypes
import os
import time

so_file = "./lib_png_processing.so"
my_functions = ctypes.CDLL(so_file)

my_functions.read_png.argtypes = [ctypes.c_char_p]
my_functions.mask_tile_image.argtypes = [
    ctypes.c_char_p,
    ctypes.c_char_p,
    ctypes.c_char_p,
]


def mask_tile_dataset(paths: "list[str]"):
    for i, image_path in enumerate(paths):
        start_time = time.time()

        my_functions.mask_tile_image(image_path.encode("utf-8"))

        print(f"Tiled image {image_path} ({i+1}) in {time.time() - start_time}s")


if __name__ == "__main__":
    images = [
        "../data/images/13568.png",
        "../data/images/4.png",
        "../data/images/10143.png",
    ]
    file_path = images[1].encode("utf-8")
    my_functions.read_png(file_path)

    mask_tile_dataset(images)
