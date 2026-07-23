from dataclasses import dataclass

from pyopenmeteo.core.exceptions import ValidationError

@dataclass
class PanelOrientation:
    """
    Physical orientation of a solar panel for GTI calculations.

    Required when requesting:
        HourlyVar.GLOBAL_TILTED_IRRADIANCE
        HourlyVar.GLOBAL_TILTED_IRRADIANCE_INSTANT

    Args:
        tilt:    Panel tilt from horizontal, 0–90°.
                 0   = flat/horizontal
                 90  = perfectly vertical
                 nan = horizontal single-axis tracker (up/down axis)

        azimuth: Compass direction the panel faces.
                 0    = south
                 -90  = east
                 90   = west
                 ±180 = north
                 nan  = vertical single-axis tracker (east/west axis)

    If both tilt and azimuth are nan, a bi-axial tracker is assumed.

    Common setups:
        PanelOrientation(tilt=35, azimuth=0)              # fixed, south-facing, 35° slope
        PanelOrientation(tilt=0,  azimuth=0)              # flat roof
        PanelOrientation(tilt=float("nan"), azimuth=0)    # horizontal tracker
        PanelOrientation(tilt=float("nan"), azimuth=float("nan"))  # bi-axial tracker
    """
    tilt: float
    azimuth: float

    def __post_init__(self):
        import math

        if not math.isnan(self.tilt):
            if not (0 <= self.tilt <= 90):
                raise ValidationError(
                    f"tilt must be between 0° and 90°, got {self.tilt}"
                )

        if not math.isnan(self.azimuth):
            if not (-180 <= self.azimuth <= 180):
                raise ValidationError(
                    f"azimuth must be between -180° and 180°, got {self.azimuth}"
                )

    def to_params(self) -> dict:
        return {
            "tilt": self.tilt,
            "azimuth": self.azimuth,
        }
