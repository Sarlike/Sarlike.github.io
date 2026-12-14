"""
Everything on the website comes from this file.
Edit the text below, save, and push (or edit it right on github.com).
GitHub runs build.py and updates the site in about a minute.

Tip: wrap words in **double stars** to make them bold.
"""

NAME = "Saravanan Raju"
TAGLINE = "Data Analyst · ML / AI Engineer"

ABOUT = [
    "I work with data and computer vision. At the Center for Advanced Public Safety "
    "I built pipelines that pulled 5M+ records from public APIs. Now, as a research "
    "assistant at The University of Alabama, I train deep-learning models on satellite imagery.",
    "I'm looking for **Data Analyst**, **Data Engineer**, and **ML / AI Engineer** roles.",
]

LINKS = {
    "LinkedIn": "https://www.linkedin.com/in/raju-saravanan",
    "GitHub": "https://github.com/Sarlike",
    "Email": "mailto:saravananraju678@gmail.com",
}

# Files live in assets/resume/
RESUMES = {
    "Resume · Data Analyst": "assets/resume/Saravanan_Raju_Data_Analyst.pdf",
    "Resume · ML / AI Engineer": "assets/resume/Saravanan_Raju_ML_AI_Engineer.pdf",
}

# category: "Data" or "ML / AI"  (sets the colored tag)
# image: optional, a file in assets/img/  (use None for no image)
# links: optional, {"label": "url"}
PROJECTS = [
    {
        "title": "Same Problem, Different Wait: NYC 311 Service Equity",
        "category": "Data",
        "summary": "Does New York fix the same problem just as fast in every neighborhood? "
                   "I analyzed 7.4 million 311 service requests to find out.",
        "points": [
            "Built a pipeline from the NYC Open Data API into a dbt + DuckDB warehouse, "
            "with 30+ data-quality tests and a weekly automatic refresh.",
            "Compared each ticket with the citywide median for the same complaint type. "
            "The slowest 10% of neighborhoods wait **1.6×** as long for the same problems.",
            "The Bronx gap comes from police-handled complaints (**1.33×** the city median), not housing.",
            "Streamlit dashboard with neighborhood clustering and a 13-week demand forecast (5.7% error).",
        ],
        "tools": ["Python", "SQL", "dbt", "DuckDB", "Streamlit", "Plotly", "scikit-learn"],
        "image": "assets/img/equity_map.png",
        "links": {
            "Live dashboard": "https://nyc-311-equity.streamlit.app/",
            "Code": "https://github.com/Sarlike/nyc-311-service-equity",
        },
    },
    {
        "title": "Road Damage Detector: Do NYC Pothole Complaints Match the Streets?",
        "category": "ML / AI",
        "summary": "A computer vision model that finds cracks and potholes in street photos, "
                   "run across New York to see whether 311 pothole complaints follow real damage.",
        "points": [
            "Fine-tuned YOLO11 on 38k road photos (RDD2022) to detect 4 damage types: "
            "**mAP50 0.588**, 46 ms per photo on CPU via ONNX.",
            "Checked it on real NYC street photos against a pass mark set in advance. "
            "Retrained with NYC no-damage photos, raising precision from **30% to 65%**.",
            "Scored 25,000 street photos across 142 ZIP areas and compared damage with 311 complaints "
            "per km of street: no detectable link, with the test's limits reported.",
            "Streamlit app: upload a road photo, or explore the NYC damage map.",
        ],
        "tools": ["Python", "PyTorch", "YOLO11", "ONNX Runtime", "pandas", "Streamlit", "Plotly"],
        "image": "assets/img/road_damage_vs_complaints.png",
        "links": {
            "Live app": "https://nyc-road-damage.streamlit.app/",
            "Code": "https://github.com/Sarlike/road-damage-detector",
        },
    },
    {
        "title": "311 Smart Intake: Describe a Problem, Get the Right 311 Request",
        "category": "ML / AI",
        "summary": "A resident describes a NYC problem in their own words. The app picks the right "
                   "311 category out of 584, estimates how long the fix will take and drafts the report.",
        "points": [
            "LLM triage over an embedding shortlist: **94%** right category on the first try "
            "on a 213-case test set, against **61%** for a TF-IDF baseline.",
            "Asks one follow-up question when the description is ambiguous, and flags requests "
            "that 311 does not handle (90% recall) instead of forcing a category.",
            "LightGBM quantile model on 7.4M past requests gives a fix-time range, "
            "with a history fallback for rare or renamed categories.",
            "Gemini with a Groq fallback, a fact check for invented details, the road-damage "
            "detector for photos, and 118 tests in CI.",
        ],
        "tools": ["Python", "LLMs", "fastembed", "LightGBM", "DuckDB", "Streamlit", "pytest"],
        "image": "assets/img/smart_intake.jpg",
        "links": {
            "Live app": "https://appapppy-dsvbhvtyuvabaeejilfmql.streamlit.app/",
            "Code": "https://github.com/Sarlike/311-smart-intake",
        },
    },
    {
        "title": "SAR and Optical Satellite Image Enhancement",
        "category": "ML / AI",
        "summary": "Research at The University of Alabama.",
        "points": [
            "Aligned Sentinel-1 radar (SAR) and PlanetScope optical images to sub-pixel accuracy "
            "(Lee filtering, CLAHE, RANSAC).",
            "Designed a dual-encoder model that uses optical images to sharpen SAR detail at 3 m, "
            "trained with student-teacher distillation.",
            "Ran SAM2 segmentation pipelines over **2,000+** lakes and reservoirs in 10 regions.",
        ],
        "tools": ["PyTorch", "OpenCV", "Google Earth Engine", "SAM2", "ArcGIS Pro"],
        "image": None,
        "links": {},
    },
    {
        "title": "AlphaEvolve Replication",
        "category": "ML / AI",
        "summary": "Replicated Google's AlphaEvolve framework, where an LLM proposes code and an "
                   "evaluator scores it in a loop. Presented at the Alabama AI Exchange.",
        "points": [
            "Showed how evaluator feedback reduces errors and converges on correct algorithms.",
        ],
        "tools": ["Python", "LLMs"],
        "image": None,
        "links": {},
    },
    {
        "title": "Virtual Hand Gesture Calculator",
        "category": "ML / AI",
        "summary": "A calculator you control with hand gestures through a webcam.",
        "points": [
            "Tracks 21 hand landmarks per frame for basic and scientific operations.",
        ],
        "tools": ["Python", "OpenCV", "MediaPipe"],
        "image": None,
        "links": {},
    },
    {
        "title": "Object Detection for Blind People",
        "category": "ML / AI",
        "summary": "Led a team of 4 building a model that spots nearby obstacles in real time.",
        "points": [
            "Trained and tested on real street data to help visually impaired people move around safely.",
        ],
        "tools": ["Python", "TensorFlow"],
        "image": None,
        "links": {},
    },
]

