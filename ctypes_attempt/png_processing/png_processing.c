#include <png.h>
#include <stdio.h>

void read_png(const char *file_name) {
  printf("Reading file: %s\n", (char *)file_name);

  FILE *fp = fopen(file_name, "rb");
  png_structp png_ptr =
      png_create_read_struct(PNG_LIBPNG_VER_STRING, NULL, NULL, NULL);
  png_init_io(png_ptr, fp);
  png_infop info_ptr = png_create_info_struct(png_ptr);
  png_read_png(png_ptr, info_ptr, PNG_TRANSFORM_IDENTITY, NULL);

  printf("Reading over\n");

  int i = png_get_image_width(png_ptr, info_ptr);
  int j = png_get_image_height(png_ptr, info_ptr);
  printf("Image size: %d x %d\n", i, j);

  png_bytepp row_pointers = png_get_rows(png_ptr, info_ptr);
  png_destroy_read_struct(&png_ptr, &info_ptr, NULL);
  fclose(fp);
}

void mask_tile_image(const char *image_path) {}

/*
 * TODO: Translate from python
 * def mask_tile_image(image_id: int, tiles_dir: str):
 *     image_path = os.path.join(config.data.data_dir, "train_images",
 *     f"{image_id}.png")
 *
 *     image = Image.open(image_path)
 *
 *     if (config.tiling.scaling_factor is not None):
 *         image = image.resize((
 *             int(image.size[0] * config.tiling.scaling_factor),
 *             int(image.size[1] * config.tiling.scaling_factor),
 *         ))
 *
 *     mask_path = os.path.join(config.data.data_dir, "masks",
 *     f"{image_id}.png") mask = Image.open(mask_path) mask_tile_size = (
 *         (config.tiling.tile_size[0] * mask.size[0]) // image.size[0],
 *         (config.tiling.tile_size[1] * mask.size[1]) // image.size[1],
 *     )
 *
 *     # print(mask_tile_size)
 *     # print(config.tiling.tile_size)
 *     # print(mask.size)
 *     # print(image.size)
 *
 *     num_horizontal_tiles = 1 + image.size[0] // config.tiling.tile_size[0]
 *     num_vertical_tiles = 1 + image.size[1] // config.tiling.tile_size[1]
 *
 *     tiles_total = 0
 *     for i in range(num_horizontal_tiles):
 *         for j in range(num_vertical_tiles):
 *             if config.tiling.max_tiles_per_image is not None and tiles_total
 *             >= config.tiling.max_tiles_per_image:
 *                 return
 *
 *             top_left = (i * config.tiling.tile_size[0], j *
 *             config.tiling.tile_size[1]) tile = get_tile(image, top_left,
 *             config.tiling.tile_size)
 *
 *             if (is_mostly_background(tile)):
 *               continue
 *
 *             print("test")
 *             mask_top_left = (i * mask_tile_size[0], j * mask_tile_size[1])
 *             print(get_tile(mask, mask_top_left, mask_tile_size).histogram())
 *
 *             tile_path = os.path.join(tiles_dir,
 *             f"{top_left[0]}_{top_left[1]}.png") tile.save(tile_path)
 *
 *             tiles_total += 1
 */
