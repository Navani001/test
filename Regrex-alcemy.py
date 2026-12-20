6.10 Complexity Parameter Evaluation

LiteParse uses complexity parameters to identify whether a page requires OCR or normal text extraction. These predictions can be viewed using the "include_complexity" parameter.

Observed findings:

- Approximately 67 pages in the small dataset and 767 pages in the medium dataset were identified as requiring OCR.
- This helps explain why automatic processing takes more time on the medium dataset.
- These findings also provide insights for developing a hybrid system using both OCR and normal text extraction.
