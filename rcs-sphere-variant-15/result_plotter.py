import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


class ResultPlotter:
    def draw(self, frequencies, rcs, filename):
        plt.figure(figsize=(9, 5))
        plt.plot(frequencies / 1e9, rcs)
        plt.xlabel("Частота, ГГц")
        plt.ylabel("ЭПР, м²")
        plt.title("Зависимость ЭПР сферы от частоты")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(filename, dpi=180)
        plt.close()
