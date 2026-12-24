# PP-OCRv5 Shadow Results

- Processing coverage: 1433/1058 retained observations
- Processing errors: 0
- Total processing latency mean / P50 / P95: 104.0 ms / 101.4 ms / 145.8 ms

## Tesseract vs PP-OCR

Exact transcript agreement is a comparison proxy; ground-truth accuracy is unavailable without labeled text.
Nonempty transcript percentages and token/region counts measure output presence and volume, not transcript completeness.
Comparison errors: 0; reasons: none.
The lifecycle counts below are hypothetical combinations of independent OCR outputs, not gameplay decisions. The additional Tesseract workload runs only with --ocr-comparison.

| Episode | Paired frames | Exact agreement | Character similarity | Nonempty transcript Tesseract / PP-OCR | Recognized tokens Tesseract / PP-OCR | PP-OCR regions | Tesseract latency P50 / P95 | PP-OCR latency P50 / P95 | Hypothetical Tesseract-only / PP-only / agree / conflict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gga-1:cavebots | 180 | 0.0% | 44.3% | 100.0% / 100.0% | 2372 / 2161 | 1113 | 1326.9 ms / 1600.1 ms | 74.8 ms / 104.8 ms | 5 / 0 / 175 / 0 |
- gga-1:cavebots pairing: 180/461 eligible (39.0%); submitted 180, skipped while Tesseract busy 281, comparison errors 0.
| gga-1:cavebots | 181 | 0.0% | 54.9% | 100.0% / 100.0% | 2842 / 3773 | 2012 | 1350.8 ms / 1820.5 ms | 114.2 ms / 160.0 ms | 0 / 0 / 181 / 0 |
- gga-1:cavebots pairing: 181/511 eligible (35.4%); submitted 181, skipped while Tesseract busy 330, comparison errors 0.
| gga-1:cavebots | 194 | 0.0% | 52.9% | 100.0% / 100.0% | 2448 / 3647 | 1912 | 1338.9 ms / 1680.7 ms | 106.5 ms / 157.3 ms | 1 / 0 / 173 / 0 |
- gga-1:cavebots pairing: 194/461 eligible (42.1%); submitted 194, skipped while Tesseract busy 267, comparison errors 0.

- PP-OCR score feedback: 0 valid readings; 0 positive reward credits. Tesseract does not supply score readings.
- Ground-truth recognition accuracy: N/A.
