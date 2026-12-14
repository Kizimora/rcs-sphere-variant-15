import json
from pathlib import Path


class ResultWriter:
    def save(self, frequencies, rcs, filename):
        result = {
            "freq": frequencies.tolist(),
            "lambda": (299792458 / frequencies).tolist(),
            "rcs": rcs.tolist(),
        }
        Path(filename).write_text(
            json.dumps(result, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
