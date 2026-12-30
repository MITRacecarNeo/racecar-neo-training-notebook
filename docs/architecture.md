# Architecture

## Overview

One notebook, run in Google Colab, turns a labeled dataset from the car into a model file for the car's Coral Edge TPU.

## Components

| Path | Responsibility | Depends on |
| ---- | -------------- | ---------- |
| `src/train_yolo/train_yolo26_edgetpu.ipynb` | Split, train, measure, export | Google Colab, Ultralytics |
| `tests/test_notebook.py` | Format, links, settings, dataset split | nbformat, pytest |
| `scripts/check.sh` | Lint, format check and tests, locally and in CI | ruff, pytest |

## Data Pipeline

```
Camera Label (car)
  camlabel_<dataset>.zip: images/, labels/, classes.txt
        |
        v
split 80 / 20 --> data.yaml --------> YOLO26n training, 320 px --> best.pt
        |                                                            |
        +--> calibration.yaml (all pictures) --> 8-bit export <------+
                                                      |
                                            Edge TPU compiler
                                                      |
                                                      v
                                     my_model_edgetpu.tflite
                                                      |
                                                      v
                                         Car Follow (car)
```

## Interfaces

- Input: YOLO labels, one line per box, `class_id cx cy w h`, each from 0 to 1. An empty label file is a picture without objects.
- Output: one 8-bit `.tflite` file compiled for the Edge TPU, with one output tensor of boxes and class scores. Ultralytics stores the class names in the file, and the car reads them from there.
- The car links to the notebook by its path on `main` (`camlabel.yaml` in the driver). Moving the file breaks the link on every car.

## Constraints

- The Edge TPU compiler runs on x86-64 Linux only, so the export does not run on the car.
- The Ultralytics version is pinned: another version can change the output the car decodes.
- Colab updates its own packages. Run the notebook once in Colab before a release.
