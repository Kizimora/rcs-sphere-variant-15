import xml.etree.ElementTree as ET


class DataReader:
    """Читает исходные параметры из XML-файла."""

    def __init__(self, filename):
        self.filename = filename

    def read(self):
        root = ET.parse(self.filename).getroot()
        variant = root.find("variant")

        diameter = float(variant.findtext("D"))
        f_min = float(variant.findtext("fmin"))
        f_max = float(variant.findtext("fmax"))

        return diameter, f_min, f_max
