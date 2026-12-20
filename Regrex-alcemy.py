4. PARAMETER SELECTION AND CONFIGURATION OPTIMIZATION

The LiteParse documentation was reviewed to identify configurable parameters that could influence OCRia Nano's text extraction accuracy and inference performance. Based on this review, DPI, header and footer preservation, small-text preservation, output format, and extraction workflow were selected for evaluation.

Test datasets used:

- Dataset 1 – Small Dataset (100 pages containing commonly encountered medical records).
- Dataset 2 – Large Dataset (1,000 pages containing diverse document categories).

4.1 Available Configuration Parameters

The following parameters were identified from the LiteParse documentation for evaluation:

Parameter| Available options / Default| Description
DPI| Default: 250| Controls PDF rendering resolution before OCR processing.
Keep Furniture| True / False| Controls the preservation of document headers and footers.
Preserve Very Small Text| Enabled / Disabled| Controls the preservation of very small text during extraction.
Output Format| JSON and other supported formats| Determines the format of the extracted document output.

4.2 DPI Selection and Accuracy Evaluation

DPI was evaluated at four different resolutions: 100, 200, 300, and 400 using the 100-page medical record dataset.

The objective was to understand how rendering resolution affects text extraction accuracy and identify an appropriate DPI configuration.

Evaluation metrics:

- Bag-of-Words F1
- Line Exact Match F1
- Line Fuzzy Match F1

DPI| Bag-of-Words F1| Line Exact Match F1| Line Fuzzy Match F1
100| —| —| —
200| —| —| —
300| —| —| —
400| —| —| —

Observations:

- Different DPI settings were evaluated to understand their impact on extraction accuracy.
- Higher DPI increases the image rendering workload and can affect inference time.
- DPI 300 was selected for subsequent evaluations to maintain consistency with the Indra OCR configuration and enable an effective comparison between both OCR solutions.

4.3 Small Text Preservation Evaluation

The "preserve_very_small_text" parameter was evaluated using the 1,000-page dataset to understand its impact on extracting small-sized text across different document categories.

The experiment was conducted with the parameter both enabled and disabled.

Configuration| Observations
Disabled| Produced cleaner extraction outputs with fewer instances of randomly generated text in certain document categories.
Enabled| Extracted additional small-text regions but also introduced more noise, including randomly generated words in certain document categories.

Observations:

- Enabling small-text preservation did not consistently improve actual text extraction quality.
- In certain document categories, particularly image-based pages, enabling the parameter resulted in additional incorrectly recognized words.
- Although these additional words increased the amount of extracted text, they did not represent genuine document content.
- The resulting noise negatively affected the reliability of the extracted output.

Based on these observations, enabling small-text preservation was not considered an overall accuracy improvement. Its impact needs to be considered in terms of actual text correctness rather than the quantity of extracted text.

4.4 Extraction Mode Evaluation

LiteParse provides an automatic extraction workflow that uses the existing PDF text layer during document processing along with its OCR pipeline. It does not expose a dedicated OCR-only extraction mode.

To perform an independent OCR evaluation, a custom OCR-only workflow was developed. In this approach, PDF pages were rasterized into images at 300 DPI and supplied directly to OCRia Nano, ensuring that extraction did not rely on the original PDF text layer.

The experiment was conducted using the 100-page medical record dataset.

Objective: To obtain OCR-only extraction results from OCRia Nano and enable a direct comparison with Indra OCR using the same dataset and rendering resolution.

4.5 Output Format Selection

The JSON output format was selected for the evaluation because it provides structured extraction results suitable for further processing and comparison.

Other output formats were not included in the final evaluation configuration because they were not required for the current comparison workflow. Avoiding unnecessary output processing also helps reduce additional processing overhead.

4.6 Final Parameter Selection

Based on the experiments conducted and the requirements of the comparative evaluation, the following configuration was selected for OCRia Nano.

Parameter| Selected Configuration
Extraction Workflow| Custom OCR-only
DPI| 300
Keep Furniture| True
Preserve Very Small Text| Disabled
Output Format| JSON

Configuration rationale:

- Extraction Workflow: Custom OCR-only processing was selected to ensure that extracted text comes from OCR rather than the existing PDF text layer.
- DPI: 300 DPI was selected to maintain consistency with the Indra OCR evaluation.
- Keep Furniture: Enabled to retain document headers and footers in the extracted output.
- Preserve Very Small Text: Disabled because enabling it introduced additional recognition noise in certain document categories.
- Output Format: JSON was selected to provide structured extraction results for evaluation and comparison.

This configuration will be used for subsequent OCRia Nano experiments and comparative evaluation against Indra OCR and AWS Textract.