EXPERIENCE = [
    {
        "role": "Research Assistant",
        "org": "The University of Alabama",
        "dates": "Jan 2026 – Present",
        "text": "Satellite image processing and deep learning for SAR enhancement.",
    },
    {
        "role": "Graduate Student Assistant",
        "org": "Center for Advanced Public Safety (CAPS)",
        "dates": "Mar 2024 – Dec 2025",
        "text": "C# and SQL pipelines for public-safety data (5M+ records, 90% less manual work); "
                "360° road-video tool for disaster assessment.",
    },
]

EDUCATION = [
    "**MS, Computer Science**, The University of Alabama · Dec 2025",
    "**BS, Computer Science**, Sri Ramakrishna College of Arts & Science · May 2023",
    "IBM Specialization in Artificial Intelligence & Machine Learning",
]

SKILLS = {
    "Data": ["SQL", "Python", "pandas", "dbt", "DuckDB", "Streamlit", "Plotly", "statsmodels"],
    "ML / AI": ["PyTorch", "TensorFlow", "scikit-learn", "Transformers", "OpenCV", "MediaPipe", "SAM"],
    "Tools": ["C#", "Git", "GitHub Actions", "Docker", "AWS", "Google Earth Engine", "ArcGIS Pro", "QGIS"],
}
