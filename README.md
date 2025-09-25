# Resume Tailor

A modern web application that helps you tailor your resume to job descriptions using AI.

## Features

- **Resume Management**: Store and manage your work experiences, projects, and skills
- **AI-Powered Tailoring**: Automatically tailor your resume to match job descriptions
- **Multiple Export Formats**: Export your resume as PDF or DOCX
- **Modern Tech Stack**: Built with Next.js, FastAPI, and Turso (SQLite)

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 18+
- Turso CLI (for database setup)

### Installation

1. Clone the repository
2. Set up the backend:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Set up the frontend:
   ```bash
   cd frontend
   npm install
   ```

4. Set up environment variables (see `.env.example` files in both frontend and backend directories)

### Running the Application

1. Start the backend:
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

2. Start the frontend:
   ```bash
   cd frontend
   npm run dev
   ```

3. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Tech Stack

- **Frontend**: Next.js 14, TypeScript, Tailwind CSS
- **Backend**: FastAPI, Python 3.9+
- **Database**: Turso (SQLite)
- **ORM**: SQLAlchemy 2.0 with async support
- **AI**: GPT-5 via MCP integration
- **Export**: Markdown → PDF/DOCX

## License

MIT
