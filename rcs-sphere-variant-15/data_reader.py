from xml.etree import ElementTree as ET


class DataReader:
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        data = ET.parse(self.filename).getroot().find("variant")
        if data is None:
            raise ValueError("В XML-файле не найден элемент <variant>.")

        diameter = float(data.findtext("D"))
        fmin = float(data.findtext("fmin"))
        fmax = float(data.findtext("fmax"))
        return diameter, fmin, fmax
