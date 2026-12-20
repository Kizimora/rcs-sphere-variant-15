from pathlib import Path

from data_reader import DataReader
from rcs_calculator import RCSCalculator
from result_plotter import ResultPlotter
from result_writer import ResultWriter


# Все файлы проекта находятся в одной папке с main.py.
FOLDER = Path(__file__).parent


def main():
    # 1. Читаем диаметр сферы и границы диапазона частот.
    reader = DataReader(FOLDER / "task_rcs_02.xml")
    diameter, f_min, f_max = reader.read()

    # 2. Рассчитываем ЭПР для 201 частоты.
    calculator = RCSCalculator()
    frequencies, rcs_values = calculator.calculate(diameter, f_min, f_max)

    # 3. Сохраняем численные результаты в JSON.
    writer = ResultWriter()
    writer.save(frequencies, rcs_values, FOLDER / "rcs_result.json")

    # 4. Строим и сохраняем график.
    plotter = ResultPlotter()
    plotter.draw(frequencies, rcs_values, FOLDER / "rcs_plot.png")

    print("Расчёт завершён. Результаты сохранены.")


if __name__ == "__main__":
    main()
