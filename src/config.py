import typing

class BackgroundConfig(typing.NamedTuple):
    background_threshold: float
    black_threshold: int
    white_threshold: int

class TilingConfig(typing.NamedTuple):
    tile_size: "tuple[int, int]"
    scaling_factor: typing.Optional[float] = None
    max_tiles_per_image: typing.Optional[int] = None
    max_images: typing.Optional[int] = None

class DataConfig(typing.NamedTuple):
    images_dir: str
    output_dir: str
    csv_path: str
    images_range: typing.Optional['tuple[int, int]'] = None

class Config(typing.NamedTuple):
    background: BackgroundConfig
    tiling: TilingConfig
    data: DataConfig

data_config = DataConfig(
    images_dir="../../scratch/extracted/train_images",
    output_dir="../../scratch/tiles",
    csv_path="../../scratch/extracted/train.csv",
    # images_dir="data/images",
    # output_dir="data/tiles",
)

grid_tiling_config = TilingConfig(
    tile_size=(256, 256),
    max_tiles_per_image=20,
    max_images=1,
)

background_config = BackgroundConfig(
    background_threshold=0.75,
    black_threshold=20,
    white_threshold=236,
)

config = Config(
    background=background_config,
    data=data_config,
    tiling=grid_tiling_config,
)
