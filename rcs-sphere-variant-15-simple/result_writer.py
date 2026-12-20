import json


class ResultWriter:
    """Сохраняет результаты расчёта в JSON-файл."""

    def save(self, frequencies, rcs_values, filename):
        # Формируем три массива: частота, длина волны и ЭПР.
        result = {
            "freq": frequencies.tolist(),
            "lambda": (299792458 / frequencies).tolist(),
            "rcs": rcs_values.tolist()
        }

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=2, ensure_ascii=False)
