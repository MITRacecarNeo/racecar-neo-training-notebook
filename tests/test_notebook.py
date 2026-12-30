"""Checks of the training notebook that need no GPU and no training tools."""

import json
import re
import zipfile
from pathlib import Path
from types import SimpleNamespace

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "src" / "train_yolo" / "train_yolo26_edgetpu.ipynb"


@pytest.fixture(scope="module")
def notebook():
    return nbformat.read(NOTEBOOK, as_version=4)


def code_cells(notebook):
    return [c.source for c in notebook.cells if c.cell_type == "code"]


def cell_with(notebook, text):
    (found,) = [source for source in code_cells(notebook) if text in source]
    return found


def test_format_is_valid(notebook):
    nbformat.validate(notebook)


def test_no_saved_output(notebook):
    for cell in notebook.cells:
        if cell.cell_type == "code":
            assert cell.outputs == [] and cell.execution_count is None


def test_colab_opens_with_a_gpu(notebook):
    assert notebook.metadata.accelerator == "GPU"


def test_colab_links_name_this_file(notebook):
    path = NOTEBOOK.relative_to(ROOT).as_posix()
    repo = "MITRacecarNeo/racecar-neo-training-notebook"
    link = f"colab.research.google.com/github/{repo}/blob/main/{path}"
    assert link in notebook.cells[0].source
    assert link in (ROOT / "README.md").read_text()


def test_code_compiles(notebook):
    for source in code_cells(notebook):
        compile(re.sub(r"(?m)^%.*$", "", source), "cell", "exec")


def test_the_training_tools_are_pinned(notebook):
    assert re.search(r"ultralytics==\d+\.\d+\.\d+", cell_with(notebook, "%pip install"))


def test_the_results_chart_is_the_file_the_tools_write(notebook, tmp_path):
    """The pinned Ultralytics version writes results.svg, not results.png."""
    (tmp_path / "results.svg").write_text("<svg>chart</svg>")
    source = cell_with(notebook, "results.svg").split("scores =")[0].split("\n\n", 1)[1]
    shown = []
    names = {"Path": Path, "HTML": str, "display": shown.append}
    exec(source, {**names, "training": SimpleNamespace(save_dir=tmp_path)})
    assert "<svg>chart</svg>" in shown[0]


def test_model_size_and_export_match_the_car(notebook):
    assert "IMAGE_SIZE = 320" in cell_with(notebook, "EPOCHS =")
    assert 'format="edgetpu"' in cell_with(notebook, "MODEL_NAME =")


def make_dataset(path, count):
    """Write a dataset as Camera Label does; every fifth picture has no object."""
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("classes.txt", "racecar\ncone\n")
        for i in range(1, count + 1):
            z.writestr(f"images/img{i}.jpg", b"jpeg")
            z.writestr(f"labels/img{i}.txt", "" if i % 5 == 0 else f"{i % 2} 0.5 0.5 0.1 0.1\n")


def run_split(notebook, folder, count, monkeypatch):
    monkeypatch.chdir(folder)
    make_dataset(folder / "camlabel_cars.zip", count)
    exec(cell_with(notebook, "VALIDATION_PART ="), {"DATASET_ZIP": "camlabel_cars.zip"})
    return folder / "racecar_training"


def test_dataset_split(notebook, tmp_path, monkeypatch, capsys):
    work = run_split(notebook, tmp_path, 20, monkeypatch)
    names = {}
    for part, count in (("train", 16), ("val", 4)):
        images = {p.stem for p in (work / "data" / "images" / part).iterdir()}
        labels = {p.stem for p in (work / "data" / "labels" / part).iterdir()}
        assert len(images) == count and images == labels
        names[part] = images
    assert not names["train"] & names["val"]
    config = json.loads((work / "data.yaml").read_text())
    assert config["names"] == ["racecar", "cone"] and config["val"] == "images/val"
    calibration = json.loads((work / "calibration.yaml").read_text())
    assert calibration["val"] == ["images/train", "images/val"]
    assert "racecar: 8 boxes" in capsys.readouterr().out


def test_a_second_dataset_replaces_the_first(notebook, tmp_path, monkeypatch):
    run_split(notebook, tmp_path, 20, monkeypatch)
    work = run_split(notebook, tmp_path, 10, monkeypatch)
    assert len(list((work / "data" / "images").rglob("*.jpg"))) == 10
