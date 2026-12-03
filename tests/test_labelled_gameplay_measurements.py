import json
from pathlib import Path

from PIL import Image
import pytest


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "tests/fixtures/labelled_gameplay_measurements.json"


def test_labelled_measurement_manifest_covers_four_games_and_valid_regions():
    manifest = json.loads(MANIFEST.read_text())
    cases = manifest["cases"]
    assert {case["game"] for case in cases} == {
        "asteroid_capitalist", "blarglike", "cavebots", "off_line"}
    assert len({case["observation_id"] for case in cases}) == 4
    for case in cases:
        assert case["indicators"]
        for indicator in case["indicators"]:
            x, y, width, height = indicator["region"]
            assert 0 <= x < 1 and 0 <= y < 1
            assert width > 0 and height > 0 and x + width <= 1 and y + height <= 1


def test_saved_gameplay_screenshots_match_labelled_fixture_regions():
    manifest = json.loads(MANIFEST.read_text())
    missing = [item["screenshot"] for item in manifest["cases"]
               if not (ROOT / item["screenshot"]).is_file()]
    if missing:
        pytest.skip("local ignored benchmark screenshots are unavailable")
    for case in manifest["cases"]:
        with Image.open(ROOT / case["screenshot"]) as image:
            for indicator in case["indicators"]:
                x, y, width, height = indicator["region"]
                left, top = int(x * image.width), int(y * image.height)
                right, bottom = int((x + width) * image.width), int((y + height) * image.height)
                crop = image.crop((left, top, right, bottom))
                assert crop.width > 0 and crop.height > 0, indicator["label"]


def test_off_line_labelled_blue_entity_is_detected_in_annotated_roi():
    from harnesses.cpu.perception import color_mask, connected_components

    manifest = json.loads(MANIFEST.read_text())
    case = next(row for row in manifest["cases"] if row["game"] == "off_line")
    path = ROOT / case["screenshot"]
    if not path.is_file():
        pytest.skip("local ignored Off Line screenshot is unavailable")
    with Image.open(path) as opened:
        image = opened.convert("RGB")
    indicator = next(row for row in case["indicators"] if row["label"] == "gameplay_entity")
    x, y, width, height = indicator["region"]
    crop = image.crop((int(x * image.width), int(y * image.height),
                       int((x + width) * image.width), int((y + height) * image.height)))
    mask = color_mask(crop, [{"lower": [25, 130, 240], "upper": [35, 160, 255]}])
    components = connected_components(mask, min_area=4)
    assert components
    assert any(0 <= component.centroid[0] < crop.width and 0 <= component.centroid[1] < crop.height
               for component in components)
