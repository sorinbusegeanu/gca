from pathlib import Path
import tomllib


ROOT = Path(__file__).resolve().parents[1]


def test_locked_project_install_includes_kaggle_specialist_runtime_dependencies():
    lock = (ROOT / "requirements-windows-py315.lock.txt").read_text()
    assert "-e .[test]" in lock
    assert "scipy==1.18.1" in lock


def test_all_project_extras_are_represented_in_pyproject():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    extras = project["optional-dependencies"]
    assert "scipy==1.18.1" in project["dependencies"]
    assert "kaggle" in extras  # retain the historical install extra
    assert "UnityPy==1.25.4" in extras["unity-assets"]
