<<<<<<< HEAD
# AI Smart Mess & Canteen Management System

A complete full-stack smart mess platform for reducing queues, preventing overcrowding, forecasting food demand, lowering waste, personalizing meals, and rewarding healthy zero-waste behavior.

## Tech Stack

- Frontend: React, Vite, TypeScript, Tailwind CSS, Framer Motion, React Router, React Query, Axios, Recharts, QR code generation.
- Backend: FastAPI, Firebase Auth, Firestore, Firebase Storage-ready architecture.
- AI/ML: Python modules prepared for crowd prediction, food forecasting, meal recommendations, and waste prediction using mock outputs that can be replaced with trained Scikit-learn pipelines.
- Deployment: Firebase Hosting or Vercel for frontend; Railway or Render for backend.

## Folder Structure

```text
frontend/src/
  animations/  motion presets
  assets/      static brand/media assets
  components/  reusable UI and dashboard components
  context/     Firebase auth context
  hooks/       reusable React hooks
  layouts/     protected app shell
  mock/        realistic demo data
  pages/       landing, auth, student, admin, wallet, analytics, QR, profile
  routes/      route guards
  services/    Firebase and API clients
  utils/       shared helpers

backend/app/
  config/      settings and Firebase initialization
  controllers/ route orchestration
  middleware/  Firebase token verification
  ml/          crowd, food, recommendation, waste modules
  models/      Pydantic request/response models
  routes/      FastAPI routers
  services/    Firestore and business logic
  utils/       shared backend helpers
```

## Local Setup

Frontend:

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

Backend:

```bash
cd backend
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

If your default Python is newer than package wheel support, use Python 3.12 as shown above. The repo includes `backend/runtime.txt` and `backend/.python-version` for deployment/runtime selection.

Alternative if `py -3.12` is unavailable:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 8000
```

Open:

- Frontend: `http://localhost:5173`
- Backend health: `http://localhost:8000/health`
- API docs: `http://localhost:8000/docs`

## Firebase Configuration

Frontend `.env`:

```env
VITE_API_BASE_URL=http://localhost:8000/api
VITE_FIREBASE_API_KEY=...
VITE_FIREBASE_AUTH_DOMAIN=...
VITE_FIREBASE_PROJECT_ID=...
VITE_FIREBASE_STORAGE_BUCKET=...
VITE_FIREBASE_MESSAGING_SENDER_ID=...
VITE_FIREBASE_APP_ID=...
```

Backend `.env`:

```env
ENVIRONMENT=development
API_PREFIX=/api
FIREBASE_PROJECT_ID=...
FIREBASE_SERVICE_ACCOUNT_JSON={"type":"service_account","project_id":"..."}
ALLOWED_ORIGINS=http://localhost:5173
```

## Production Checklist

- Enable Firebase Authentication Email/Password and Google providers.
- Add Firestore security rules for `users`, `bookings`, admin-only menu updates, and read-scoped analytics.
- Set backend `ENVIRONMENT=production`.
- Restrict `ALLOWED_ORIGINS` to production frontend domains.
- Rotate service account keys and store them only in deployment secrets.
- Replace mock ML functions with persisted Scikit-learn pipelines and scheduled retraining.
- Add CI for frontend build, backend tests, formatting, and dependency scanning.
- Configure observability: request logs, error tracking, uptime checks, and Firebase usage alerts.

## Major Modules

- Landing page: futuristic SaaS homepage with glass UI, animated gradients, feature blocks, testimonials, CTA, and footer.
- Student dashboard: menu, booking prompts, crowd prediction, token balance, nutrition, and history charts.
- Meal booking: meal/slot/preference/quantity selection, deadline timer, confirmation animation, and QR code.
- AI recommendations: personalized meal cards, nutrition scores, and reward opportunity UI.
- Token wallet: reward balance, badges, leaderboard, and transaction history.
- Food analytics: waste tracking, consumption analytics, efficiency score, and crowd heatmap.
- Admin dashboard: demand prediction, waste reports, student stats, quantity/menu/notification controls, and export action.
- FastAPI backend: modular routers, Firebase auth middleware, Firestore booking persistence, analytics services, ML architecture.

See `API.md` and `DEPLOYMENT.md` for endpoint and deployment details.
=======
# AI_SMART_CANTEEN
>>>>>>> b7bc22147f813016550477c0b2a699c773014370
