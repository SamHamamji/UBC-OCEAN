import os
import typing


class BackgroundConfig(typing.NamedTuple):
    background_threshold: float
    black_threshold: int
    white_threshold: int


class TilingConfig(typing.NamedTuple):
    tile_size: "tuple[int, int]"
    use_masks: bool
    scaling_factor: typing.Optional[float] = None
    max_tiles_per_image: typing.Optional[int] = None
    max_images: typing.Optional[int] = None


class DataConfig(typing.NamedTuple):
    data_dir: str
    output_dir: str
    images_range: typing.Optional["tuple[int, int]"] = None


class Config(typing.NamedTuple):
    background: BackgroundConfig
    tiling: TilingConfig
    data: DataConfig


data_config = DataConfig(
    # data_dir="../../scratch/extracted",
    # output_dir="../../scratch/tiles",
    data_dir="data",
    output_dir="data/tiles",
)

grid_tiling_config = TilingConfig(
    tile_size=(256, 256),
    use_masks=True,
    # scaling_factor=0.10,
    max_images=(
        int(os.environ["MAX_IMAGES_TO_TILE"])
        if "MAX_IMAGES_TO_TILE" in os.environ
        else None
    ),
    max_tiles_per_image=(
        int(os.environ["MAX_TILES_PER_IMAGE"])
        if "MAX_TILES_PER_IMAGE" in os.environ
        else None
    ),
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
