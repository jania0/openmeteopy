"""Tests for params.solar.PanelOrientation."""

import sys
import os
import math

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pyopenmeteo.params.solar import PanelOrientation
from pyopenmeteo.core.exceptions import ValidationError


class TestPanelOrientationCreation:
    def test_valid_orientation_creates_instance(self):
        panel = PanelOrientation(tilt=35.0, azimuth=0.0)
        assert panel.tilt == 35.0
        assert panel.azimuth == 0.0

    def test_flat_panel_is_valid(self):
        panel = PanelOrientation(tilt=0.0, azimuth=0.0)
        assert panel.tilt == 0.0

    def test_vertical_panel_is_valid(self):
        panel = PanelOrientation(tilt=90.0, azimuth=0.0)
        assert panel.tilt == 90.0

    def test_east_facing_panel_is_valid(self):
        panel = PanelOrientation(tilt=35.0, azimuth=-90.0)
        assert panel.azimuth == -90.0

    def test_west_facing_panel_is_valid(self):
        panel = PanelOrientation(tilt=35.0, azimuth=90.0)
        assert panel.azimuth == 90.0

    def test_north_facing_panel_at_180_is_valid(self):
        panel = PanelOrientation(tilt=35.0, azimuth=180.0)
        assert panel.azimuth == 180.0

    def test_north_facing_panel_at_minus_180_is_valid(self):
        panel = PanelOrientation(tilt=35.0, azimuth=-180.0)
        assert panel.azimuth == -180.0

    def test_nan_tilt_is_valid_for_tracker(self):
        panel = PanelOrientation(tilt=float("nan"), azimuth=0.0)
        assert math.isnan(panel.tilt)

    def test_nan_azimuth_is_valid_for_tracker(self):
        panel = PanelOrientation(tilt=35.0, azimuth=float("nan"))
        assert math.isnan(panel.azimuth)

    def test_both_nan_is_valid_for_bi_axial_tracker(self):
        panel = PanelOrientation(tilt=float("nan"), azimuth=float("nan"))
        assert math.isnan(panel.tilt)
        assert math.isnan(panel.azimuth)


class TestPanelOrientationValidation:
    def test_tilt_below_zero_raises_validation_error(self):
        with pytest.raises(ValidationError, match="tilt"):
            PanelOrientation(tilt=-1.0, azimuth=0.0)

    def test_tilt_above_90_raises_validation_error(self):
        with pytest.raises(ValidationError, match="tilt"):
            PanelOrientation(tilt=91.0, azimuth=0.0)

    def test_azimuth_below_minus_180_raises_validation_error(self):
        with pytest.raises(ValidationError, match="azimuth"):
            PanelOrientation(tilt=35.0, azimuth=-181.0)

    def test_azimuth_above_180_raises_validation_error(self):
        with pytest.raises(ValidationError, match="azimuth"):
            PanelOrientation(tilt=35.0, azimuth=181.0)


class TestPanelOrientationToParams:
    def test_to_params_returns_dict_with_tilt_and_azimuth(self):
        panel = PanelOrientation(tilt=35.0, azimuth=0.0)
        params = panel.to_params()
        assert params == {"tilt": 35.0, "azimuth": 0.0}

    def test_to_params_preserves_negative_azimuth(self):
        panel = PanelOrientation(tilt=45.0, azimuth=-90.0)
        params = panel.to_params()
        assert params["azimuth"] == -90.0

    def test_to_params_returns_dict_type(self):
        panel = PanelOrientation(tilt=35.0, azimuth=0.0)
        assert isinstance(panel.to_params(), dict)
