# Test Log

One entry per run. Record numbers, not adjectives.

---

## 1 - 2026-12-29

### Setup

Notebook code cells run in order on a Raspberry Pi 5, CPU only, with Ultralytics 8.4.265. The upload and download cells were replaced by local files, and the Edge TPU compiler ran in an x86-64 emulator. Not run in Google Colab.

### Hypothesis

Every cell runs, and the exported file loads and runs on the car's Coral.

### Parameters

| Name | Value | Unit |
| ---- | ----- | ---- |
| Pictures | 20 (16 training, 4 validation) | - |
| Boxes | 53 car, 63 person | - |
| Epochs | 2 | - |
| Image size | 320 | pixels |

### Observations

| Result | Value |
| ------ | ----- |
| mAP50 before the export | 0.25 |
| mAP50 after the export, 8-bit | 0.33 |
| File size | 3.6 MB |
| Inference time on the Coral | 11.7 ms |

Four validation pictures are too few to compare the two mAP50 values.

### Conclusion

Supported outside Colab. Next: a full run in Colab with pictures from the car.

---

## 2 - 2026-12-30

### Setup

The dataset, training and results cells run in order on a Raspberry Pi 5, CPU only, with Ultralytics 8.4.265 and a dataset from Camera Label. A first full run in Google Colab trained and exported a model that the car loads, but stopped in step 4: `results.png` was not found.

### Hypothesis

Step 4 runs when it reads `results.svg`.

### Parameters

| Name | Value | Unit |
| ---- | ----- | ---- |
| Pictures | 49 (39 training, 10 validation) | - |
| Epochs | 2 | - |
| Image size | 320 | pixels |

### Observations

| Result | Value |
| ------ | ----- |
| Cells that ran | all 4 |
| Chart file | `results.svg`, 2050 x 962 pixels |
| mAP50 | 0.71 |

### Conclusion

Supported outside Colab. Next: step 4 in Colab.
