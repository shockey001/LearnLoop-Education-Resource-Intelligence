LEARNLOOP — PYCHARM VERSION
===========================

WHAT THIS PROJECT DOES
- Runs LearnLoop as a local Flask web app on your computer.
- Displays the education figures from your hackathon-provided Track 3 brief.
- Lets you choose a focus country, priority, planning school/learner counts and duration.
- Generates a transparent rule-based draft pilot plan.
- Downloads the plan as a .txt file.
- Sidebar links scroll to real sections on the page.

IMPORTANT
This is a rule-based MVP, not a live AI model. It does not connect to online datasets or store student-level data. Counts are editable planning assumptions, not actual impact figures.

RUN IT IN PYCHARM (WINDOWS)
1. Download and extract LearnLoop_PyCharm_App.zip.
2. Open PyCharm.
3. Choose File > Open and select the extracted LearnLoop_PyCharm_App folder.
4. Open Terminal in PyCharm (bottom panel).
5. Create a virtual environment:
      py -m venv .venv
6. Activate it in PowerShell:
      .\.venv\Scripts\Activate.ps1
   If PowerShell blocks activation, use this terminal command instead:
      .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   Then run with:
      .\.venv\Scripts\python.exe app.py
7. If activation worked, install dependencies and run:
      python -m pip install -r requirements.txt
      python app.py
8. In the PyCharm Run output, open:
      http://127.0.0.1:5000
   Keep the terminal/run process running while using the app. Press Ctrl+C to stop it.

IF `py` DOES NOT WORK
Try:
      python -m venv .venv
Then follow the same steps.

FILES
- app.py: Flask routes, validation, decision rules and export endpoint.
- templates/index.html: page layout, styling and functional navigation/form.
- requirements.txt: Flask dependency.

WHY LINKS WERE NOT WORKING IN THE FIRST HTML
- The sidebar labels were only styled <div> elements, not real links or buttons.
- The original prototype only attached behaviour to the “Draft evidence-led plan” and “Export brief” buttons.
- It was an offline single-page mockup, not a deployed website; it had no external URLs or separate pages.
- This Flask version makes the sidebar items scroll to real sections and implements an actual /export route that returns a downloadable file.

TROUBLESHOOTING
- “Address already in use”: another app is using port 5000. Stop it, or change port=5000 to port=5001 in app.py and open http://127.0.0.1:5001.
- “No module named flask”: activate the project's .venv, then run `python -m pip install -r requirements.txt`.
- A downloaded brief is not showing: check your browser's Downloads folder.
