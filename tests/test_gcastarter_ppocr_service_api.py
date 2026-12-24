def test_ppocr_service_is_the_async_ocr_public_type():
    from agents._gcastarter.ppocr_service import PPOCRService

    service = PPOCRService(None, processor_factory=lambda: lambda _image: {})
    try:
        assert service.__class__.__name__ == "PPOCRService"
        assert hasattr(service, "submit")
        assert hasattr(service, "flush")
        assert hasattr(service, "close")
    finally:
        service.close()
