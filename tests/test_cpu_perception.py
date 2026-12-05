from PIL import Image, ImageDraw
from concurrent.futures import ThreadPoolExecutor
import pytest

from harnesses.cpu.perception import (ObservationImageCache, color_mask,
    connected_components, fill_length, foreground_occupancy)


def test_rgb_hsv_color_masks_and_connected_components():
    image = Image.new("RGB", (20, 10), "black")
    draw = ImageDraw.Draw(image)
    draw.rectangle((1, 2, 4, 5), fill="red")
    draw.rectangle((12, 2, 15, 5), fill="red")
    mask = color_mask(image, [{"lower": (200, 0, 0), "upper": (255, 30, 30)}], tolerance=5)
    assert foreground_occupancy(mask) == 32 / 200
    components = connected_components(mask, min_area=4)
    assert len(components) == 2
    assert components[0].area == components[1].area == 16
    hsv_mask = color_mask(image, [{"lower": (0, 200, 150), "upper": (20, 255, 255)}],
                          color_space="HSV")
    assert foreground_occupancy(hsv_mask) > 0


def test_fill_length_is_monotonic_from_empty_to_full():
    values = []
    for width in (0, 20, 50, 80, 100):
        image = Image.new("L", (100, 12), 0)
        if width:
            ImageDraw.Draw(image).rectangle((0, 0, width - 1, 11), fill=255)
        values.append(fill_length(image))
    assert values == sorted(values)
    assert values[0] == 0
    assert values[-1] == 1


@pytest.mark.parametrize("direction,orientation", [("left", "horizontal"), ("right", "horizontal"),
    ("top", "vertical"), ("bottom", "vertical")])
def test_fill_length_supports_all_anchored_directions(direction, orientation):
    image = Image.new("L", (100, 12), 0)
    if direction == "left": box = (0, 0, 39, 11)
    elif direction == "right": box = (60, 0, 99, 11)
    elif direction == "top": box = (0, 0, 99, 3)
    else: box = (0, 8, 99, 11)
    ImageDraw.Draw(image).rectangle(box, fill=255)
    expected = .4 if orientation == "horizontal" else 4 / 12
    assert fill_length(image, orientation=orientation, direction=direction) == pytest.approx(expected)


def test_color_mask_supports_hsv_hue_wrap_and_rejects_invalid_ranges():
    red = Image.new("RGB", (4, 4), "red")
    wrapped = color_mask(red, [{"lower": (245, 150, 100), "upper": (8, 255, 255)}],
                         color_space="HSV")
    assert foreground_occupancy(wrapped) == 1
    with pytest.raises(ValueError):
        color_mask(red, [{"lower": (1, 0, 0), "upper": (0, 255, 255)}], color_space="RGB")


def test_image_cache_reuses_decode_and_preserves_coordinate_mapping(tmp_path, monkeypatch):
    path = tmp_path / "frame.png"
    Image.new("RGB", (200, 100), "white").save(path)
    cache = ObservationImageCache(max_entries=1)
    first = cache.prepare(path, max_size=(100, 100), mode="L")
    second = cache.prepare(path, max_size=(100, 100), mode="RGB")
    assert first.image.size == second.image.size == (100, 50)
    assert first.to_original(50, 25) == (100, 50)
    assert len(cache._images) == 1


def test_image_cache_concurrent_reads_are_safe(tmp_path):
    path = tmp_path / "frame.png"
    Image.new("RGB", (64, 32), "white").save(path)
    cache = ObservationImageCache(max_entries=2)
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(lambda _: cache.prepare(path, max_size=(24, 24), mode="L").image.size,
                             range(32)))
    assert set(rows) == {(24, 12)}


def test_source_grayscale_is_reused_and_bounded_for_repeated_recognition(tmp_path):
    path = tmp_path / "large_frame.png"
    Image.new("RGB", (1600, 1000), "#38506f").save(path)
    cache = ObservationImageCache(max_entries=2)
    first = cache.load_grayscale(path)
    second = cache.load_grayscale(path)
    assert first is second
    assert first.mode == "L" and first.size == (1600, 1000)
    assert sum(image.width * image.height for image in cache._grayscale.values()) <= cache.max_grayscale_bytes


def test_source_grayscale_cache_supports_concurrent_reads(tmp_path):
    path = tmp_path / "frame.png"
    Image.new("RGB", (120, 80), "white").save(path)
    cache = ObservationImageCache(max_entries=2)
    with ThreadPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(lambda _: cache.load_grayscale(path), range(24)))
    assert all(image.size == (120, 80) for image in rows)
    assert len(cache._grayscale) == 1


def test_connected_components_resumes_without_losing_component_state():
    import time

    mask = Image.new("L", (80, 40), 0)
    ImageDraw.Draw(mask).rectangle((2, 2, 35, 35), fill=255)
    ImageDraw.Draw(mask).rectangle((55, 8, 70, 20), fill=128)
    expected = connected_components(mask, min_area=1)
    progress = {}
    partial = connected_components(mask, min_area=1,
        deadline_s=time.perf_counter() - 1, progress=progress)
    assert partial == []
    assert progress["complete"] is False
    # Initialization is itself resumable: the immutable source image is kept
    # until the deadline permits its one-time binary conversion.
    assert progress["source_mask_image"].size == mask.size
    # A subsequent caller image cannot replace the original source mask.
    connected_components(Image.new("L", mask.size, 0), min_area=1, progress=progress)
    assert progress["complete"] is True
    assert [(row.area, row.bbox, row.centroid) for row in progress["components"]] == [
        (row.area, row.bbox, row.centroid) for row in expected]


def test_dense_connected_component_scanning_respects_expired_deadline():
    import time

    mask = Image.new("L", (128, 128), 255)
    state = {}
    connected_components(mask, deadline_s=time.perf_counter() - 1, progress=state)
    assert not state["complete"]
    assert state["scan_position"] == 0
    assert state["component"] is None


def test_color_mask_preparation_resumes_by_rows_and_matches_uninterrupted_result():
    import time
    from harnesses.cpu.perception import color_mask

    image = Image.new("RGB", (96, 64), "black")
    ImageDraw.Draw(image).rectangle((8, 4, 80, 58), fill=(20, 180, 40))
    ranges = ({"lower": [10, 160, 30], "upper": [30, 200, 60]},)
    expected = color_mask(image, ranges)
    state = {}
    partial = color_mask(image, ranges, rows_per_slice=1,
        deadline_s=time.perf_counter() + .0001, progress=state)
    assert partial is None
    assert state["row"] < image.height
    assert "mask_image" in state
    for _ in range(image.height + 2):
        partial = color_mask(image, ranges, rows_per_slice=1,
            deadline_s=time.perf_counter() + .05, progress=state)
        if partial is not None:
            break
    assert partial is not None
    assert partial.tobytes() == expected.tobytes()
