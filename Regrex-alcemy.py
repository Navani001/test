8. SUMMARY AND CONCLUSION

OCRia Nano demonstrated good text extraction performance on commonly encountered medical record pages. It also performed slightly better than Indra OCR in some difficult categories, but it could not completely handle these challenging pages.

Although OCRia Nano showed potential for improving extraction accuracy, its higher inference time makes it less suitable as a base OCR engine for a hybrid system where processing speed is also important. Further evaluation is required to determine whether its performance can be improved and whether it is suitable for practical integration.

One promising possibility is to integrate OCRia Nano's line recognition with Indra OCR's text recognition. This approach may help reduce the recognition of non-text elements as text and improve extraction accuracy. However, this is currently a theoretical approach and requires implementation and testing before its effectiveness can be confirmed.

                                                                                                                                                                                                                              8. STRENGTHS AND SUITABLE USE CASES OF OCRIA

Similar to Indra OCR, OCRIA demonstrated good text extraction performance on commonly encountered medical record pages. It also performed slightly better than Indra OCR in some difficult categories, although it could not completely handle these challenging pages.

8.1 Potential for Hybrid OCR System

From an accuracy perspective, OCRIA has the potential to be considered as a base OCR engine in a hybrid OCR system. Its performance on common medical record pages and its slight improvement over Indra OCR in some difficult categories make it a possible option for improving overall extraction accuracy.

- Performs well on commonly encountered medical record pages.
- Performs slightly better than Indra OCR in some difficult categories.
- Has the potential to improve extraction accuracy when used as part of a hybrid OCR system.

However, its higher inference time is a major limitation. Therefore, although OCRIA shows potential from an accuracy perspective, its processing time needs to be considered before selecting it for a practical hybrid system.

8.2 Combining OCRIA Line Recognition with Indra OCR

Indra OCR sometimes recognizes non-text elements as text due to incorrect line detection and bounding boxes. OCRIA's line recognizer showed better handling of these elements.

A separate pipeline combining OCRIA's line recognition with Indra OCR's text recognition could be explored.

This approach has the potential to:

- Reduce the recognition of non-text elements as text.
- Improve text detection and extraction accuracy.
- Combine the strengths of both OCR systems.

However, the proposed pipeline is currently theoretical and requires implementation and further testing to validate its effectiveness.
