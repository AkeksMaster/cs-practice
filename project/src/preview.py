import json
from load_data import ROOT, load_data


def build_preview():
    folder = ROOT / "dashboard"
    template = (folder / "template.html").read_text(encoding="utf-8")
    data = json.dumps(load_data(), ensure_ascii=False)
    page = template.replace("DATA_HERE", data)
    (folder / "coffee.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build_preview()
