6.9 Batch Size Evaluation

OCRia Nano uses a pipeline-based approach, where the PDF is processed one stage at a time. Processing large PDFs can increase memory usage.

Different batch sizes were evaluated to find a good balance between memory usage and inference time.

Evaluation Setup:

- DPI: 300
- Dataset: Medium dataset
- Parallel Workers: 8
- Batch Sizes: 5, 10, 25, 50, 100, 250, 500 and 1000.

Observed findings:

- Smaller batch sizes increased inference time due to repeated model loading.
- Increasing the batch size reduced model loading overhead.
- Batch size 250 provided good inference performance.
- The inference time difference between batch sizes 250 and 500 was not significant.

Batch Size vs Inference Time:

Batch size| Inference time
5| —
10| —
25| —
50| —
100| —
250| —
500| —
1000| —

Overall, batch size 250 provided good inference performance without a significant difference compared to batch size 500.
