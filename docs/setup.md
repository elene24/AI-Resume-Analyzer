
# Development Environment Setup Example

This document serves as an example of how to clearly describe your development environment setup for your AI-powered application project.

---

## 1. Prerequisites

Before you begin, make sure you have the following installed:

- **Python 3.11+**  
  or **Node.js 18+** (depending on your project stack)
- **Git** (for cloning the repository)
- **pip / npm** (for managing dependencies)
- **Virtual environment tool** (`venv`, `conda`, or similar)

---

## 2. Cloning the Repository

```bash
git clone https://github.com/your-team/your-project-name.git
cd your-project-name

## 3. Backend Setup (Python / FastAPI)
3.1 Create Virtual Environment
# macOS / Linux
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate

3.2 Install Dependencies

requirements.txt:
fastapi==0.111.0
uvicorn==0.30.0
pydantic==2.8.2
sqlalchemy==2.0.32
psycopg2-binary==2.9.9
openai==1.35.7
python-dotenv==1.0.1
# Install backend dependencies
pip install -r requirements.txt
3.3 Run Backend
uvicorn app.main:app --reload
4. Frontend Setup (React / Next.js)
4.1 Navigate to Frontend Folder
cd frontend
4.2 Install Dependencies

package.json dependencies:
{
  "dependencies": {
    "next": "^15.0.0",
    "react": "^18.3.1",
    "axios": "^1.7.2",
    "tailwindcss": "^3.4.7",
    "lucide-react": "^0.379.0",
    "dotenv": "^16.4.5"
  }
}
# Install frontend dependencies
npm install
# or
yarn install
4.3 Run Frontend
npm run dev
5. Environment Variables
5.1 Create .env File
cp .env.example .env

5.2 Example .env.example File
# --- General Settings ---
APP_ENV=development
PORT=8000

# --- OpenAI API Key ---
OPENAI_API_KEY=sk-your-openai-api-key-here

# --- Database Connection ---
DATABASE_URL=postgresql://username:password@localhost:5432/ai_capstone_db

# --- Frontend Configuration ---
NEXT_PUBLIC_API_URL=http://localhost:8000


⚠️ Important: Do not commit .env to GitHub. Only .env.example should be version-controlled. Replace placeholders in .env with your real credentials.

6. Verification Checklist

 Repository cloned successfully

 Dependencies installed

 .env configured correctly

 Backend and frontend run without errors

Maintained by: Team AI Innovators
Last Updated: October 17, 2025


✅ This version has **real runnable shell commands for backend/venv**, **JSON for frontend**, and **`.env` example** all combined in one Markdown file.  

If you want, I can also **make a ready-to-download `setup.md` file** so you can commit it directly to your `docs/` folder. Do you want me to do that?
