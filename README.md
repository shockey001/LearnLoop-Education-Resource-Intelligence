# LearnLoop — Education Resource Intelligence

LearnLoop is a hackathon prototype exploring how education
programme teams can turn education evidence into practical
pilot plans that support learning quality, equity and SDG 12.

## Features

- Education evidence dashboard
- Country and priority selection
- Rule-based draft pilot planning
- Proposed impact measures
- Exportable pilot brief
- Human review of suggested actions

## Technology

- Python
- Flask
- Jinja2
- HTML, CSS and JavaScript

## Run locally on Windows

Create a virtual environment:

    py -m venv .venv

Install dependencies:

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Start the application:

    .\.venv\Scripts\python.exe app.py

Open http://127.0.0.1:5000 in your browser.

## Current limitations

This prototype uses rule-based planning logic. It does not
currently integrate a live AI model or persistent database.

The proposed actions and impact measures require review and
validation with educators and local programme partners.

The education figures are drawn from the Education Track
materials supplied by the hackathon management.