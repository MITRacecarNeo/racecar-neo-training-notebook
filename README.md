# racecar-neo-training-notebook

Training notebook for object detection models that run on the RACECAR Neo's Coral Edge TPU.

[Open the notebook in Google Colab](https://colab.research.google.com/github/MITRacecarNeo/racecar-neo-training-notebook/blob/main/src/train_yolo/train_yolo26_edgetpu.ipynb)

![Nine steps in three stages: label pictures on the car, train the model in Google Colab, then follow with it on the car](docs/img/overview.svg)

## Table of Contents

- [Overview](#overview)
- [Requirements](#requirements)
- [Usage](#usage)
- [Dataset Guidelines](#dataset-guidelines)
- [Development](#development)
- [Architecture](#architecture)
- [Changelog](#changelog)
- [Credits and Licenses](#credits-and-licenses)

## Overview

The notebook trains a YOLO26n model on pictures labeled with the car's Camera Label app. It then compiles the model for the Coral Edge TPU. The result is one `.tflite` file for the car's Car Follow app.

Input pictures are 320 x 320 pixels. The Coral takes 12 to 13 ms per picture, which allows 30 detections per second.

## Requirements

- A RACECAR Neo with driver version 0.9.4 or later and a Coral Edge TPU
- A computer that can join the car's WiFi and an internet connection
- A Google account, for Google Colab

## Usage

**On the car's WiFi: Camera Label**

1. **Capture.** Open Camera Label from the car's home page. Click **New dataset**. Type a name. Click **Create**. Point the camera at the object. Click **Capture**.
2. **Label.** Click a picture. Type the class name. Draw a box around every object in the picture. Click **Save labels**.
3. **Download.** Click **Download dataset**. The browser saves a ZIP file named after the dataset, such as `camlabel_cars.zip`.

**On the internet: the notebook in Google Colab**

4. **Upload Pictures.** Click **Training notebook** in Camera Label, or the link at the top of this page. Open the **Runtime** menu. Click **Change runtime type**. Select **T4 GPU**. Click **Save**. Run the cells in order. Choose the ZIP file when the notebook asks for a file.
5. **Train.** Run the training cell. Read mAP50 in the results.
6. **Export.** Run the export cells. Compare mAP50 with step 5. The last cell downloads `my_model_edgetpu.tflite`.

**On the car's WiFi: Car Follow**

7. **Upload Model.** Open Car Follow from the home page. Click **Upload** in the Model section. Choose the file.
8. **Select.** Click **Use** in the model's row. Choose the target class in Settings.
9. **Follow.** Place the object where the car should stop. Click **Use current size**. Hold RB on the controller. Raise **Speed** slowly.

## Dataset Guidelines

- Start with 150 to 200 pictures. Add more where the model misses the object.
- Capture with the car's own camera, at the height and in the room where the car drives.
- Vary the distance, the angle and the light. Include pictures with the object partly out of view.
- Save about one picture in ten with no object and no box.
- Use one spelling per class name. `racecar` and `Racecar` are two classes.

## Development

```
.github/workflows/  CI
docs/               architecture, changelog, test log, overview graphic (edit overview_source.svg,
                    then convert its text to outlines as overview.svg)
scripts/check.sh    lint, format check and tests
src/train_yolo/     the training notebook
tests/              notebook checks that need no GPU
```

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
scripts/check.sh
```

CI runs the same script. Clear all outputs before a commit; a test checks it. Datasets and trained models stay out of the repository.

## Architecture

See [docs/architecture.md](docs/architecture.md).

## Changelog

Full history: [docs/changelog.md](docs/changelog.md).

### Unreleased

- Added: YOLO26n training notebook with Edge TPU export, overview graphic, tests and CI

## Credits and Licenses

This repository is under the GNU Affero General Public License v3.0 (see [LICENSE](LICENSE)), the license of the [Ultralytics](https://docs.ultralytics.com/) training tools and the YOLO26n starting model. Ultralytics applies the same license to every model trained with them, so share a trained model under AGPL-3.0 with its training pictures and settings.

The notebook's workflow follows the [Neobotics Foundation training notebook](https://github.com/Neobotics-Foundation-Inc/training-object-detection-colab), based on [Train and Deploy YOLO Models](https://github.com/EdjeElectronics/Train-and-Deploy-YOLO-Models) by Evan Juras. Both are under the Apache License 2.0.
