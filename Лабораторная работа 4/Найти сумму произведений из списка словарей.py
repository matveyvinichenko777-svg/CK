import json

INPUT_FILENAME = "input.json"


def task() -> float:
    """Читает JSON-файл и возвращает сумму произведений score * weight, округлённую до 3 знаков."""
    with open(INPUT_FILENAME, encoding="utf-8") as json_file:
        data = json.load(json_file)

    total = sum(item["score"] * item["weight"] for item in data)
    return round(total, 3)


print(task())
