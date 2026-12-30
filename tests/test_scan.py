import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scan_to_plan import scan, scan_to_plan


def test_no_consent_no_scan():
    with pytest.raises(PermissionError):
        scan("tomato_seedling", consent=False)


def test_every_piece_of_advice_has_a_source():
    out = scan_to_plan("tomato_seedling", consent=True)
    assert out["status"] == "sure" and out["good"]
    assert all(item["source"] for item in out["good"] + out["apart"])


def test_not_sure_means_no_advice():
    out = scan_to_plan("blurry_leaf", consent=True)
    assert out["status"] == "not_sure" and not out["good"] and not out["apart"]


def test_a_plant_poppy_does_not_know():
    assert scan_to_plan("monstera", consent=True)["status"] == "not_in_poppy"
