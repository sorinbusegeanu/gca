from agents._gcastarter.observation_tools import GetScore, OCRToolInput, ScreenshotEvidence


def _score_result(value):
    request = OCRToolInput(
        source=ScreenshotEvidence(b"image", "observation-1", None, 1.0),
        capabilities={"GetScore": {"status": "found", "value": value}},
    )
    return GetScore(request)


def test_get_score_marks_ambiguous_comma_separator_uncertain():
    result = _score_result("1,234")

    assert result.status == "uncertain"
    assert result.measurements["value"] is None


def test_get_score_marks_ambiguous_dot_separator_uncertain():
    result = _score_result("1.234")

    assert result.status == "uncertain"
    assert result.measurements["value"] is None


def test_get_score_accepts_unambiguous_integer():
    result = _score_result("1234")

    assert result.status == "found"
    assert result.measurements["value"] == 1234
