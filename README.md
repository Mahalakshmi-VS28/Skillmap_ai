# SkillMap AI 🎯

### Intelligent Skill Gap Analyzer & Personalized Career Roadmap Generator
> *Discover Your Gaps. Build Your Skills. Map Your Future.*

---

## 📖 1. Project Overview

**SkillMap AI** is an intelligent, full-stack career guidance and talent enablement platform engineered to bridge the divide between academic curricula and rapidly evolving tech industry prerequisites. By evaluating technical proficiencies through adaptive assessments, SkillMap AI computes transparent, quantitative skill gaps against real-world job roles and synthesizes structured, week-by-week personalized learning roadmaps paired with hands-on portfolio project recommendations.

---

## ❗ 2. Problem Statement

Computer science and engineering students frequently encounter major hurdles when preparing for tech careers:
- **Ambiguity in Industry Expectations**: Academic syllabi often lag behind modern industry tech stacks and expectations.
- **Lack of Quantitative Assessment**: Students rarely know their actual technical proficiency relative to industry standards before applying.
- **Information Overload**: Endless online tutorials, bootcamps, and resources create analysis paralysis without a personalized sequence.
- **Generic Guidance**: Static career roadmaps do not adapt to an individual student's existing strengths or specific missing competencies.

---

## 💡 3. Proposed Solution

SkillMap AI provides a closed-loop, data-driven career navigation system:
1. **Dynamic Profiling**: Students document their academic background, target career aspiration, and self-reported proficiencies.
2. **Adaptive Diagnostic Assessments**: Interactive multi-tier technical quizzes validate foundational, intermediate, and advanced competency.
3. **Quantitative Skill Gap Analysis**: A weighted matching engine evaluates the student against role prerequisites, outputting an exact **Career Readiness Score** and **Skill Gap Percentage**.
4. **Tailored Learning Roadmaps**: Week-by-week milestone plans curated with high-quality, verified free learning resources.
5. **Practical Project Recommendations**: Tiered real-world portfolio projects that demonstrate mastery of missing skills.
6. **Executive Dashboard**: Real-time progress monitoring with interactive milestone tracking.

---

## ✨ 4. Main Features

- 👤 **Student Profile & Competency Management**: Track degree, department, year of study, target career, and 40+ granular technical skills.
- 📝 **Interactive Skill Assessments**: Topic-specific assessments (Python, React, Machine Learning, SQL, Data Science, Git, Docker, etc.) with real-time scoring and diagnostic question breakdowns.
- 📊 **Quantitative Skill Gap Engine**: Transparent mathematical gap evaluation:
  $$\text{Career Readiness Score} = \frac{\sum \min(\text{Assessed Level}, \text{Required Level}) \times \text{Weight}}{\sum \text{Required Level} \times \text{Weight}} \times 100\%$$
- 🧭 **Multi-Track Career Matching**: Compares student competencies across multiple pathways (AI/ML Engineer, Full Stack Developer, Data Analyst, Cloud Engineer, Cybersecurity Analyst, Python Developer) with salary benchmarks and one-click career goal switching.
- 🗺️ **Personalized Week-by-Week Roadmaps**: Sequenced milestones featuring free verified resources (Harvard CS50, Fast.ai, MDN, Scikit-Learn, LeetCode) and interactive progress tracking.
- 🛠️ **Portfolio Project Recommendations**: Curated practical projects complete with tech stack, expected outcomes, and skill tiers.
- 📈 **Executive Analytics Dashboard**: Instant snapshot of readiness percentage, completed milestones, quiz records, and upcoming tasks.
- ⚡ **Instant Judge Demo Mode**: One-click demo login pre-configured with rich sample assessments and roadmaps for instant evaluation.

---

## 🛠️ 5. Technology Stack

