import numpy as np
from scipy.special import spherical_jn, spherical_yn


class RCSCalculator:
    def one_value(self, diameter, frequency):
        wavelength = 299792458 / frequency
        x = np.pi * diameter / wavelength
        count = int(x + 4 * x ** (1 / 3) + 15)
        total = 0j

        for n in range(1, count + 1):
            j = spherical_jn(n, x)
            j_prev = spherical_jn(n - 1, x)
            h = j + 1j * spherical_yn(n, x)
            h_prev = j_prev + 1j * spherical_yn(n - 1, x)
            a = j / h
            b = (x * j_prev - n * j) / (x * h_prev - n * h)
            total += (-1) ** n * (n + 0.5) * (b - a)

        return wavelength ** 2 / np.pi * abs(total) ** 2

    def calculate(self, diameter, fmin, fmax):
        frequencies = np.linspace(fmin, fmax, 201)
        rcs = np.array([self.one_value(diameter, f) for f in frequencies])
        return frequencies, rcs
