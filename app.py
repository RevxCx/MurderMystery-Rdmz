from flask import Flask, render_template, request, redirect, session, jsonify
from datetime import datetime, timezone
import uuid

from game_data import TASKS, TASK_ORDER, EVIDENCE_REGISTRY

app = Flask(__name__)
app.secret_key = "influence_layer_secret"

# ----------------------------------------
# IN-MEMORY STORE (PROTOTYPE ONLY)
# ----------------------------------------

TEAMS = {}

# ----------------------------------------
# HELPERS
# ----------------------------------------

def current_time():
    return datetime.now(timezone.utc)

def init_team(team_name):
    team_id = str(uuid.uuid4())
    TEAMS[team_id] = {
        "team_name": team_name,
        "current_task": "R1_T1",
        "task_start": current_time(),
        "completed": [],
        "evidence": set()
    }
    return team_id

def get_time_left(team):
    task_id = team["current_task"]
    duration = TASKS[task_id]["time"]
    elapsed = (current_time() - team["task_start"]).total_seconds()
    return max(0, int(duration * 60 - elapsed))

def get_current_team():
    return TEAMS.get(session.get("team_id"))

# ----------------------------------------
# ROUTES
# ----------------------------------------

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        team_name = request.form.get("team_name")
        team_id = init_team(team_name)
        session["team_id"] = team_id
        return redirect("/rounds")
    return render_template("login.html")


@app.route("/rounds")
def rounds():
    team = get_current_team()
    if not team:
        return redirect("/")
    return render_template("rounds.html")


@app.route("/hub")
def hub():
    team = get_current_team()
    if not team:
        return redirect("/")

    current_task_id = team["current_task"]
    current_task = TASKS[current_task_id]

    return render_template(
        "hub.html",
        team=team,
        current_task=current_task,
        task_order=TASK_ORDER,
        tasks=TASKS
    )


@app.route("/task")
def task_page():
    team = TEAMS.get(session.get("team_id"))
    if not team:
        return redirect("/")

    task_id = team["current_task"]
    task = TASKS[task_id]

    # 🔑 THIS IS THE FIX
    unlocked_for_display = set(team.get("evidence", [])) | set(task.get("pre_unlocked_evidence", []))

    return render_template(
        "task.html",
        task=task,
        unlocked_evidence=unlocked_for_display,
        evidence_registry=EVIDENCE_REGISTRY,
        time_left=get_time_left(team)
    )


@app.route("/submit_task", methods=["POST"])
def submit_task():
    team = TEAMS.get(session.get("team_id"))
    if not team:
        return jsonify({"error": "unauthorized"}), 403

    current = team["current_task"]
    task = TASKS[current]

    # ✅ PROMOTE observational evidence to collected evidence
    for ev in task.get("pre_unlocked_evidence", []):
        team["evidence"].add(ev)

    team["completed"].append(current)

    idx = TASK_ORDER.index(current)
    if idx + 1 < len(TASK_ORDER):
        team["current_task"] = TASK_ORDER[idx + 1]
        team["task_start"] = current_time()

    return jsonify({"success": True})

@app.route("/timer")
def timer():
    team = get_current_team()
    if not team:
        return jsonify({"error": "unauthorized"}), 403
    return jsonify({"time_left": get_time_left(team)})

@app.route("/ghostid", methods=["POST"])
def ghostid():
    team = TEAMS.get(session.get("team_id"))
    if not team:
        return jsonify({"response": "Session invalid."})

    task_id = team["current_task"]
    task = TASKS[task_id]

    query = request.json.get("message", "").lower().strip()

    # IMPORTANT: recompute every time
    accessible_evidence = set(task.get("pre_unlocked_evidence", [])) | set(team.get("evidence", []))

    # -------------------------------
    # TASK-SCOPED RESPONSES (PDF)
    # -------------------------------

    # ---- R1_T1: Data Theft Logs ----
    if task_id == "R1_T1":

        if "endpoint" in query or "safeguard" in query:
            if "ENDPOINT_OVERRIDE" in accessible_evidence:
                return jsonify({
                    "response": "Endpoint safeguards were manually overridden prior to the data export."
                })

        if "vpn" in query or "exfiltration" in query:
            if "VPN_EXFIL_LOG" in accessible_evidence:
                return jsonify({
                    "response": "VPN activity indicates sustained outbound transfer consistent with data exfiltration."
                })

        if "who" in query or "actor" in query:
            return jsonify({
                "response": "Access logs implicate an authorized internal user rather than an external intrusion."
            })

        if "intentional" in query or "automated" in query:
            return jsonify({
                "response": "The sequence of actions suggests deliberate human involvement."
            })

    # ---- R1_T2: CCTV Reconstruction ----
    if task_id == "R1_T2":

        if "cctv" in query or "footage" in query:
            if "CCTV_EDIT_LOG" in accessible_evidence:
                return jsonify({
                    "response": "CCTV metadata indicates post-recording modification and missing footage."
                })

        if "time" in query or "window" in query:
            return jsonify({
                "response": "The inconsistency occurs shortly before the reported incident window."
            })

    # ---- DEFAULT SAFE RESPONSE ----
    return jsonify({
        "response": "Query acknowledged. No additional verified inference is available within the current task scope."
    })

# ----------------------------------------
# RUN
# ----------------------------------------

if __name__ == "__main__":
    app.run(debug=True)
