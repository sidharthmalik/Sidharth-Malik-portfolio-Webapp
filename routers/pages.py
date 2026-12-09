from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="templates")

PROFILE = {
    "name": "Sidharth Malik", "first": "Sidharth", "title": "Data Scientist", "year": "2026",
    "tagline": "I turn messy data into clear decisions.",
    "message": "I build things that <b>solve problems</b>, <b>automate workflows</b>, and <b>create value</b>. From <b>data-driven decisions</b> to <b>AI-powered products</b>, I'm here to <b>turn ideas into reality</b>.",
    "quote": "Good analysis isn't about having more data. It's about asking better questions.",
    "about": "Analyst by training, builder by habit. I use SQL, Python and BI tools to find the story inside the numbers.",
    "location": "India",
    "email": "sidharthmalik000@gmail.com",
    "linkedin": "https://www.linkedin.com/in/sidharth-malik-66ba83291/",
    "github": "https://github.com/sidharthmalik",
    "twitter": "https://x.com/sidharthmalik01",
    "skills": [
        {"name": "SQL", "kind": "Querying"}, {"name": "Python", "kind": "Programming"},
        {"name": "Power BI", "kind": "Dashboards"}, {"name": "Tableau", "kind": "Dashboards"},
        {"name": "scikit-learn", "kind": "Machine learning"}, {"name": "PyTorch", "kind": "Deep learning basics"},
        {"name": "Pandas", "kind": "Data wrangling"}, {"name": "Data Viz", "kind": "Storytelling"},
    ],
    "education": [
        {"degree": "MCA, Data Science", "note": "In progress"},
        {"degree": "BBA, Business Analytics", "note": "Completed"},
    ],
}

PROJECTS = [
    {"name": "Lead gen with auto email follow-ups", "desc": "ML-based lead prioritization system for B2B outreach automation.",
     "tags": ["Python", "scikit-learn", "Automation"], "link": "/projects/lead-scorer", "cta": "Open live demo"},
    {"name": "Customer Segmentation", "desc": "RFM analysis and K-Means clustering on the Online Retail II dataset, with a Tableau dashboard.",
     "tags": ["Python", "K-Means", "Tableau"], "link": "/lab#rfm", "cta": "Run it live"},
    {"name": "SQL Playground", "desc": "Write and run SQL queries against a sample dataset, right in the browser.",
     "tags": ["SQL", "Analytics"], "link": "/lab#sql", "cta": "Run it live"},
    {"name": "Movie Recommender", "desc": "Type a movie you like and get similar titles recommended.",
     "tags": ["Python", "Recommender"], "link": "/lab#movies", "cta": "Try it live"},
    {"name": "Lead Scoring Lab", "desc": "A gradient-boosting model trained in your browser, with score drivers and AI-written cold emails.",
     "tags": ["Machine learning", "FastAPI"], "link": "/lab#leads", "cta": "Try it live"},
]
LEAD_SCORER_URL = "https://sidharthmalik-lead-in-and-auto-followup-system.hf.space"


def page(request, name, **extra):
    return templates.TemplateResponse(request, name, {"profile": PROFILE, "projects": PROJECTS, **extra})


@router.get("/")
def home(request: Request): return page(request, "index.html")

@router.get("/projects")
def projects(request: Request): return page(request, "projects.html")

@router.get("/projects/lead-scorer")
def lead_scorer(request: Request): return page(request, "lead_scorer.html", demo_url=LEAD_SCORER_URL)

@router.get("/contact")
def contact(request: Request): return page(request, "contact.html")

@router.get("/lab")
def lab(request: Request): return page(request, "lab.html")
