1. RESEARCH OBJECTIVE

The primary objective of this research is to evaluate OCRia Nano as a potential alternative to AWS Textract by assessing its text extraction accuracy, numerical recognition, layout preservation, reliability, and inference performance across diverse document datasets.

Since Indra OCR has already been selected as the base model for the upcoming hybrid OCR architecture, this research also investigates OCRia Nano's capabilities in comparison with existing OCR solutions and its potential suitability for different document processing scenarios.

1.1 HIGH-LEVEL OVERVIEW OF MODEL:

One line: OCRia Nano is a 32-million-parameter, CPU-oriented document processing pipeline integrated with LiteParse, combining an OCR detection and recognition stack with LayoutNet for text extraction and document layout analysis.

Detailed description: OCRia Nano operates within the LiteParse framework and uses a combination of specialized ONNX models for document processing. Its OCR pipeline consists of a text-line detector, script router, and multiple text recognizers to detect and recognize text across different writing systems. It is paired with LayoutNet to identify document elements, understand layout structure, and process tables. The pipeline is designed for CPU-based inference and combines text recognition with document layout analysis to generate structured document outputs.
