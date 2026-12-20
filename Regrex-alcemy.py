6. OCRia Nano OCR Evaluation

6.1 Document Category-wise Evaluation Comparison

The following table summarizes the observations from the evaluation of OCRia Nano, Indra OCR, and AWS Textract across different document categories.

Document category| Pages evaluated| OCRia Nano observations| Indra OCR observations| AWS Textract observations
Oriented pages| 71| Automatic rotation failed in approximately 20 pages.| Automatic rotation failed in approximately 1 page.| Rotation issue not observed.
Handwritten pages| 8| Recognized clear handwriting well but struggled with unclear and densely grouped handwriting. Performed slightly better than Indra OCR.| Limited handwriting recognition capability.| Also experienced difficulties but performed better than both OCRia Nano and Indra OCR.
Blurry pages| 64| Recognition errors increased when the text became unclear or difficult to distinguish.| Also experienced difficulties but performed slightly better than OCRia Nano.| Also experienced difficulties, but the impact was less significant.
Image pages| 13| Non-text elements in images and graphs were sometimes recognized as text. This occurred less frequently than in Indra OCR.| Non-text elements, including images and heart signals, were sometimes recognized as characters.| Similar issue was observed, but to a lesser extent.
Packed pages| 191| Font spacing caused some words to be split. Spaces between words were also sometimes missing, causing words to merge.| Courier New character spacing caused some words to be split.| Not observed.
High-difficult pages| 11| Poor extraction performance.| Poor extraction performance.| Also demonstrated poor extraction performance.

The failure analysis helped identify specific document conditions responsible for extraction errors and accuracy degradation across the evaluated OCR systems.

6.2 Oriented Page Evaluation

Oriented pages were evaluated to check OCRia Nano's ability to recognize documents with incorrect page orientations.

Observed findings:

- OCRia Nano did not consistently rotate pages into the correct orientation.
- Approximately 20 pages had rotation-related issues.
- For pages containing text in two different orientations (double orientation), OCRia Nano extracted text from only one orientation.
- Overall, OCRia Nano performed significantly worse than Indra OCR in handling page orientation.

6.3 Handwritten Page Evaluation

Handwritten pages were evaluated to examine OCRia Nano's handwriting recognition capability.

Observed findings:

- OCRia Nano recognized handwritten text well when the handwriting was clear.
- Recognition performance decreased when the handwriting was unclear or multiple handwritten texts were grouped together.
- In such cases, the extracted text contained several errors.
- OCRia Nano performed slightly better than Indra OCR on the evaluated handwritten pages.
- AWS Textract also experienced difficulties but performed better than both OCRia Nano and Indra OCR.

6.4 Blurry Page Evaluation

Blurry pages were evaluated to understand how image quality affects OCRia Nano's text extraction accuracy.

Observed findings:

- OCRia Nano performed well when the text was clear enough to recognize.
- Recognition performance decreased when the text was highly blurry.
- In some cases, OCRia Nano incorrectly recognized unclear patterns as characters.
- Manual analysis showed that Indra OCR performed slightly better than OCRia Nano on the evaluated blurry pages.
- AWS Textract also experienced difficulties, but the impact was less significant.

6.5 Image Page Evaluation

Image pages were evaluated to investigate OCRia Nano's recognition behaviour on image-based document content.

Observed findings:

- Certain non-text elements in images and graphs were sometimes recognized as text.
- This resulted in unwanted text in the extracted output.
- However, this issue occurred less frequently in OCRia Nano compared to Indra OCR.
- AWS Textract also showed similar issues, but they occurred to a lesser extent.

6.6 High-Difficult Page Evaluation

High-difficult pages consist of documents containing multiple challenging characteristics:

- Handwritten content.
- Blurry text.
- Highly compact or packed content.

These pages were grouped separately to evaluate the impact of multiple challenges on text extraction.

Observed findings:

- OCRia Nano performed poorly on the evaluated high-difficult pages.
- Indra OCR and AWS Textract also experienced difficulties extracting text from these pages.
- All three systems struggled with documents containing multiple challenging characteristics.

6.7 Packed Page Evaluation

Packed pages contain a large amount of information within a limited page area.

These pages were evaluated to investigate OCRia Nano's text extraction performance on densely populated documents.

During manual analysis, the following issues were identified.

Observed findings:

1. Font and Character Spacing Issue:

- Certain documents used fonts with very little space between characters.
- OCRia Nano sometimes separated portions of a single word into multiple words.
- This affected text extraction accuracy.

2. Missing Spacing Issue:

- In some cases, spaces between words were missing in the extracted output.
- This caused multiple words to merge into a single word.

6.8 Other Notable Cases

During manual analysis of OCRia Nano's extracted outputs, a few additional recognition issues were identified.

Observed findings:

1. Word Recognition Issue:

- OCRia Nano sometimes failed to recognize individual words correctly.
- This resulted in incorrect words in the extracted output.

2. Single-Character Recognition Issue:

- When a single character appeared independently in the document, OCRia Nano sometimes failed to recognize it.
- This resulted in missing characters in the extracted output.

3. Background Pattern Recognition Issue:

- Some documents contained dotted or grid patterns behind the text.
- OCRia Nano sometimes recognized these background patterns as text.
- This introduced unwanted text into the extracted output and sometimes affected the recognition of actual text.
