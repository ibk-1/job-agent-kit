"""Example: build one tailored CV and cover letter.

Copy this file into applications/<date>_<Company>_<Role>/build.py, change the
texts to match the ad, run it, and check that both PDFs are one page:
    python3 build.py && pdfinfo CV.pdf | grep Pages
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cv_builder import load_profile, build_cv, build_letter  # noqa: E402

root = os.path.dirname(HERE)
profile_path = os.path.join(root, "profile.json")
if not os.path.exists(profile_path):
    profile_path = os.path.join(HERE, "profile.example.json")
p = load_profile(profile_path)
out = os.path.join(root, "applications", "_example")
os.makedirs(out, exist_ok=True)

build_cv(
    os.path.join(out, "CV_example.pdf"), p,
    headline="Supply Chain Analyst &nbsp;·&nbsp; Planning, Data &amp; Reporting",
    summary="Supply chain analyst with two years in production planning and 18 months as a working student "
            "in logistics analytics. Builds the reports and forecasts that operations teams use every week.",
    skills=[("Planning", "S&amp;OP, demand forecasting, SAP PP, inventory policies"),
            ("Data", "Excel, Power BI, SQL, Python (pandas)"),
            ("Ways of working", "stakeholder reporting, process improvement, SMED")],
    projects=["thesis"],
)

build_letter(
    os.path.join(out, "Letter_example.pdf"), p,
    recipient=["Example GmbH", "Supply Chain team", "Hamburg"],
    subject="Application for the Junior Supply Chain Analyst (m/f/d)",
    salutation="Dear Hiring team,",
    paragraphs=[
        "I am applying for the Junior Supply Chain Analyst position in Hamburg. I'm in the final stage of my master's degree and available to start soon.",
        "At ACME Logistics I built the weekly KPI report that the operations leads use to plan their shifts. I also merged supplier data from three systems and removed about 1,200 duplicates.",
        "My honest gap is advanced optimisation software, which I would be keen to learn from your team.",
        "I would be glad to tell you more in an interview.",
    ],
    enclosures=["Curriculum vitae"],
)
for f in sorted(os.listdir(out)):
    os.system(f'pdfinfo "{os.path.join(out, f)}" | grep Pages | tr -d "\\n"; echo " {f}"')
