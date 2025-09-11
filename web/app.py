from __future__ import annotations

import os
import re
import sys
import subprocess
from pathlib import Path

from flask import Flask, jsonify, render_template, request


app = Flask(__name__, template_folder="templates", static_folder="static")


# Carpeta donde pondrás tus scripts .py
SCRIPTS_DIR = (Path(__file__).resolve().parents[1] / "Python").resolve()

_ALLOWED_FILE = re.compile(r"^[A-Za-z0-9_\-]+\.py$")


def _is_allowed(filename: str) -> bool:
    return bool(_ALLOWED_FILE.match(filename))


def _list_scripts() -> list[str]:
    if not SCRIPTS_DIR.exists():
        return []
    return sorted(
        [
            p.name
            for p in SCRIPTS_DIR.glob("*.py")
            if p.is_file() and not p.name.startswith("_")
        ]
    )


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/files")
def api_files():
    return jsonify(files=_list_scripts())


@app.post("/api/run")
def api_run():
    data = request.get_json(silent=True) or {}
    filename = (data.get("file") or "").strip()

    if not _is_allowed(filename):
        return jsonify(error="Nombre de archivo no permitido."), 400

    file_path = (SCRIPTS_DIR / filename).resolve()

    # Evita path traversal: el archivo debe estar dentro de SCRIPTS_DIR
    try:
        file_path.relative_to(SCRIPTS_DIR)
    except Exception:
        return jsonify(error="Ruta fuera del directorio permitido."), 400

    if not file_path.exists():
        return jsonify(error="Archivo no encontrado."), 404

    try:
        proc = subprocess.run(
            [sys.executable, str(file_path)],
            capture_output=True,
            text=True,
            cwd=str(SCRIPTS_DIR),
            timeout=8,
        )
        return jsonify(
            stdout=proc.stdout,
            stderr=proc.stderr,
            returncode=proc.returncode,
            timeout=False,
        )
    except subprocess.TimeoutExpired as e:
        return jsonify(
            stdout=e.stdout or "",
            stderr=e.stderr or "Tiempo de ejecución excedido.",
            returncode=None,
            timeout=True,
        )
    except Exception as e:
        return jsonify(error=str(e)), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="127.0.0.1", port=port, debug=True)

