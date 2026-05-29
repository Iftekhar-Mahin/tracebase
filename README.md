# Tracebase

> **Developer Memory & Repository Intelligence Platform**

Tracebase is a local-first platform designed to help solo developers preserve project context, understand codebase evolution, reduce cognitive overload, and maintain long-term architectural understanding.

It acts as your project memory engine, semantic repository search platform, and repository activity dashboard.

---

## 🚀 Phase 1 Foundation Features

- **Local Git Repository Connection:** Add any local git repository absolute path to instantly sync.
- **Incremental Git Parsing Engine:** Automatically extracts commit timelines, authors, dates, message summaries, and impacted files.
- **Codebase Activity Trends & Analytics:** Visualizes commit frequency, active days, and project momentum.
- **Hotspot Zone Detection:** Identifies the most frequently modified files in your repository to pin-point potential instability zones.
- **Sleek Developer-Centric UI:** Dark-mode dashboard inspired by Vercel, Linear, and Obsidian. Fully responsive, premium, and clean.

---

## 🛠️ Architecture

Tracebase is built using a clean, modular monolith philosophy:

- **Frontend:** Next.js 15, TypeScript, Tailwind CSS, shadcn/ui.
- **Backend:** FastAPI (Python).
- **Database:** PostgreSQL (with `pgvector` for Phase 2 semantic search), falling back dynamically to SQLite for single-developer zero-friction installations.
- **Git Analysis:** GitPython.

---

## 📦 Running Tracebase

### 1. Prerequisites
- **Python 3.10+**
- **Node.js 18+** & **npm**
- **Git**

### 2. Backend Setup
1. Navigate to the `backend/` directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the API server:
   ```bash
   python main.py
   ```
   *The server runs locally at `http://localhost:8000`. Swagger documentation is available at `http://localhost:8000/docs`.*

### 3. Test Indexing a Repository (CLI)
You can run our verification CLI tool to test indexing any local repository into your local SQLite store:
```bash
python backend/tests/test_indexing.py
```

### 4. Frontend Setup
1. Navigate to the `frontend/` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the development server:
   ```bash
   npm run dev
   ```
   *Open `http://localhost:3000` to view the Tracebase Dashboard.*
