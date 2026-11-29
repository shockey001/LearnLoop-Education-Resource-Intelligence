from __future__ import annotations

from datetime import date
from io import BytesIO
from typing import Any

from flask import Flask, render_template, request, send_file

app = Flask(__name__)

# These are the figures supplied in the team's hackathon Education Track brief.
# They are aggregate indicators, not live data or student-level records.
COUNTRIES: dict[str, dict[str, Any]] = {
    "Chad": {
        "indicator": "Out-of-school children and youth",
        "value": "2.5 million",
        "evidence": "The challenge chart reports 2.5 million children and young people out of school in Chad.",
        "default_focus": "access",
    },
    "Burkina Faso": {
        "indicator": "Out-of-school children and youth",
        "value": "2.5 million",
        "evidence": "The challenge chart reports 2.5 million children and young people out of school in Burkina Faso.",
        "default_focus": "access",
    },
    "Mali": {
        "indicator": "Adults with no formal education",
        "value": "70%",
        "evidence": "The challenge chart reports that 70% of adults in Mali had no formal education.",
        "default_focus": "access",
    },
    "Liberia": {
        "indicator": "Learning-adjusted years of schooling",
        "value": "2.2 years vs 7.4 global average",
        "evidence": "The challenge chart reports 2.2 learning-adjusted years for Liberia, compared with a global average of 7.4.",
        "default_focus": "learning",
    },
    "Afghanistan": {
        "indicator": "Male/female tertiary enrolment ratio",
        "value": "about 2.6 to 1",
        "evidence": "The challenge chart indicates male tertiary enrolment is about 2.6 times the female rate. The written outline and embedded chart differ on absolute values, so this app uses the ratio only; verify the original source before presenting.",
        "default_focus": "gender",
    },
    "Niger": {
        "indicator": "Country highlighted in education charts",
        "value": "Local baseline required",
        "evidence": "Niger appears among the countries highlighted in the challenge brief. Confirm the relevant local baseline before setting numeric targets.",
        "default_focus": "access",
    },
}

FOCUSES: dict[str, dict[str, Any]] = {
    "learning": {
        "label": "Learning quality",
        "slug": "learning-quality",
        "title": "Start with a learning-quality pilot",
        "actions": [
            "Agree on a short baseline learning check with teachers.",
            "Pilot reusable print learning materials and practical SDG 12 activities.",
            "Review results with school staff before adapting or scaling.",
        ],
        "measures": ["Learning check", "Material reuse cycles", "Cost per learner", "SDG 12 task"],
        "note": "The global average is a reference point, not a guaranteed project outcome.",
    },
    "access": {
        "label": "Access to education",
        "slug": "access-to-education",
        "title": "Start by validating access barriers",
        "actions": [
            "Work with local school and community partners to understand barriers to participation.",
            "Map available and reusable learning materials before buying more.",
            "Track participation and attendance trends using consent-aware, aggregate reporting.",
        ],
        "measures": ["Participation", "Attendance trend", "Material availability", "Cost per learner"],
        "note": "Validate local barriers with educators and communities before selecting interventions.",
    },
    "gender": {
        "label": "Girls' retention and equity",
        "slug": "girls-retention-and-equity",
        "title": "Build a girls' retention pilot with local partners",
        "actions": [
            "Ask learners, families and educators to identify locally relevant barriers.",
            "Test appropriate support such as mentoring, safe transport or scholarship referral.",
            "Review attendance and retention by gender while protecting learner privacy.",
        ],
        "measures": ["Girls' attendance", "Retention by gender", "Support uptake", "Learner feedback"],
        "note": "Choose support with local partners; do not assume the same barrier exists in every setting.",
    },
    "sdg12": {
        "label": "Practical SDG 12 learning",
        "slug": "practical-SDG-12-learning",
        "title": "Make SDG 12 practical, not just theoretical",
        "actions": [
            "Run a classroom activity on reuse, waste sorting or water saving.",
            "Use reusable learning materials and involve learners in tracking their use.",
            "Check understanding with a simple before/after task and teacher observation.",
        ],
        "measures": ["SDG 12 task score", "Reuse cycles", "Material waste audit", "Learner participation"],
        "note": "Measure what learners demonstrate; do not count a lesson as proof of changed behaviour.",
    },
    "reuse": {
        "label": "Reusable learning materials",
        "slug": "reusable-learning-materials",
        "title": "Start with a reusable-materials pilot",
        "actions": [
            "Inventory current textbooks and workbooks before procurement.",
            "Test a checkout/share system with clear ownership and maintenance rules.",
            "Count reuse cycles and compare replacement spending with the baseline.",
        ],
        "measures": ["Reuse cycles", "Replacement purchases", "Cost per learner", "Material condition"],
        "note": "Count real reuse cycles and avoided purchases; do not assume each reusable book saves a fixed number of books.",
    },
}

