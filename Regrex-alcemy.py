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
