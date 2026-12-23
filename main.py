import json
import sys
import webbrowser
from pathlib import Path

from questions import QUESTIONS

ROOT = Path(__file__).resolve().parent
SIZE = 50


def build():
    rows = []
    for item in QUESTIONS:
        options = item["options"]
        if len(options) != 5 or not all(options):
            raise ValueError(f"Проверьте вопрос {item['number']}")
        # Вариант А из документа имеет индекс 0 до перемешивания.
        rows.append([item["question"], options, 0, item["number"]])
    sections = [rows[i:i + SIZE] for i in range(0, len(rows), SIZE)]
    data = json.dumps(sections, ensure_ascii=False).replace("<", r"\u003c")
    template = (ROOT / "template.html").read_text(encoding="utf8")
    css = (ROOT / "style.css").read_text(encoding="utf8")
    page = ROOT / "dist" / "index.html"
    page.parent.mkdir(exist_ok=True)
    page.write_text(template.replace("__CSS__", css).replace("__DATA__", data), encoding="utf8")
    print(f"Создан dist/index.html. Вопросов — {len(rows)}")
    return page


if __name__ == "__main__":
    page = build()
    if "--build" not in sys.argv:
        webbrowser.open(page.as_uri())
