import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


class ResultPlotter:
    """Строит график зависимости ЭПР от частоты."""

    def draw(self, frequencies, rcs_values, filename):
        # Переводим частоту из Гц в ГГц для удобства отображения.
        frequencies_ghz = frequencies / 1e9

        plt.figure(figsize=(9, 5))
        plt.plot(frequencies_ghz, rcs_values)

        plt.xlabel("Частота, ГГц")
        plt.ylabel("ЭПР, м²")
        plt.title("Зависимость ЭПР сферы от частоты")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(filename, dpi=180)
        plt.close()
