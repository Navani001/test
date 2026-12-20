4.3 Preserve Very Small Text Evaluation

The Preserve Very Small Text parameter was evaluated using the medium dataset at 300 DPI, with the parameter both enabled and disabled.

Configuration Comparison:

Preserve Very Small Text| Configuration| Bag-of-Words F1| Line Exact F1| Line Fuzzy F1
Disabled| Without small-text preservation| —| —| —
Enabled| With small-text preservation| —| —| —

Observations:

- Enabling the parameter increased the measured extraction accuracy.
- However, the improvement was primarily due to additional noise and randomly generated words rather than correct text recognition.
- Therefore, the higher accuracy did not represent an actual improvement in extraction quality.

4.4 Extraction Mode Evaluation

LiteParse provides Auto mode by default, which uses the existing PDF text layer along with OCR processing. Since it does not provide a dedicated OCR-only mode, a custom OCR workflow was developed by rasterizing PDF pages at 300 DPI and supplying the resulting images directly to OCRia Nano.

Both modes were evaluated using the small and medium datasets.

4.4.1 Extraction Mode Comparison

Small Dataset (100 Pages)

Mode| Extraction Approach| Bag-of-Words F1| Line Exact F1| Line Fuzzy F1
Auto| LiteParse native extraction| —| —| —
OCR| Custom rasterization + OCR| —| —| —

Medium Dataset

Mode| Extraction Approach| Bag-of-Words F1| Line Exact F1| Line Fuzzy F1
Auto| LiteParse native extraction| —| —| —
OCR| Custom rasterization + OCR| —| —| —

Observations:

- Auto mode showed reduced accuracy when the existing PDF text layer contained incorrect text or mismatched bounding boxes compared to the visual document content.
- For documents without an existing text layer, the custom OCR workflow produced better extraction results than LiteParse's native rasterization and extraction workflow.
