def test_ppocr_service_is_the_async_ocr_public_type():
    from agents._gcastarter.ppocr_service import PPOCRService

    service = PPOCRService(None, processor_factory=lambda: lambda _image: {})
    try:
        assert service.__class__.__name__ == "PPOCRService"
        assert hasattr(service, "submit")
        assert hasattr(service, "flush")
        assert hasattr(service, "close")
        assert "tesseract_comparator" not in __import__("inspect").signature(
            PPOCRService).parameters
    finally:
        service.close()


def test_old_shadow_module_is_not_part_of_the_public_ocr_api():
    import importlib.util

    assert importlib.util.find_spec("agents._gcastarter.ppocr_shadow") is None
