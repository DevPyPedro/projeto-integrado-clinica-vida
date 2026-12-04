from flask import Flask, render_template


def create_app():
    from pathlib import Path
    from .repository import PatientRepository
    from .routes import bp
    app = Flask(__name__)

    app.extensions["patient_repository"] = PatientRepository(Path(app.instance_path) / "patients.json")
    app.register_blueprint(bp)
    return app
