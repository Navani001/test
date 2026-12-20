Observations:
Auto mode showed faster inference on the small dataset due to the availability of existing PDF text layers, reducing the need for OCR processing.
OCR-only mode required image rasterization and OCR processing, resulting in longer inference times.
The medium dataset contained fewer pages with existing text layers compared to the small dataset. Consequently, Auto mode required more OCR processing, resulting in increased inference time.
The difference in inference time between the datasets highlights the impact of PDF text-layer availability on Auto mode performance.
