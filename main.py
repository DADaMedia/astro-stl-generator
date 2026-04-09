"""
FastAPI Backend für den Sonnensystem-STL-Generator.
"""

import asyncio
import uuid
from datetime import datetime
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import planets as planet_module
import stl_generator

EXPORTS_DIR = Path("/var/www/sites/astro.kims.world/exports")
EXPORTS_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Sonnensystem STL Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Job-Status-Speicher (in-memory, reicht für Einzelnutzer)
jobs: dict[str, dict] = {}


class GenerateRequest(BaseModel):
    firstname: str
    birthdate: str      # Format: YYYY-MM-DD
    birthtime: str      # Format: HH:MM
    quality: Literal["preview", "quality"]
    size: int = 80      # Glaskugel-Durchmesser in mm: 80, 100, 120
    moon_offset_deg:   float = 0.0
    saturn_offset_deg: float = 0.0
    text_above: bool = True
    show_time: bool = True


def _run_generation(job_id: str, req: GenerateRequest):
    """Läuft im Hintergrund-Thread."""
    try:
        jobs[job_id]["status"] = "running"

        dt = datetime.strptime(f"{req.birthdate} {req.birthtime}", "%Y-%m-%d %H:%M")

        # Planetenpositionen berechnen
        jobs[job_id]["message"] = "Berechne Planetenpositionen..."
        data = planet_module.get_positions(dt)

        # STL generieren
        jobs[job_id]["message"] = "Generiere 3D-Modell..."
        filename = stl_generator.generate_stl(
            dt=dt,
            planet_data=data,
            firstname=req.firstname,
            quality=req.quality,
            size_mm=req.size,
            output_dir=str(EXPORTS_DIR),
            moon_offset_deg=req.moon_offset_deg,
            saturn_offset_deg=req.saturn_offset_deg,
            text_above=req.text_above,
            show_time=req.show_time,
        )

        jobs[job_id]["status"] = "done"
        jobs[job_id]["filename"] = filename
        jobs[job_id]["message"] = "Fertig!"

    except Exception as e:
        jobs[job_id]["status"] = "error"
        jobs[job_id]["message"] = str(e)


@app.post("/api/generate")
async def generate(req: GenerateRequest, background_tasks: BackgroundTasks):
    """Startet die STL-Generierung als Hintergrundjob."""
    job_id = str(uuid.uuid4())
    jobs[job_id] = {"status": "queued", "message": "Gestartet...", "filename": None}

    loop = asyncio.get_event_loop()
    loop.run_in_executor(None, _run_generation, job_id, req)

    return {"job_id": job_id}


@app.get("/api/status/{job_id}")
async def status(job_id: str):
    """Gibt den aktuellen Status eines Jobs zurück."""
    if job_id not in jobs:
        return JSONResponse({"error": "Job nicht gefunden"}, status_code=404)
    return jobs[job_id]


@app.get("/api/list")
async def list_files():
    """Listet alle STL-Dateien im exports-Verzeichnis."""
    try:
        files = sorted([f.name for f in EXPORTS_DIR.glob("*.stl")])
        return {"files": files}
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/api/download/{filename}")
async def download(filename: str):
    """Gibt die fertige STL-Datei zurück."""
    # Sicherheitscheck: nur einfache Dateinamen erlaubt
    if "/" in filename or "\\" in filename or ".." in filename:
        return JSONResponse({"error": "Ungültiger Dateiname"}, status_code=400)
    filepath = EXPORTS_DIR / filename
    if not filepath.exists():
        return JSONResponse({"error": "Datei nicht gefunden"}, status_code=404)
    return FileResponse(
        path=filepath,
        media_type="application/octet-stream",
        filename=filename,
    )


@app.delete("/api/delete/{filename}")
async def delete_file(filename: str):
    """Löscht eine STL-Datei."""
    # Sicherheitscheck: nur einfache Dateinamen erlaubt
    if "/" in filename or "\\" in filename or ".." in filename:
        return JSONResponse({"error": "Ungültiger Dateiname"}, status_code=400)
    filepath = EXPORTS_DIR / filename
    if not filepath.exists():
        return JSONResponse({"error": "Datei nicht gefunden"}, status_code=404)
    try:
        filepath.unlink()
        return {"status": "deleted", "filename": filename}
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


# Frontend-Dateien aus dem Web-Root ausliefern
webroot = Path("/var/www/sites/astro.kims.world")
if webroot.exists():
    app.mount("/exports", StaticFiles(directory=str(EXPORTS_DIR)), name="exports")
    app.mount("/", StaticFiles(directory=str(webroot), html=True), name="static")
