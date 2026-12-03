from PIL import Image, ImageDraw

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


def test_image_cache_reuses_decode_and_preserves_coordinate_mapping(tmp_path, monkeypatch):
    path = tmp_path / "frame.png"
    Image.new("RGB", (200, 100), "white").save(path)
    cache = ObservationImageCache(max_entries=1)
    first = cache.prepare(path, max_size=(100, 100), mode="L")
    second = cache.prepare(path, max_size=(100, 100), mode="RGB")
    assert first.image.size == second.image.size == (100, 50)
    assert first.to_original(50, 25) == (100, 50)
    assert len(cache._images) == 1
