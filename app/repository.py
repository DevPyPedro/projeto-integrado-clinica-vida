import json
import os
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

def _now():
    return datetime.now(timezone.utc).isoformat()

class PatientRepository:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists(): self._write({"patients": []})
    def _read(self):
        try:
            with self.path.open(encoding="utf-8") as file: data = json.load(file)
        except (json.JSONDecodeError, OSError): data = {"patients": []}
        return data if isinstance(data.get("patients"), list) else {"patients": []}
    def _write(self, data):
        temporary = self.path.with_suffix(".tmp")
        with temporary.open("w", encoding="utf-8") as file: json.dump(data, file, ensure_ascii=False, indent=2)
        os.replace(temporary, self.path)
    def all(self): return self._read()["patients"]
    def create(self, name, age, phone):
        patients = self.all(); timestamp = _now()
        patient = {"id": str(uuid4()), "name": name, "age": age, "phone": phone, "created_at": timestamp, "updated_at": timestamp}
        patients.append(patient); self._write({"patients": patients}); return patient
