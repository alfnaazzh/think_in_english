from threading import Lock
from app.utils.storage import load_progress, save_progress

progress_lock = Lock()


def record_answer(word, meaning, correct, new_session=False):
    with progress_lock:
        data = load_progress()

        progress = data["progress"]
        mistakes = data["all_mistakes"]

        if new_session:
            progress["sessions"] += 1

        progress["total_questions"] += 1

        if correct:
            progress["correct_answers"] += 1
            mistakes.pop(word, None)
        else:
            progress["incorrect_answers"] += 1
            mistakes[word] = meaning

        save_progress(data)


def get_progress():
    with progress_lock:
        data = load_progress()

    progress = data["progress"]

    total = progress["total_questions"]
    correct = progress["correct_answers"]

    accuracy = (correct / total) * 100 if total else 0

    return {
        **progress,
        "accuracy": round(accuracy, 2),
        "mistakes_remaining": len(data["all_mistakes"])
    }


def get_mistakes():
    with progress_lock:
        return load_progress()["all_mistakes"]
    