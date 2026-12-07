### Work Item 1: Inventory Creation for Indra OCR Fine-Tuning Dataset

Approach: Used Qwen to create an inventory of the available Parquet and PDF files by iterating through the S3 paths, identifying available Parquet files, and checking their corresponding PDF entries. Generated an inventory file covering approximately 15,000 entries.

### Work Item 2: Inventory Validation

Approach: Validated the generated inventory by checking the correctness and availability of PDF and Parquet S3 paths and verifying whether the page counts match between the corresponding files.
