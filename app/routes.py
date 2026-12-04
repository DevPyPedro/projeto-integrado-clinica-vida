from flask import Blueprint, current_app, jsonify, render_template, request
bp = Blueprint("clinic", __name__)
@bp.get("/")
def home(): return render_template("index.html")
@bp.get("/health")
def health(): return {"status": "ok"}
@bp.get("/api/patients")
def list_patients():
    patients = current_app.extensions["patient_repository"].all(); query = request.args.get("name", "").strip().casefold()
    return jsonify([p for p in patients if not query or query in p["name"].casefold()])
@bp.post("/api/patients")
def create_patient():
    data = request.get_json(silent=True) or {}; name, phone = str(data.get("name", "")).strip(), str(data.get("phone", "")).strip()
    try: age = int(data.get("age"))
    except (TypeError, ValueError): return jsonify({"error": "A idade deve ser um número inteiro."}), 400
    if not name or not phone or not 0 < age <= 130: return jsonify({"error": "Informe nome, telefone e uma idade entre 1 e 130."}), 400
    return jsonify(current_app.extensions["patient_repository"].create(name, age, phone)), 201
@bp.get("/api/statistics")
def statistics():
    patients = current_app.extensions["patient_repository"].all()
    if not patients: return jsonify({"total": 0, "average_age": 0, "youngest": None, "oldest": None})
    return jsonify({"total": len(patients), "average_age": round(sum(p["age"] for p in patients) / len(patients), 2), "youngest": min(patients, key=lambda p: p["age"]), "oldest": max(patients, key=lambda p: p["age"])})