DURATIONS = ["6 weeks", "12 weeks", "16 weeks"]


def make_plan(form_data: Any) -> dict[str, Any]:
    """Validate form data and return a transparent, rule-based draft plan."""
    country = str(form_data.get("country", "Liberia"))
    if country not in COUNTRIES:
        country = "Liberia"

    focus_key = str(form_data.get("focus", COUNTRIES[country]["default_focus"]))
    if focus_key not in FOCUSES:
        focus_key = COUNTRIES[country]["default_focus"]

    def bounded_int(name: str, default: int, maximum: int) -> int:
        try:
            value = int(form_data.get(name, default))
        except (TypeError, ValueError):
            value = default
        return max(1, min(value, maximum))

    schools = bounded_int("schools", 5, 100)
    learners = bounded_int("learners", 500, 100_000)
    duration = str(form_data.get("duration", "12 weeks"))
    if duration not in DURATIONS:
        duration = "12 weeks"

    return {
        "country": country,
        "country_data": COUNTRIES[country],
        "focus_key": focus_key,
        "focus": FOCUSES[focus_key],
        "schools": schools,
        "learners": learners,
        "duration": duration,
    }


def brief_text(plan: dict[str, Any]) -> str:
    country_data = plan["country_data"]
    focus = plan["focus"]
    lines = [
        "LEARNLOOP — DRAFT PILOT BRIEF",
        "Generated: " + date.today().isoformat(),
        "",
        f"Country: {plan['country']}",
        f"Evidence indicator: {country_data['indicator']}",
        f"Figure in hackathon brief: {country_data['value']}",
        f"Focus: {focus['label']}",
        f"Planning scope: {plan['schools']} school(s), approximately {plan['learners']} learner(s), {plan['duration']}",
        "",
        "Challenge-provided evidence:",
        country_data["evidence"],
        "",
        "Suggested actions:",
        *[f"- {item}" for item in focus["actions"]],
        "",
        "Measures to agree with local partners:",
        *[f"- {item}" for item in focus["measures"]],
        "",
        "Important limitations:",
        "- This is a draft generated from transparent rules and aggregate challenge data; it is not live AI.",
        "- School/learner counts are planning assumptions, not achieved results.",
        "- Confirm the original source, local baseline, budget, consent/privacy requirements and targets before implementation.",
        "- Do not treat cross-country indicators as proof that one factor causes another.",
    ]
    return "\n".join(lines) + "\n"


@app.get("/")
def index():
    plan = make_plan({})
    return render_template("index.html", plan=plan, countries=COUNTRIES, focuses=FOCUSES, durations=DURATIONS)


@app.post("/")
def generate():
    plan = make_plan(request.form)
    return render_template("index.html", plan=plan, countries=COUNTRIES, focuses=FOCUSES, durations=DURATIONS)


@app.post("/export")
def export_brief():
    plan = make_plan(request.form)
    file_bytes = BytesIO(brief_text(plan).encode("utf-8"))
    filename = f"LearnLoop_{plan['country'].replace(' ', '_')}_Pilot_Brief.txt"
    return send_file(file_bytes, as_attachment=True, download_name=filename, mimetype="text/plain; charset=utf-8")


if __name__ == "__main__":
    # Local development server only. Open the address printed by Flask in your browser.
    app.run(debug=True, host="127.0.0.1", port=5000)
