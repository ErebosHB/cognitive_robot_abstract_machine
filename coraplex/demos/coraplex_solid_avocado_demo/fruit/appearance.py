"""
How an avocado looks: the colour and the pattern of its skin, flesh and pit, painted
from smooth noise, and where in those paintings each point of a piece's surface lies.

Where a point lies in a painting follows from where it lies in the fruit, so every piece
cut from the fruit looks like the part of the fruit it was cut from.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import IntEnum, StrEnum

import manifold3d
import mujoco
import numpy as np
import PIL.Image
import scipy.ndimage
import skimage.draw
import trimesh
from semantic_digital_twin.world_description.geometry import Color

from fruit.fruit_material import FruitMaterial

# %% where a triangle comes from


class SurfaceKind(IntEnum):
    """
    Where a triangle of a part's surface comes from.
    """

    OWN = 0
    """
    The fruit's own surface, as the part had it before any cut: the outside and the
    inside of the skin, the flesh against the skin and round the pit, the pit's coat.
    """

    FLAT_CUT = 1
    """
    A face the plane of a knife cut.
    """

    CURVED_CUT = 2
    """
    A surface a curved tool, such as the bowl of a spoon, carved out.
    """


class ImageSaveOption(StrEnum):
    """
    The options an image is saved with, as Pillow names them.
    """

    COMPRESSION_LEVEL = "compress_level"
    """
    How hard a PNG file is compressed, from 0, the fastest, to 9, the smallest.
    """


# %% the whole fruit's shape


@dataclass(kw_only=True)
class FruitShape:
    """
    The whole fruit's shape in its frame, whose origin is at the base and whose z axis
    runs along the long axis to the stem: how deep under its outside each point lies,
    how long and how wide the fruit is, and where its pit lies along it.
    """

    depths: np.ndarray
    """
    How far in metres each point of an even grid lies in from the fruit's outside, 0
    outside it, indexed along x, y and z.
    """

    grid_origin: np.ndarray
    """
    Where the grid's first point lies, in metres.
    """

    grid_spacing: float
    """
    The distance in metres between neighbouring points of the grid.
    """

    length: float
    """
    The fruit's length from the base to the stem, in metres.
    """

    widest_radius: float
    """
    The farthest the fruit reaches out from its long axis, in metres.
    """

    pit_bottom: float
    """
    The height in metres of the pit's lowest point above the base.
    """

    pit_top: float
    """
    The height in metres of the pit's highest point above the base.
    """

    centre: np.ndarray
    """
    The middle of the box the fruit fills, in metres.
    """

    @classmethod
    def from_solids(
        cls,
        *,
        solids: dict[FruitMaterial, manifold3d.Manifold],
        grid_spacing: float = 0.00075,
    ) -> FruitShape:
        """
        :param solids: The whole fruit's part of each material, in the fruit's frame.
        :param grid_spacing: The distance in metres between the points of the grid the
            depth under the outside is worked out at.
        :return: The fruit's shape.
        """
        whole = manifold3d.Manifold.batch_boolean(
            list(solids.values()), manifold3d.OpType.Add
        )
        points = np.asarray(whole.to_mesh().vert_properties, dtype=float)[:, :3]
        origin = points.min(axis=0) - 2.0 * grid_spacing
        counts = (
            np.ceil((points.max(axis=0) + 2.0 * grid_spacing - origin) / grid_spacing)
        ).astype(int) + 1
        inside = np.zeros(counts, dtype=bool)
        for layer in range(counts[2]):
            for loop in whole.slice(origin[2] + layer * grid_spacing).to_polygons():
                grid = (loop - origin[:2]) / grid_spacing
                rows, columns = skimage.draw.polygon(
                    grid[:, 0], grid[:, 1], shape=tuple(counts[:2])
                )
                inside[rows, columns, layer] = True
        pit = solids.get(FruitMaterial.PIT)
        pit_points = (
            points
            if pit is None
            else np.asarray(pit.to_mesh().vert_properties, dtype=float)[:, :3]
        )
        return cls(
            depths=scipy.ndimage.distance_transform_edt(inside, sampling=grid_spacing),
            grid_origin=origin,
            grid_spacing=grid_spacing,
            length=float(points[:, 2].max()),
            widest_radius=float(np.hypot(points[:, 0], points[:, 1]).max()),
            pit_bottom=float(pit_points[:, 2].min()),
            pit_top=float(pit_points[:, 2].max()),
            centre=(points.min(axis=0) + points.max(axis=0)) / 2.0,
        )

    def height_shares(self, *, points: np.ndarray) -> np.ndarray:
        """
        :param points: Points in the fruit's frame along the last axis, in metres.
        :return: How high each point lies, from 0 at the base to 1 at the stem.
        """
        return np.clip(points[..., 2] / self.length, 0.0, 1.0)

    def pit_height_shares(self, *, points: np.ndarray) -> np.ndarray:
        """
        :param points: Points in the fruit's frame along the last axis, in metres.
        :return: How high each point lies, from 0 at the pit's bottom to 1 at its top.
        """
        return np.clip(
            (points[..., 2] - self.pit_bottom) / (self.pit_top - self.pit_bottom),
            0.0,
            1.0,
        )

    def depths_under_skin(self, *, points: np.ndarray) -> np.ndarray:
        """
        :param points: Points in the fruit's frame along the last axis, in metres.
        :return: How far in metres each point lies in from the fruit's outside, to the
            nearest point of it; 0 for a point on it or outside it.
        """
        grid = ((points - self.grid_origin) / self.grid_spacing).reshape(-1, 3).T
        between_grid_points = scipy.ndimage.map_coordinates(
            self.depths, grid, order=1, mode="nearest"
        ).reshape(points.shape[:-1])
        return np.maximum(between_grid_points - 0.5 * self.grid_spacing, 0.0)


# %% paintings


@dataclass(kw_only=True)
class PixelSize:
    """
    How far apart in metres the neighbouring rows and the neighbouring columns of a band
    of a painting lie on the surface it is mapped onto.
    """

    up: float
    """
    The distance between neighbouring rows, in metres.
    """

    across: float
    """
    The distance between neighbouring columns, in metres.
    """

    def pixels(self, *, width: float) -> tuple[float, float]:
        """
        :param width: A width on the surface, in metres.
        :return: How many rows and how many columns it spans.
        """
        return width / self.up, width / self.across


@dataclass(kw_only=True)
class TissueLook:
    """
    How one material of one fruit looks: its painting, the bumps of its surface and how
    rough it is.
    """

    colour: np.ndarray
    """
    The painting, its rows from the top down, in 8-bit red, green and blue.
    """

    bumps: np.ndarray | None = None
    """
    Which way the surface faces at each pixel of :attr:`colour`, as a normal map in the
    frame of the texture coordinates, in 8-bit red, green and blue; None for a smooth
    surface.
    """

    roughness: float
    """
    How rough the surface is, from 0 for a mirror to 1 for chalk.
    """


@dataclass(kw_only=True)
class TextureBand:
    """
    A band of rows across the whole width of a painting, which one kind of surface is
    mapped onto; a surface mapped round the fruit wraps from its right edge to its left.

    Texture coordinates run from 0 at the painting's left edge and bottom to 1 at its
    right edge and top.
    """

    top: float
    """
    The share of the painting's height above the band.
    """

    bottom: float
    """
    The share of the painting's height above the band's lower edge.
    """

    def rows(self, *, height: int) -> slice:
        """
        :param height: The painting's height in pixels.
        :return: The band's rows, counted from the top.
        """
        return slice(round(self.top * height), round(self.bottom * height))

    def texture_heights(self, *, shares: np.ndarray, height: int) -> np.ndarray:
        """
        :param shares: Where in the band each point lies, from 0 at its lower edge to 1
            at its top.
        :param height: The painting's height in pixels.
        :return: The texture coordinate of each point up the painting, no farther out
            than the middle of the band's edge rows, so that no other band shows.
        """
        rows = self.rows(height=height)
        lowest, highest = rows.stop - 0.5, rows.start + 0.5
        row = lowest - np.clip(shares, 0.0, 1.0) * (lowest - highest)
        return 1.0 - row / height


@dataclass(kw_only=True)
class TissuePainting(ABC):
    """
    How one material of avocados looks: the painting its surfaces are textured with,
    and where on it each point of them lies.
    """

    width: int
    """
    The painting's width in pixels.
    """

    height: int
    """
    The painting's height in pixels.
    """

    roughness: float
    """
    How rough the material's surface is, from 0 for a mirror to 1 for chalk.
    """

    @abstractmethod
    def paint(
        self, *, shape: FruitShape, ripening: float, generator: np.random.Generator
    ) -> TissueLook:
        """
        :param shape: The fruit's shape.
        :param ripening: How far the fruit has ripened, from 0 when unripe to 1 when
            overripe.
        :param generator: Draws the fruit's own pattern.
        :return: How the material of this fruit looks.
        """

    @abstractmethod
    def texture_coordinates(
        self,
        *,
        corners: np.ndarray,
        kinds: np.ndarray,
        normals: np.ndarray,
        shape: FruitShape,
    ) -> np.ndarray:
        """
        :param corners: The corners of a part's triangles in the fruit's frame, three
            per triangle, in metres.
        :param kinds: Where each triangle comes from, as :class:`SurfaceKind` values.
        :param normals: Which way each triangle faces, as unit vectors.
        :param shape: The fruit's shape.
        :return: Where in the painting each corner lies, as texture coordinates.
        """

    @staticmethod
    def smooth_noise(
        *,
        size: tuple[int, int],
        feature_size: tuple[float, float],
        generator: np.random.Generator,
        largest_feature_size: tuple[float, float] | None = None,
    ) -> np.ndarray:
        """
        :param size: How many rows and columns the noise has.
        :param feature_size: How many rows and how many columns one of its bumps spans.
        :param generator: Draws the noise.
        :param largest_feature_size: How many rows and columns the widest swell it keeps
            spans; None to keep swells of every width.
        :return: Noise of mean 0 and standard deviation 1 that repeats across its height
            and across its width.
        """
        frequencies = np.meshgrid(
            np.fft.fftfreq(size[0]), np.fft.fftfreq(size[1]), indexing="ij"
        )

        def kept(features: tuple[float, float]) -> np.ndarray:
            """
            :param features: How many rows and columns the narrowest bump spans.
            :return: How much of each frequency of the noise a blur that wide keeps.
            """
            spread = sum(
                (frequency * feature) ** 2
                for frequency, feature in zip(frequencies, features)
            )
            return np.exp(-0.5 * np.pi**2 * spread)

        filtered = kept(feature_size)
        if largest_feature_size is not None:
            filtered = filtered - kept(largest_feature_size)
        smoothed = np.real(
            np.fft.ifft2(np.fft.fft2(generator.standard_normal(size)) * filtered)
        )
        return (smoothed - smoothed.mean()) / smoothed.std()

    @staticmethod
    def wrapped_turns(*, corners: np.ndarray) -> np.ndarray:
        """
        :param corners: The corners of triangles in the fruit's frame, three per
            triangle, in metres.
        :return: How far round the long axis each corner lies, as a share of a full
            turn; a triangle across the turn where the shares start again has the
            corners past it counted on beyond 1.
        """
        turns = np.mod(
            np.arctan2(corners[..., 1], corners[..., 0]) / (2.0 * np.pi), 1.0
        )
        across_start = (turns.max(axis=1) - turns.min(axis=1)) > 0.5
        return np.where(across_start[:, None] & (turns < 0.5), turns + 1.0, turns)

    @staticmethod
    def eight_bit(*, colours: np.ndarray) -> np.ndarray:
        """
        :param colours: Red, green and blue from 0 to 1, along the last axis.
        :return: The colours in 8 bits per channel, clipped to their range.
        """
        return np.round(np.clip(colours, 0.0, 1.0) * 255.0).astype(np.uint8)


@dataclass(kw_only=True)
class SkinPainting(TissuePainting):
    """
    How the skin looks: pebbled outside, green turning purple-black as the fruit ripens,
    with pale dots that fade as it darkens; pale green inside; dark green where cut.

    The outside and the inside each lie in a band of their own by their turn round the
    long axis across and their height up; faces cut through the skin lie in a third.
    """

    width: int = 1024
    """
    The painting's width in pixels, a full turn round the long axis.
    """

    height: int = 768
    """
    The painting's height in pixels, over all its bands.
    """

    roughness: float = 0.65
    """
    How rough the skin is: the pebbled outside scatters most light.
    """

    outside: TextureBand = field(
        default_factory=lambda: TextureBand(top=0.0, bottom=0.8)
    )
    """
    The band the outside of the skin is mapped onto, by its turn round the long axis
    across and its height up.
    """

    inside: TextureBand = field(
        default_factory=lambda: TextureBand(top=0.8, bottom=0.95)
    )
    """
    The band the inside of the skin, against the flesh, is mapped onto.
    """

    cut: TextureBand = field(default_factory=lambda: TextureBand(top=0.95, bottom=1.0))
    """
    The band the faces cut through the skin are mapped onto.
    """

    unripe_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.22, green=0.34, blue=0.09, opacity=1.0
        )
    )
    """
    The colour of the outside of an unripe fruit.
    """

    ripe_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.13, green=0.08, blue=0.09, opacity=1.0
        )
    )
    """
    The purple-black of the outside of an overripe fruit.
    """

    colour_spread: float = 0.2
    """
    Spread of a fruit's colour round its ripeness, as a share of the way to ripe.
    """

    inside_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.62, green=0.68, blue=0.28, opacity=1.0
        )
    )
    """
    The colour of the inside of the skin.
    """

    cut_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.17, green=0.26, blue=0.07, opacity=1.0
        )
    )
    """
    The colour of a face cut through the skin.
    """

    dot_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.6, green=0.58, blue=0.3, opacity=1.0
        )
    )
    """
    The colour of the pale dots on the outside of an unripe fruit.
    """

    dot_share: float = 0.012
    """
    The share of the outside the pale dots cover.
    """

    pebble_size: float = 0.0012
    """
    How wide the pebbles of the outside are, in metres.
    """

    swell_size: float = 0.0036
    """
    Width of the widest swell of the pebbled relief, in metres.
    """

    grain_size: float = 0.0004
    """
    How wide the fine grain on the pebbles is, in metres.
    """

    fine_relief: float = 0.4
    """
    How high the fine grain on the pebbles stands against the pebbles themselves.
    """

    dot_size: float = 0.0003
    """
    How wide a pale dot on the outside is, in metres.
    """

    mottle_size: float = 0.008
    """
    How wide the patches of lighter and darker colour on the outside are, in metres.
    """

    mottle_contrast: float = 0.07
    """
    How much the colour of those patches varies, as a share per standard deviation.
    """

    pebble_contrast: float = 0.18
    """
    How much lighter a pebble's top is than its foot, per deviation of the relief.
    """

    pebble_height: float = 0.00015
    """
    How high a pebble stands, per standard deviation of the relief, in metres.
    """

    inside_contrast: float = 0.05
    """
    How much the colour of the inside varies, as a share per standard deviation.
    """

    inside_grain: float = 0.001
    """
    How wide the grain of the inside is, in metres.
    """

    def paint(
        self, *, shape: FruitShape, ripening: float, generator: np.random.Generator
    ) -> TissueLook:
        colour = np.empty((self.height, self.width, 3))
        bumps = np.full((self.height, self.width, 3), (0.5, 0.5, 1.0))
        across = 2.0 * np.pi * shape.widest_radius / self.width
        outside = self.outside.rows(height=self.height)
        outside_pixel = PixelSize(
            up=shape.length / (outside.stop - outside.start), across=across
        )
        relief = self.pebbled_relief(
            size=(outside.stop - outside.start, self.width),
            pixel=outside_pixel,
            generator=generator,
        )
        colour[outside] = self.outside_colours(
            relief=relief, pixel=outside_pixel, ripening=ripening, generator=generator
        )
        bumps[outside] = self.bump_normals(relief=relief, pixel=outside_pixel)
        inside = self.inside.rows(height=self.height)
        inside_pixel = PixelSize(
            up=shape.length / (inside.stop - inside.start), across=across
        )
        grain = self.smooth_noise(
            size=(inside.stop - inside.start, self.width),
            feature_size=inside_pixel.pixels(width=self.inside_grain),
            generator=generator,
        )
        colour[inside] = (
            np.asarray(self.inside_colour.to_red_green_blue())
            * (1.0 + self.inside_contrast * grain)[..., None]
        )
        colour[self.cut.rows(height=self.height)] = self.cut_colour.to_red_green_blue()
        return TissueLook(
            colour=self.eight_bit(colours=colour),
            bumps=self.eight_bit(colours=bumps),
            roughness=self.roughness,
        )

    def pebbled_relief(
        self,
        *,
        size: tuple[int, int],
        pixel: PixelSize,
        generator: np.random.Generator,
    ) -> np.ndarray:
        """
        :param size: How many rows and columns the band of the outside has.
        :param pixel: How large its pixels are on the skin.
        :param generator: Draws the fruit's own pattern.
        :return: How high the outside's pebbles stand at each pixel of its band, in
            standard deviations.
        """
        relief = self.smooth_noise(
            size=size,
            feature_size=pixel.pixels(width=self.pebble_size),
            generator=generator,
            largest_feature_size=pixel.pixels(width=self.swell_size),
        ) + self.fine_relief * self.smooth_noise(
            size=size,
            feature_size=pixel.pixels(width=self.grain_size),
            generator=generator,
            largest_feature_size=pixel.pixels(width=self.pebble_size),
        )
        return relief / relief.std()

    def outside_colours(
        self,
        *,
        relief: np.ndarray,
        pixel: PixelSize,
        ripening: float,
        generator: np.random.Generator,
    ) -> np.ndarray:
        """
        :param relief: How high the outside's pebbles stand at each pixel of its band.
        :param pixel: How large its pixels are on the skin.
        :param ripening: How far the fruit has ripened, from 0 when unripe to 1 when
            overripe.
        :param generator: Draws the fruit's own pattern.
        :return: The colour of each pixel: the fruit's colour for its ripeness, lighter
            on the pebbles' tops and in patches, with pale dots that fade as it darkens.
        """
        turned = float(
            np.clip(ripening + generator.normal(scale=self.colour_spread), 0.0, 1.0)
        )
        base = (1.0 - turned) * np.asarray(
            self.unripe_colour.to_red_green_blue()
        ) + turned * np.asarray(self.ripe_colour.to_red_green_blue())
        mottles = self.smooth_noise(
            size=relief.shape,
            feature_size=pixel.pixels(width=self.mottle_size),
            generator=generator,
        )
        colours = (
            base
            * (1.0 + self.pebble_contrast * relief + self.mottle_contrast * mottles)[
                ..., None
            ]
        )
        dot_noise = self.smooth_noise(
            size=relief.shape,
            feature_size=pixel.pixels(width=self.dot_size),
            generator=generator,
        )
        dots = dot_noise > np.quantile(dot_noise, 1.0 - self.dot_share)
        colours[dots] = turned * colours[dots] + (1.0 - turned) * np.asarray(
            self.dot_colour.to_red_green_blue()
        )
        return colours

    def bump_normals(self, *, relief: np.ndarray, pixel: PixelSize) -> np.ndarray:
        """
        :param relief: How high the outside's pebbles stand at each pixel of its band.
        :param pixel: How large its pixels are on the skin.
        :return: Which way the outside faces at each pixel, tilted by the pebbles, as
            the colours of a normal map.
        """
        slope_up = np.gradient(relief, axis=0) * self.pebble_height / pixel.up
        slope_across = np.gradient(relief, axis=1) * self.pebble_height / pixel.across
        normals = np.stack([-slope_across, slope_up, np.ones_like(relief)], axis=-1)
        return (normals / np.linalg.norm(normals, axis=-1, keepdims=True) + 1.0) / 2.0

    def texture_coordinates(
        self,
        *,
        corners: np.ndarray,
        kinds: np.ndarray,
        normals: np.ndarray,
        shape: FruitShape,
    ) -> np.ndarray:
        heights = shape.height_shares(points=corners)
        outward = (
            np.einsum("ij,ij->i", normals, corners.mean(axis=1) - shape.centre) > 0.0
        )
        own = kinds == SurfaceKind.OWN
        up = np.where(
            (own & outward)[:, None],
            self.outside.texture_heights(shares=heights, height=self.height),
            np.where(
                (own & ~outward)[:, None],
                self.inside.texture_heights(shares=heights, height=self.height),
                self.cut.texture_heights(
                    shares=np.full_like(heights, 0.5), height=self.height
                ),
            ),
        )
        return np.stack([self.wrapped_turns(corners=corners), up], axis=-1)


@dataclass(kw_only=True)
class DepthColour:
    """
    The colour of the flesh at one depth under the skin.
    """

    depth: float
    """
    The depth in metres under the outside of the skin.
    """

    colour: Color
    """
    The colour there.
    """


@dataclass(kw_only=True)
class FleshPainting(TissuePainting):
    """
    How the flesh looks: bright green just under the skin, turning yellow-green and then
    pale yellow deeper in, streaked by fibres running from the stem to the base.

    Every point of the flesh lies across the painting by its depth under the skin and up
    it by its height.
    """

    width: int = 256
    """
    The painting's width in pixels, from no depth to :attr:`deepest`.
    """

    height: int = 512
    """
    The painting's height in pixels, from the base to the stem.
    """

    roughness: float = 0.35
    """
    How rough the flesh is: moist, it shines a little.
    """

    deepest: float = 0.02
    """
    Depth under the skin at the painting's right edge, in metres.
    """

    colours: list[DepthColour] = field(
        default_factory=lambda: [
            DepthColour(
                depth=0.0,
                colour=Color.from_red_green_blue(
                    red=0.2, green=0.32, blue=0.08, opacity=1.0
                ),
            ),
            DepthColour(
                depth=0.0015,
                colour=Color.from_red_green_blue(
                    red=0.4, green=0.58, blue=0.12, opacity=1.0
                ),
            ),
            DepthColour(
                depth=0.0035,
                colour=Color.from_red_green_blue(
                    red=0.5, green=0.67, blue=0.17, opacity=1.0
                ),
            ),
            DepthColour(
                depth=0.008,
                colour=Color.from_red_green_blue(
                    red=0.78, green=0.8, blue=0.3, opacity=1.0
                ),
            ),
            DepthColour(
                depth=0.014,
                colour=Color.from_red_green_blue(
                    red=0.93, green=0.89, blue=0.52, opacity=1.0
                ),
            ),
        ]
    )
    """
    The colour of the flesh at depths under the skin, from the shallowest; in between
    it changes evenly.
    """

    fibre_length: float = 0.006
    """
    How long a fibre is, along the long axis, in metres.
    """

    fibre_width: float = 0.0004
    """
    How wide a fibre is, across the depth, in metres.
    """

    fibre_contrast: float = 0.03
    """
    How much the colour varies across the fibres, as a share per standard deviation.
    """

    whole: TextureBand = field(default_factory=lambda: TextureBand(top=0.0, bottom=1.0))
    """
    The band the flesh is mapped onto: the whole painting.
    """

    def depth_colours(self, *, depths: np.ndarray) -> np.ndarray:
        """
        :param depths: Depths under the skin, in metres.
        :return: The colour of the flesh at each depth, without its fibres, in red,
            green and blue along a last axis.
        """
        known = [stop.depth for stop in self.colours]
        rgb = np.array([stop.colour.to_red_green_blue() for stop in self.colours])
        return np.stack(
            [np.interp(depths, known, rgb[:, channel]) for channel in range(3)],
            axis=-1,
        )

    def paint(
        self, *, shape: FruitShape, ripening: float, generator: np.random.Generator
    ) -> TissueLook:
        depths = (np.arange(self.width) + 0.5) / self.width * self.deepest
        pixel = PixelSize(
            up=shape.length / self.height, across=self.deepest / self.width
        )
        fibres = self.smooth_noise(
            size=(self.height, self.width),
            feature_size=(
                self.fibre_length / pixel.up,
                self.fibre_width / pixel.across,
            ),
            generator=generator,
        )
        colour = (
            self.depth_colours(depths=depths)[None, :, :]
            * (1.0 + self.fibre_contrast * fibres)[..., None]
        )
        return TissueLook(
            colour=self.eight_bit(colours=colour), roughness=self.roughness
        )

    def texture_coordinates(
        self,
        *,
        corners: np.ndarray,
        kinds: np.ndarray,
        normals: np.ndarray,
        shape: FruitShape,
    ) -> np.ndarray:
        depths = np.clip(
            shape.depths_under_skin(points=corners) / self.deepest, 0.0, 1.0
        )
        across = (0.5 + depths * (self.width - 1.0)) / self.width
        up = self.whole.texture_heights(
            shares=shape.height_shares(points=corners), height=self.height
        )
        return np.stack([across, up], axis=-1)


@dataclass(kw_only=True)
class PitPainting(TissuePainting):
    """
    How the pit looks: a brown coat with lighter patches and darker veins.

    The pit lies across the painting by its turn round the long axis and up it by its
    height between its bottom and its top.
    """

    width: int = 512
    """
    The painting's width in pixels, a full turn round the long axis.
    """

    height: int = 256
    """
    The painting's height in pixels, from the pit's bottom to its top.
    """

    roughness: float = 0.45
    """
    How rough the pit's coat is.
    """

    coat_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.43, green=0.26, blue=0.14, opacity=1.0
        )
    )
    """
    The colour of the pit's coat.
    """

    patch_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.62, green=0.46, blue=0.28, opacity=1.0
        )
    )
    """
    The colour of the lighter patches on the coat.
    """

    vein_colour: Color = field(
        default_factory=lambda: Color.from_red_green_blue(
            red=0.28, green=0.16, blue=0.09, opacity=1.0
        )
    )
    """
    The colour of the veins on the coat.
    """

    patch_size: float = 0.004
    """
    How wide a patch is, in metres.
    """

    vein_spacing: float = 0.003
    """
    How far apart the veins run, in metres.
    """

    vein_share: float = 0.06
    """
    The share of the coat the veins cover.
    """

    patch_sharpness: float = 2.0
    """
    How sharply a patch's edge turns from the coat's colour, per deviation of noise.
    """

    whole: TextureBand = field(default_factory=lambda: TextureBand(top=0.0, bottom=1.0))
    """
    The band the pit is mapped onto: the whole painting.
    """

    def paint(
        self, *, shape: FruitShape, ripening: float, generator: np.random.Generator
    ) -> TissueLook:
        size = (self.height, self.width)
        pit_height = shape.pit_top - shape.pit_bottom
        pixel = PixelSize(
            up=pit_height / self.height, across=np.pi * pit_height / self.width
        )
        patches = self.smooth_noise(
            size=size,
            feature_size=pixel.pixels(width=self.patch_size),
            generator=generator,
        )
        veins = self.smooth_noise(
            size=size,
            feature_size=pixel.pixels(width=self.vein_spacing),
            generator=generator,
        )
        coat = np.asarray(self.coat_colour.to_red_green_blue())
        patchiness = 1.0 / (1.0 + np.exp(-self.patch_sharpness * patches))
        colour = coat + patchiness[..., None] * (
            np.asarray(self.patch_colour.to_red_green_blue()) - coat
        )
        on_vein = np.abs(veins) < np.quantile(np.abs(veins), self.vein_share)
        colour[on_vein] = self.vein_colour.to_red_green_blue()
        return TissueLook(
            colour=self.eight_bit(colours=colour), roughness=self.roughness
        )

    def texture_coordinates(
        self,
        *,
        corners: np.ndarray,
        kinds: np.ndarray,
        normals: np.ndarray,
        shape: FruitShape,
    ) -> np.ndarray:
        up = self.whole.texture_heights(
            shares=shape.pit_height_shares(points=corners), height=self.height
        )
        return np.stack([self.wrapped_turns(corners=corners), up], axis=-1)


# %% faces a knife cut


@dataclass(kw_only=True)
class CutFaceRefinement:
    """
    Points added inside a face a knife cut, on rings ever farther in from its outline,
    so that a painting that changes with the depth under the skin shows across the face.
    The outline stays as it was, so the face still joins the surface round it.
    """

    materials: frozenset[FruitMaterial] = frozenset({FruitMaterial.FLESH})
    """
    The materials whose cut faces get the rings: those painted by depth.
    """

    ring_depths: tuple[float, ...] = (0.0015, 0.004, 0.008, 0.013)
    """
    How far in from the outline each ring lies, in metres, from the outermost.
    """

    simplification: float = 0.0003
    """
    How far a ring may stray from the outline's exact offset, in metres.
    """

    def refine(
        self, *, vertices: np.ndarray, triangles: np.ndarray
    ) -> tuple[np.ndarray, np.ndarray]:
        """
        :param vertices: The vertices of the surface the face belongs to, in metres.
        :param triangles: The face's triangles, which lie in one plane.
        :return: The vertices followed by those added inside the face, and the face's
            triangles over them; both as they were if the outline meets itself or the
            face has no area.
        """
        loops = self.outline_loops(triangles=triangles)
        if loops is None:
            return vertices, triangles
        corners = vertices[triangles]
        normal = np.cross(
            corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
        ).sum(axis=0)
        if not np.linalg.norm(normal) > 0.0:
            return vertices, triangles
        normal /= np.linalg.norm(normal)
        across = np.cross(normal, np.eye(3)[np.argmin(np.abs(normal))])
        across /= np.linalg.norm(across)
        axes = np.stack([across, np.cross(normal, across)])
        origin = vertices[loops[0][0]]
        outer_loops = [(vertices[loop] - origin) @ axes.T for loop in loops]
        section = manifold3d.CrossSection(outer_loops, manifold3d.FillRule.Positive)
        if section.area() <= 0.0:
            return vertices, triangles
        points, refined = [vertices], []
        outer_indices = [np.asarray(loop) for loop in loops]
        count = len(vertices)
        for depth in self.ring_depths:
            ring = section.offset(-depth, manifold3d.JoinType.Miter, 2.0).simplify(
                self.simplification
            )
            if ring.is_empty():
                break
            ring_loops = ring.to_polygons()
            ring_indices = []
            for loop in ring_loops:
                ring_indices.append(np.arange(count, count + len(loop)))
                points.append(origin + loop @ axes)
                count += len(loop)
            band = manifold3d.triangulate(
                outer_loops + [loop[::-1] for loop in ring_loops]
            )
            band_indices = np.concatenate(
                outer_indices + [indices[::-1] for indices in ring_indices]
            )
            refined.append(band_indices[band])
            outer_loops, outer_indices = ring_loops, ring_indices
        refined.append(
            np.concatenate(outer_indices)[manifold3d.triangulate(outer_loops)]
        )
        return np.concatenate(points), np.concatenate(refined)

    @staticmethod
    def outline_loops(*, triangles: np.ndarray) -> list[list[int]] | None:
        """
        :param triangles: Triangles that together form faces in one plane.
        :return: The indices of the vertices round each loop of their outline, in the
            direction the triangles run round them; None if the outline meets itself.
        """
        edges = np.concatenate(
            [triangles[:, [0, 1]], triangles[:, [1, 2]], triangles[:, [2, 0]]]
        ).tolist()
        inner = {(first, second) for first, second in edges}
        following: dict[int, int] = {}
        for first, second in edges:
            if (second, first) in inner:
                continue
            if first in following:
                return None
            following[first] = second
        loops, visited = [], set()
        for start in following:
            if start in visited:
                continue
            loop, vertex = [], start
            while vertex not in visited:
                visited.add(vertex)
                loop.append(vertex)
                vertex = following[vertex]
            loops.append(loop)
        return loops


# %% a part's surface


@dataclass(kw_only=True)
class PartSurface:
    """
    A part's surface as a triangle mesh in the frame of its piece's body, and, if the
    fruit is painted, where in its material's painting each corner of each triangle lies
    and which way the surface faces there.
    """

    vertices: np.ndarray
    """
    The vertices, one per row, in metres.
    """

    triangles: np.ndarray
    """
    The triangles, as the indices of their three vertices, one per row, running round
    them anticlockwise seen from outside.
    """

    texture_coordinates: np.ndarray | None = None
    """
    Where in the painting each corner of each triangle lies, three per triangle; None
    for a surface of one plain colour.
    """

    corner_normals: np.ndarray | None = None
    """
    Which way the surface faces at each corner of each triangle, three per triangle:
    smoothly over the fruit's own surface, flat over a face a knife cut; None to leave
    it to whoever draws the surface.
    """

    agreement_decimals: int = 6
    """
    Decimals to which the values at a vertex's corners agree for it to stay whole.
    """

    @classmethod
    def from_triangle_mesh(cls, *, mesh: trimesh.Trimesh) -> PartSurface:
        """
        :param mesh: A triangle mesh.
        :return: The surface of one plain colour it describes.
        """
        return cls(
            vertices=np.asarray(mesh.vertices, dtype=float),
            triangles=np.asarray(mesh.faces, dtype=int),
        )

    def add_mesh(self, *, spec: mujoco.MjSpec, name: str) -> mujoco.MjsMesh:
        """
        Add the surface to a scene as a mesh, with its texture coordinates where it has
        them; a vertex whose corners face different ways, along a sharp edge, is split,
        so that the scene's smooth normals keep the edge sharp.

        :param spec: The scene.
        :param name: The name of the mesh.
        :return: The mesh.
        """
        if self.texture_coordinates is None:
            return spec.add_mesh(
                name=name,
                uservert=self.vertices.ravel(),
                userface=self.triangles.ravel(),
            )
        first_corners, triangles = self.split_vertices(
            corner_values=[self.corner_normals.reshape(-1, 3)]
        )
        mesh = spec.add_mesh(
            name=name,
            uservert=self.vertices[self.triangles.ravel()[first_corners]].ravel(),
            userface=triangles.ravel(),
            usertexcoord=self.texture_coordinates.ravel(),
            userfacetexcoord=np.arange(self.triangles.size),
        )
        mesh.smoothnormal = True
        return mesh

    def split_vertices(
        self, *, corner_values: list[np.ndarray]
    ) -> tuple[np.ndarray, np.ndarray]:
        """
        Split each vertex whose corners disagree on some values into one vertex per set
        of values they agree on.

        :param corner_values: Values at each corner of each triangle, one row per
            corner, three corners per triangle in turn.
        :return: For each vertex after the split, the first corner that has it, and the
            triangles over the vertices after the split.
        """
        corners = np.column_stack(
            [
                self.triangles.ravel(),
                *(
                    np.round(values, self.agreement_decimals)
                    for values in corner_values
                ),
            ]
        )
        _, first_corners, corner_vertices = np.unique(
            corners, axis=0, return_index=True, return_inverse=True
        )
        return first_corners, corner_vertices.reshape(-1, 3)

    def painted_mesh(
        self, *, tissue: TissueLook, compression_level: int = 1
    ) -> trimesh.Trimesh:
        """
        :param tissue: How the part's material looks.
        :param compression_level: How hard the paintings are compressed once the mesh is
            saved, as :attr:`ImageSaveOption.COMPRESSION_LEVEL` measures it.
        :return: The surface as a triangle mesh carrying the material's painting, bumps
            and roughness, for files such as glTF that hold their paintings; a vertex is
            split where its corners differ, so each vertex has one texture coordinate
            and one normal.
        """
        normals = self.corner_normals.reshape(-1, 3)
        coordinates = self.texture_coordinates.reshape(-1, 2)
        first_corners, triangles = self.split_vertices(
            corner_values=[normals, coordinates]
        )
        material = trimesh.visual.material.PBRMaterial(
            baseColorTexture=self.painting(
                pixels=tissue.colour, compression_level=compression_level
            ),
            normalTexture=(
                None
                if tissue.bumps is None
                else self.painting(
                    pixels=tissue.bumps, compression_level=compression_level
                )
            ),
            metallicFactor=0.0,
            roughnessFactor=tissue.roughness,
        )
        return trimesh.Trimesh(
            vertices=self.vertices[self.triangles.ravel()[first_corners]],
            faces=triangles,
            vertex_normals=normals[first_corners],
            visual=trimesh.visual.TextureVisuals(
                uv=coordinates[first_corners], material=material
            ),
            process=False,
        )

    @staticmethod
    def painting(*, pixels: np.ndarray, compression_level: int) -> PIL.Image.Image:
        """
        :param pixels: A painting's pixels, as rows of red, green and blue from 0 to 255.
        :param compression_level: How hard the painting is compressed once it is saved,
            as :attr:`ImageSaveOption.COMPRESSION_LEVEL` measures it.
        :return: The painting as an image saved at that compression level.
        """
        image = PIL.Image.fromarray(pixels)
        image.encoderinfo = {ImageSaveOption.COMPRESSION_LEVEL: compression_level}
        return image


# %% the look of one fruit


@dataclass(kw_only=True)
class AvocadoAppearance:
    """
    How avocados look, before a fruit's seed and ripeness make one look like itself.
    """

    skin: SkinPainting = field(default_factory=SkinPainting)
    """
    How the skin looks.
    """

    flesh: FleshPainting = field(default_factory=FleshPainting)
    """
    How the flesh looks.
    """

    pit: PitPainting = field(default_factory=PitPainting)
    """
    How the pit looks.
    """

    bruise: FleshPainting = field(
        default_factory=lambda: FleshPainting(
            roughness=0.6,
            colours=[
                DepthColour(
                    depth=0.0,
                    colour=Color.from_red_green_blue(
                        red=0.22, green=0.13, blue=0.05, opacity=1.0
                    ),
                ),
                DepthColour(
                    depth=0.003,
                    colour=Color.from_red_green_blue(
                        red=0.4, green=0.27, blue=0.1, opacity=1.0
                    ),
                ),
                DepthColour(
                    depth=0.008,
                    colour=Color.from_red_green_blue(
                        red=0.52, green=0.4, blue=0.18, opacity=1.0
                    ),
                ),
            ],
        )
    )
    """
    How bruised flesh looks: brown, darkest just under the skin, and dull; it lies in
    its painting as the flesh lies in the flesh's.
    """

    refinement: CutFaceRefinement = field(default_factory=CutFaceRefinement)
    """
    The points added inside cut faces, so that their painting shows across them.
    """

    unknown_ripening: float = 0.5
    """
    How ripe a fruit of no particular ripeness looks, from 0 to 1.
    """

    seed: int = 0
    """
    The seed the pattern of a fruit of no particular ripeness is drawn from.
    """

    flatness: float = 1e-6
    """
    Distance from one plane within which a cut is a flat face, in metres.
    """

    def tissue_painting(self, *, material: FruitMaterial) -> TissuePainting:
        """
        :param material: A material of the fruit.
        :return: How that material looks.
        """
        return {
            FruitMaterial.SKIN: self.skin,
            FruitMaterial.FLESH: self.flesh,
            FruitMaterial.PIT: self.pit,
        }[material]


@dataclass(kw_only=True)
class FruitLook:
    """
    How one avocado looks: the painting of each of its materials, and the whole fruit's
    shape, which maps a point of any piece cut from it onto them.
    """

    appearance: AvocadoAppearance
    """
    How avocados look.
    """

    shape: FruitShape
    """
    The whole fruit's shape.
    """

    own_surfaces: frozenset[int]
    """
    The ids the solid geometry gave the surfaces of the whole fruit's parts, which every
    triangle of the fruit's own surface keeps through cuts.
    """

    tissues: dict[FruitMaterial, TissueLook]
    """
    How each material of the fruit looks.
    """

    bruise: TissueLook
    """
    How the fruit's bruised flesh looks.
    """

    @classmethod
    def from_solids(
        cls,
        *,
        appearance: AvocadoAppearance,
        solids: dict[FruitMaterial, manifold3d.Manifold],
        ripening: float,
        generator: np.random.Generator,
    ) -> FruitLook:
        """
        :param appearance: How avocados look.
        :param solids: The whole fruit's part of each material, in its frame, as read
            from its meshes before any cut.
        :param ripening: How far the fruit has ripened, from 0 when unripe to 1 when
            overripe.
        :param generator: Draws the fruit's own pattern.
        :return: How the fruit looks.
        """
        shape = FruitShape.from_solids(solids=solids)
        return cls(
            appearance=appearance,
            shape=shape,
            own_surfaces=frozenset(
                int(surface)
                for solid in solids.values()
                for surface in solid.to_mesh().run_original_id
            ),
            tissues={
                material: appearance.tissue_painting(material=material).paint(
                    shape=shape, ripening=ripening, generator=generator
                )
                for material in solids
            },
            bruise=appearance.bruise.paint(
                shape=shape, ripening=ripening, generator=generator
            ),
        )

    def part_surface(
        self, *, material: FruitMaterial, solid: manifold3d.Manifold
    ) -> PartSurface:
        """
        :param material: What a part of a piece of this fruit is made of.
        :param solid: The part's shape, in the fruit's frame, which its piece's body
            keeps.
        :return: The part's surface, painted where it lay in the fruit, its flat cut
            faces, whose corners lie within :attr:`AvocadoAppearance.flatness` of one
            plane, refined if :attr:`AvocadoAppearance.refinement` refines them.
        """
        mesh = solid.to_mesh()
        vertices = np.asarray(mesh.vert_properties, dtype=float)[:, :3]
        all_triangles = np.asarray(mesh.tri_verts, dtype=int)
        surfaces = np.repeat(
            np.asarray(mesh.run_original_id), np.diff(np.asarray(mesh.run_index)) // 3
        )
        refinement = self.appearance.refinement
        triangles, kinds = [], []
        for surface in np.unique(surfaces):
            on_surface = surfaces == surface
            surface_triangles = all_triangles[on_surface]
            corners = vertices[surface_triangles]
            normal = np.cross(
                corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
            ).sum(axis=0)
            points = corners.reshape(-1, 3)
            flat = np.abs(
                (points - points.mean(axis=0)) @ normal
            ).max() <= self.appearance.flatness * np.linalg.norm(normal)
            if int(surface) in self.own_surfaces:
                kind = SurfaceKind.OWN
            elif flat:
                kind = SurfaceKind.FLAT_CUT
            else:
                kind = SurfaceKind.CURVED_CUT
            if kind == SurfaceKind.FLAT_CUT and material in refinement.materials:
                vertices, surface_triangles = refinement.refine(
                    vertices=vertices, triangles=surface_triangles
                )
            triangles.append(surface_triangles)
            kinds.append(np.full(len(surface_triangles), kind))
        triangles, kinds = np.concatenate(triangles), np.concatenate(kinds)
        normals = trimesh.Trimesh(vertices, triangles, process=False).face_normals
        painting = self.appearance.tissue_painting(material=material)
        return PartSurface(
            vertices=vertices,
            triangles=triangles,
            texture_coordinates=painting.texture_coordinates(
                corners=vertices[triangles],
                kinds=kinds,
                normals=normals,
                shape=self.shape,
            ),
            corner_normals=self.corner_normals(
                vertices=vertices, triangles=triangles, kinds=kinds, normals=normals
            ),
        )

    @staticmethod
    def corner_normals(
        *,
        vertices: np.ndarray,
        triangles: np.ndarray,
        kinds: np.ndarray,
        normals: np.ndarray,
    ) -> np.ndarray:
        """
        :param vertices: The vertices of a part's surface.
        :param triangles: Its triangles.
        :param kinds: Where each triangle comes from, as :class:`SurfaceKind` values.
        :param normals: Which way each triangle faces.
        :return: Which way the surface faces at each corner: the mean of the rounded
            triangles round the corner's vertex, weighted by their area, at a corner of
            a rounded triangle; the face's own at a corner of a flat cut face.
        """
        rounded = kinds != SurfaceKind.FLAT_CUT
        corners = vertices[triangles]
        weighted = np.cross(
            corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
        )
        summed = np.zeros_like(vertices)
        for corner in range(3):
            np.add.at(summed, triangles[rounded, corner], weighted[rounded])
        lengths = np.linalg.norm(summed, axis=1, keepdims=True)
        smooth = np.divide(
            summed, lengths, out=np.zeros_like(summed), where=lengths > 0.0
        )[triangles]
        use_smooth = rounded[:, None] & (np.linalg.norm(smooth, axis=2) > 0.0)
        return np.where(use_smooth[..., None], smooth, normals[:, None, :])

    def add_textures(
        self,
        *,
        spec: mujoco.MjSpec,
        material_names: dict[FruitMaterial, str],
        bruise_material_name: str,
    ) -> None:
        """
        Add each material's painting and the bruise's to a scene, and let the scene's
        material that draws that material of the fruit, or its bruised flesh, show it.

        :param spec: The scene.
        :param material_names: The name of the scene's material drawing each material.
        :param bruise_material_name: The name of the scene's material drawing bruised
            flesh.
        """
        paintings = [
            (material_names[material], tissue)
            for material, tissue in self.tissues.items()
        ]
        paintings.append((bruise_material_name, self.bruise))
        for material_name, tissue in paintings:
            name = f"{material_name}_painting"
            height, width, channels = tissue.colour.shape
            texture = spec.add_texture(
                name=name,
                type=mujoco.mjtTexture.mjTEXTURE_2D,
                width=width,
                height=height,
                nchannel=channels,
            )
            texture.data = np.flipud(tissue.colour).tobytes()
            scene_material = spec.material(material_name)
            scene_material.rgba = [1.0, 1.0, 1.0, 1.0]
            scene_material.textures[mujoco.mjtTextureRole.mjTEXROLE_RGB] = name
