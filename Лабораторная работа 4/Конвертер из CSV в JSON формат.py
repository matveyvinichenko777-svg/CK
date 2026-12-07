import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task(delimiter: str = ",", new_line: str = "\n") -> None:
    """Конвертирует CSV-файл в JSON: каждая строка становится словарём {название столбца: значение}.

    delimiter — разделитель между значениями, по умолчанию ","
    new_line — разделитель строк, по умолчанию "\\n"
    """
    with open(INPUT_FILENAME, encoding="utf-8") as csv_file:
        lines = csv_file.read().split(new_line)

    # DictReader берёт названия столбцов из первой строки и пропускает пустые строки
    reader = csv.DictReader(lines, delimiter=delimiter)
    data = [row for row in reader]

    with open(OUTPUT_FILENAME, "w", encoding="utf-8") as json_file:
        json.dump(data, json_file, indent=4)


if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME, encoding="utf-8") as output_f:
        for line in output_f:
            print(line, end="")
