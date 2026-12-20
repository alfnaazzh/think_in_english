import json
from pathlib import Path

PROGRESS_FILE = Path(__file__).resolve().parents[2] / "progress.json"


def load_progress():
    if not PROGRESS_FILE.exists():
        return {
            "progress": {
                "sessions": 0,
                "total_questions": 0,
                "correct_answers": 0,
                "incorrect_answers": 0
            },
            "all_mistakes": {}
        }

    with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_progress(data):
    temp_file = PROGRESS_FILE.with_suffix(".json.tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    temp_file.replace(PROGRESS_FILE)
    