# TermSheetValidation

TermSheetValidation is a small monorepo that contains a Python backend and a JavaScript frontend (Vite + Tailwind). The repository is organized so you can develop and run the backend and frontend independently or together.

Repository layout (top-level)
- backend/        — Python backend (entrypoint: backend/main.py)
  - backend/      — backend package
  - routes/
  - services/
  - models/
  - schemas/
  - tests/
  - requirements.txt
  - main.py
  - uploads/
  - reports/
  - logs.txt
- frontend/       — Frontend application (Vite, Tailwind)
  - src/
  - public/
  - dist/
  - index.html
  - package.json
  - package-lock.json
  - vite.config.js
  - tailwind.config.js

What this README is based on
I inspected the repository structure and files to determine the primary languages and the likely entrypoints:
- The backend is Python-based (requirements.txt present and main.py is the apparent entrypoint).
- The frontend is a JavaScript app using Vite + Tailwind (package.json, vite.config.js, tailwind.config.js, index.html present).

Quick start

Prerequisites
- Python 3.8+ and pip
- Node.js 18+ and npm (or pnpm/yarn if you prefer)
- Git (to clone the repo)

Clone the repository
git clone https://github.com/paraspatil11/TermSheetValidation.git
cd TermSheetValidation

Backend (Python)
1. Create and activate a virtual environment:
   python -m venv .venv
   - On macOS/Linux: source .venv/bin/activate
   - On Windows (PowerShell): .venv\Scripts\Activate.ps1

2. Install Python dependencies:
   pip install -r backend/requirements.txt

3. Run the backend:
   python backend/main.py

Notes:
- main.py appears to be the backend entrypoint. If your project uses an application server (uvicorn/gunicorn) update the run command accordingly.
- Tests for the backend live in backend/tests/ — run them with your chosen test runner (pytest/unittest) after installing dev dependencies.

Frontend (Vite + Tailwind)
1. Change into the frontend folder and install dependencies:
   cd frontend
   npm install

2. Start the dev server:
   npm run dev

3. Build for production:
   npm run build
   (the production build output is typically written to frontend/dist/)

Notes:
- Scripts in package.json provide the exact npm commands. If you use pnpm or yarn, replace npm install / npm run ... with the corresponding commands.

Running frontend and backend together
- Start the backend first (python backend/main.py), then start the frontend dev server (cd frontend && npm run dev).
- If the frontend needs to call backend APIs, configure the API base URL used by the frontend (e.g., environment variables or a proxy in vite.config.js). I couldn't read environment-specific configuration from the repository during inspection, so adjust the frontend configuration to point to your backend address and port.

Configuration and environment
- Backend dependencies are listed in backend/requirements.txt.
- Frontend dependencies and scripts are in frontend/package.json.
- Check backend/schemas/ and backend/config (if present) for any additional configuration or schema files you should set up before running the app.
- Uploaded files and generated reports may be stored under backend/uploads/ and backend/reports/ respectively.

Testing
- Backend tests are located under backend/tests/.
- Inspect package.json for frontend test scripts (e.g., vitest/jest) and run them from the frontend folder.

Development tips
- Use a dedicated virtual environment for the backend to avoid dependency conflicts.
- If you need to serve the frontend build with the backend in production, build the frontend (npm run build) and configure the backend to serve the contents of frontend/dist/ (or serve it from a static file server / CDN).

Contributing
- Fork -> branch -> commit -> pull request.
- Please include tests for any new backend logic (backend/tests/) and add/update frontend tests where appropriate.

License
- No license file was found in the repository during inspection. Add a LICENSE file (e.g., MIT, Apache-2.0) and update this README with the chosen license.

Maintainer / Contact
- Repository owner: paraspatil11
- Repo: https://github.com/paraspatil11/TermSheetValidation

 <img width="1919" height="933" alt="Screenshot 2025-11-28 221410" src="https://github.com/user-attachments/assets/26c98122-6e7a-4c3c-ab91-9b32bc9ed030" />

 <img width="1899" height="929" alt="Screenshot 2025-11-28 221736" src="https://github.com/user-attachments/assets/12ee3d8e-93f3-4c7b-8c7d-2722aa682eb5" />

<img width="1915" height="928" alt="Screenshot 2025-11-28 221605" src="https://github.com/user-attachments/assets/574178d1-4fbe-4aa2-9797-22b1e2813fb3" />

<img width="1885" height="913" alt="Screenshot 2025-11-28 221823" src="https://github.com/user-attachments/assets/cfe68ca0-8374-4a44-a95a-2892521905c3" />

<img width="1919" height="854" alt="Screenshot 2025-11-28 221327" src="https://github.com/user-attachments/assets/a6b2ccbc-720e-40ba-8550-718eec80bde8" />

<img width="1919" height="932" alt="Screenshot 2025-11-28 221527" src="https://github.com/user-attachments/assets/a55a0650-b1bf-472b-a36b-277de2e3a5f5" />