| Layer | Technology | Description |
|---|---|---|
| **Frontend Framework** | [React 18](https://react.dev/) | Component-based modern user interface |
| **Styling & Design** | [Tailwind CSS v3](https://tailwindcss.com/) | Modern utility-first styling with glassmorphism |
| **Icons** | [Lucide React](https://lucide.dev/) | Clean, scalable UI icons |
| **Routing** | [React Router v6](https://reactrouter.com/) | Client-side single-page app routing |
| **HTTP Client** | [Axios](https://axios-http.com/) | API communication with JWT interceptors |
| **Build Tool** | [Vite 5](https://vitejs.dev/) | High-performance frontend bundler & dev server |
| **Backend Framework** | [FastAPI](https://fastapi.tiangolo.com/) | High-performance, async Python web API framework |
| **Database ORM** | [SQLAlchemy 2.0](https://www.sqlalchemy.org/) | Python SQL toolkit and Object Relational Mapper |
| **Database Engine** | [SQLite](https://sqlite.org/) | Persistent, zero-configuration relational database |
| **Data Validation** | [Pydantic v2](https://docs.pydantic.dev/) | Data parsing, validation, and settings management |
| **Authentication & Security** | [Python-Jose](https://github.com/mpdavis/python-jose) & [Passlib (Bcrypt)](https://passlib.readthedocs.io/) | Cryptographic JWT tokens & secure salted password hashing |
| **Server Engine** | [Uvicorn](https://www.uvicorn.org/) | Lightning-fast ASGI web server |

---

## 🏛️ 6. System Architecture

```mermaid
flowchart TD
    subgraph Client["Frontend Client (React 18 + Vite)"]
        UI["Tailwind UI & Glassmorphism Pages"]
        AuthCtx["Auth Context & JWT State"]
        AxiosClient["Axios API Client"]
        UI --> AuthCtx
        AuthCtx --> AxiosClient
    end

    subgraph Server["Backend API (FastAPI + Uvicorn)"]
        Router["FastAPI REST Routers"]
        AuthMiddleware["JWT Authentication Middleware"]
        RecEngine["Recommendation & Skill Gap Engine"]
        KnowledgeBase["Career & Assessment Knowledge Base"]
        
        AxiosClient -- "HTTP / REST (Port 8000)" --> Router
        Router --> AuthMiddleware
        Router --> RecEngine
        RecEngine --> KnowledgeBase
    end

    subgraph Storage["Data Persistence Layer"]
        ORM["SQLAlchemy ORM"]
        DB[(SQLite Database: skillmap.db)]
        
        Router --> ORM
        ORM --> DB
    end
```

---

## 📂 7. Project Folder Structure

```
Skill_map_ai/
├── .env.example                # Safe environment variables template
├── .gitignore                  # Git exclusion rules (node_modules, venv, secrets, db, build artifacts)
├── README.md                   # Complete project documentation & execution guide
├── start_all.bat               # One-click Windows starter (Database seed + Full-Stack execution)
├── start_backend.bat           # Dedicated backend starter script
├── start_frontend.bat          # Dedicated frontend dev server starter script
│
├── backend/
│   ├── .env.example            # Backend-specific environment template
│   ├── requirements.txt        # Python backend dependencies
│   ├── run.py                  # Backend application launcher (Uvicorn)
│   ├── seed_data.py            # Demo database seeder with pre-configured student accounts
│   ├── test_backend.py         # Automated verification test suite (12/12 passing tests)
│   └── app/
│       ├── __init__.py
│       ├── database.py         # SQLite connection & session maker
│       ├── main.py             # FastAPI app factory, CORS & SPA static server
│       ├── core/
│       │   ├── config.py       # Pydantic environment settings
│       │   └── security.py     # Password hashing & JWT token generation
│       ├── models/
│       │   ├── assessment.py   # Assessment attempt & score ORM models
│       │   ├── profile.py      # Student profile & skill ORM models
│       │   ├── roadmap.py      # Roadmap milestone & task ORM models
│       │   └── user.py         # Student user account ORM models
│       ├── routes/
│       │   ├── analysis.py     # Skill gap analysis & career recommendation endpoints
│       │   ├── assessment.py   # Question delivery & quiz submission endpoints
│       │   ├── auth.py         # Registration & login endpoints
│       │   ├── dashboard.py    # Executive metrics & progress endpoints
│       │   ├── profile.py      # Student profile & skill management endpoints
│       │   └── roadmap.py      # Weekly milestone & task toggling endpoints
│       └── services/
│           ├── knowledge_base.py        # Industry benchmarks, skills database & quiz questions
│           └── recommendation_engine.py # Core algorithmic gap calculation & roadmap generation
│
└── frontend/
    ├── package.json            # Frontend dependencies & npm scripts
    ├── postcss.config.js       # PostCSS configuration for Tailwind CSS
    ├── tailwind.config.js      # Tailwind theme configuration
    ├── vite.config.js          # Vite build config with backend proxy
    ├── index.html              # HTML entry point
    └── src/
        ├── App.jsx             # Main router & page layout
        ├── index.css           # Tailwind directives & glassmorphic custom utilities
        ├── index.jsx           # React DOM root render
        ├── components/
        │   ├── Footer.jsx      # Reusable application footer
        │   └── Navbar.jsx      # Navigation bar with user profile & dynamic auth state
        ├── hooks/
        │   └── useAuth.jsx     # Authentication context & persistent local session management
        ├── pages/
        │   ├── LandingPage.jsx              # Hero section, feature showcase & instant demo launch
        │   ├── LoginPage.jsx                # Secure student login & one-click demo access
        │   ├── StudentProfile.jsx           # Academic background & technical skill selector
        │   ├── SkillAssessment.jsx          # Interactive multi-level adaptive domain quizzes
        │   ├── SkillGapAnalysis.jsx         # Visual readiness metrics, gap breakdown & formula
        │   ├── CareerRecommendations.jsx    # Ranked alternative career paths & salary benchmarks
        │   ├── LearningRoadmap.jsx          # Week-by-week actionable milestone roadmap
        │   ├── ProjectRecommendations.jsx   # Tiered real-world portfolio project suggestions
        │   └── StudentDashboard.jsx         # Executive overview & real-time progress monitor
        └── services/
            └── api.js          # Axios instance configured with JWT bearer headers
```

---

## ⚙️ 8. Installation Instructions

### Prerequisites
- **Python**: Version 3.10, 3.11, or 3.12 installed ([python.org](https://www.python.org/downloads/))
- **Node.js**: Version 18.x or 20.x+ installed ([nodejs.org](https://nodejs.org/))
- **Git**: Installed for version control ([git-scm.com](https://git-scm.com/))

### Step 1: Clone the Repository
```bash
git clone https://github.com/Mahalakshmi-VS28/Skillmap_ai.git
cd Skillmap_ai
```

### Step 2: Backend Setup
```bash
cd backend

# Create and activate virtual environment (optional but recommended)
python -m venv venv

# Windows:
venv\Scripts\activate
# macOS/Linux:
# source venv/bin/activate

# Install required Python packages
pip install -r requirements.txt

# Create .env configuration from example
copy .env.example .env   # Windows
# cp .env.example .env    # macOS/Linux
```

### Step 3: Frontend Setup
```bash
# From project root, navigate to frontend
cd ../frontend

# Install npm dependencies
npm install
```

---

## 🚀 9. Execution Instructions

### Option A: One-Click Windows Launch
From the repository root, double-click or run:
```cmd
start_all.bat
```
*This seeds the demo database, starts the backend server, and launches your browser to `http://localhost:8000`.*

---

### Option B: Manual Execution (Standard Multi-Terminal)

#### 1. Backend Execution:
```bash
cd backend

# Seed initial test data and demo user profiles
python seed_data.py

# (Optional) Run the automated backend verification test suite
python test_backend.py

# Start the FastAPI server
python run.py
```
- **Backend API**: `http://localhost:8000`
- **Health Check**: `http://localhost:8000/health`

#### 2. Frontend Execution:
```bash
cd frontend

# Start the Vite development server
npm start
```
- **Frontend Application**: `http://localhost:3000`

---

## 🔑 10. Pre-Seeded Demo Accounts (Instant Testing)

For rapid evaluation without manual registration, the database comes pre-configured with two realistic student profiles:

| Account Name | Email | Password | Pre-Configured Career Track | Status |
|---|---|---|---|---|
| **Arjun Kumar** | `demo@skillmap.ai` | `demo1234` | **AI/ML Engineer** | Seeded with 5 completed quizzes, active gap analysis & customized roadmap |
| **Priya Sharma** | `demo2@skillmap.ai` | `demo1234` | **Full Stack Developer** | Seeded with frontend/backend skills, React quiz record & full stack roadmap |

> 💡 **Quick Demo Access**: Click the **"⚡ Instant Judge Demo"** button directly on the Landing Page or Login Page for instant one-click access.

---

## 📑 11. API Documentation

FastAPI provides automated, interactive API documentation out of the box:
- **Swagger UI Interactive Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc Alternative Documentation**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **OpenAPI JSON Specification**: `http://localhost:8000/openapi.json`

### Key Endpoints:
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/auth/register` | Register a new student account |
| `POST` | `/api/auth/login/json` | Authenticate and obtain JWT access token |
| `GET` | `/api/auth/me` | Fetch authenticated student profile |
| `GET` | `/api/profile/me` | Retrieve academic details and registered skills |
| `POST` | `/api/profile/me` | Update target career goal and skills |
| `GET` | `/api/profile/skills-list` | Get comprehensive list of supported technologies |
| `GET` | `/api/profile/careers-list` | Get list of industry career paths |
| `GET` | `/api/assessment/questions/{skill}` | Retrieve diagnostic quiz questions for skill |
| `POST` | `/api/assessment/submit` | Submit quiz answers and calculate proficiency |
| `GET` | `/api/analysis/skill-gap` | Execute core skill gap algorithm vs career goal |
| `GET` | `/api/analysis/career-recommendations`| Multi-track readiness comparison |
| `GET` | `/api/analysis/projects` | Fetch recommended hands-on portfolio projects |
| `GET` | `/api/roadmap/tasks` | Get week-by-week actionable learning tasks |
| `PATCH` | `/api/roadmap/tasks/{task_id}` | Toggle completion status of milestone task |
| `GET` | `/api/dashboard/stats` | Retrieve aggregate metrics for executive dashboard |

---

## 📸 12. Screenshots & UI Showcase

*(Screenshots can be added here once deployment is captured)*

| Feature View | Preview Placeholder |
|---|---|
| **Landing Page & Instant Demo** | `![SkillMap AI Landing Page](docs/screenshots/landing_page.png)` |
| **Student Profile & Skill Selection** | `![Student Profile](docs/screenshots/profile_view.png)` |
| **Adaptive Skill Assessment** | `![Skill Assessment](docs/screenshots/assessment.png)` |
| **Skill Gap Analysis & Formula** | `![Skill Gap Analysis](docs/screenshots/gap_analysis.png)` |
| **Multi-Track Career Recommendations**| `![Career Matching](docs/screenshots/career_recommendations.png)` |
| **Personalized Learning Roadmap** | `![Learning Roadmap](docs/screenshots/roadmap.png)` |
| **Portfolio Project Recommendations** | `![Project Recommendations](docs/screenshots/project_recommendations.png)` |
| **Executive Student Dashboard** | `![Student Dashboard](docs/screenshots/dashboard.png)` |

---

## 🔮 13. Future Enhancements

- 🤖 **LLM-Powered Career Mentorship**: Integration with Gemini 1.5 Pro to provide interactive conversational interview preparation and code review.
- 🔗 **GitHub Repository & PR Verification**: Direct integration with the GitHub REST API to automatically analyze student repositories and verify practical proficiency.
- 📜 **Verified Credentials & Resume Export**: Dynamic PDF generation of completed roadmaps and verifiable skill credentials for LinkedIn profiles.
- 🏢 **Recruiter Matching Portal**: An institutional portal allowing hiring partners to match candidates based on verified quantitative readiness scores.

---

## 👩‍💻 14. Author

**Mahalakshmi V.**  
*Developer, AI/ML & Full-Stack Enthusiast*  
- **GitHub**: [@Mahalakshmi-VS28](https://github.com/Mahalakshmi-VS28)  
- **Email**: `mahalakshmivs2006@gmail.com`  

---

## 📄 15. License

This project is licensed under the MIT License - see the LICENSE file for details.
