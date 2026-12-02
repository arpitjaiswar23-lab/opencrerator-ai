from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from pathlib import Path
from datetime import datetime
import json
import io
import re

app = Flask(__name__)
app.secret_key = "change-this-local-development-secret"
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "projects.json"
DATA_DIR.mkdir(exist_ok=True)

def load_projects():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

def save_projects(projects):
    DATA_FILE.write_text(json.dumps(projects, indent=2, ensure_ascii=False), encoding="utf-8")

def make_id():
    return datetime.now().strftime("%Y%m%d%H%M%S%f")

@app.get("/")
def index():
    projects = sorted(load_projects(), key=lambda p: p.get("updated_at", ""), reverse=True)
    return render_template("index.html", projects=projects)

@app.post("/projects")
def create_project():
    title = request.form.get("title", "").strip()
    if not title:
        flash("Please enter a project title.", "error")
        return redirect(url_for("index"))
    projects = load_projects()
    project = {
        "id": make_id(),
        "title": title[:100],
        "description": request.form.get("description", "").strip()[:500],
        "script": "",
        "subtitles": "",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "updated_at": datetime.now().isoformat(timespec="seconds"),
    }
    projects.append(project)
    save_projects(projects)
    return redirect(url_for("edit_project", project_id=project["id"]))

@app.get("/projects/<project_id>")
def edit_project(project_id):
    project = next((p for p in load_projects() if p["id"] == project_id), None)
    if not project:
        flash("Project not found.", "error")
        return redirect(url_for("index"))
    return render_template("edit.html", project=project)

@app.post("/projects/<project_id>/save")
def save_project(project_id):
    projects = load_projects()
    project = next((p for p in projects if p["id"] == project_id), None)
    if not project:
        flash("Project not found.", "error")
        return redirect(url_for("index"))
    project["title"] = request.form.get("title", project["title"]).strip()[:100] or project["title"]
    project["description"] = request.form.get("description", "").strip()[:500]
    project["script"] = request.form.get("script", "")
    project["subtitles"] = request.form.get("subtitles", "")
    project["updated_at"] = datetime.now().isoformat(timespec="seconds")
    save_projects(projects)
    flash("Project saved.", "success")
    return redirect(url_for("edit_project", project_id=project_id))

@app.get("/projects/<project_id>/export/<kind>")
def export_project(project_id, kind):
    project = next((p for p in load_projects() if p["id"] == project_id), None)
    if not project or kind not in ("script", "subtitles"):
        flash("Requested export is unavailable.", "error")
        return redirect(url_for("index"))
    content = project.get(kind, "")
    suffix = "txt" if kind == "script" else "srt"
    filename = re.sub(r"[^A-Za-z0-9_-]+", "-", project["title"]).strip("-") or "project"
    return send_file(
        io.BytesIO(content.encode("utf-8")),
        mimetype="text/plain; charset=utf-8",
        as_attachment=True,
        download_name=f"{filename}-{kind}.{suffix}",
    )

@app.post("/projects/<project_id>/delete")
def delete_project(project_id):
    projects = [p for p in load_projects() if p["id"] != project_id]
    save_projects(projects)
    flash("Project deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
