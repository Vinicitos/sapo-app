import json
from importlib.resources import files


def content_root():
    return files("app.modules.framework_library").joinpath("content")


def manifest():
    return json.loads(content_root().joinpath("manifest.json").read_text(encoding="utf-8"))
