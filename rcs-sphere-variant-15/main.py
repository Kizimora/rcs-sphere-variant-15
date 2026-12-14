from pathlib import Path
from data_reader import DataReader
from rcs_calculator import RCSCalculator
from result_plotter import ResultPlotter
from result_writer import ResultWriter


VARIANT = 15
FOLDER = Path(__file__).parent


def main():
    diameter, fmin, fmax = DataReader(FOLDER / "task_rcs_02.xml").read()
    frequencies, rcs = RCSCalculator().calculate(diameter, fmin, fmax)
    ResultWriter().save(frequencies, rcs, FOLDER / "rcs_result.json")
    ResultPlotter().draw(frequencies, rcs, FOLDER / "rcs_plot.png")
    print(f"Вариант {VARIANT}: расчёт завершён.")


if __name__ == "__main__":
    main()
