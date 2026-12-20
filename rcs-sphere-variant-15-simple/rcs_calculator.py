import numpy as np
from scipy.special import spherical_jn, spherical_yn


class RCSCalculator:
    """Рассчитывает ЭПР идеально проводящей сферы."""

    def calculate_one_frequency(self, diameter, frequency):
        # Длина волны и безразмерный параметр x.
        wavelength = 299792458 / frequency
        x = np.pi * diameter / wavelength

        # Число членов суммы, достаточное для расчёта.
        n_max = int(x + 4 * x ** (1 / 3) + 15)
        total = 0j

        # Суммируем вклады для разных значений n.
        for n in range(1, n_max + 1):
            j_n = spherical_jn(n, x)
            j_previous = spherical_jn(n - 1, x)

            y_n = spherical_yn(n, x)
            y_previous = spherical_yn(n - 1, x)

            h_n = j_n + 1j * y_n
            h_previous = j_previous + 1j * y_previous

            a_n = j_n / h_n
            b_n = (x * j_previous - n * j_n) / (x * h_previous - n * h_n)

            total += (-1) ** n * (n + 0.5) * (b_n - a_n)

        # Возвращаем ЭПР для одной частоты.
        return wavelength ** 2 / np.pi * abs(total) ** 2

    def calculate(self, diameter, f_min, f_max):
        # Создаём 201 равномерно распределённую частоту.
        frequencies = np.linspace(f_min, f_max, 201)

        # Считаем ЭПР отдельно для каждой частоты.
        rcs_values = []
        for frequency in frequencies:
            value = self.calculate_one_frequency(diameter, frequency)
            rcs_values.append(value)

        return frequencies, np.array(rcs_values)
