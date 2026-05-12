# Deployment Guide

## Firebase Setup

1. Create a Firebase project.
2. Enable Authentication providers: Email/Password and Google.
3. Create Firestore in production mode.
4. Create Storage.
5. Add a web app and copy the config into `frontend/.env`.
6. Generate a service account JSON and put the compact JSON value into `backend/.env` as `FIREBASE_SERVICE_ACCOUNT_JSON`.

Firestore collections:

- `users`: `uid`, `name`, `email`, `role`, `hostel`, `tokenBalance`, `createdAt`
- `bookings`: `uid`, `mealType`, `quantity`, `bookingTime`, `qrCode`, `status`

## Frontend: Firebase Hosting

```bash
cd frontend
npm install
npm run build
npm install -g firebase-tools
firebase login
firebase use <project-id>
firebase deploy --only hosting
```

## Frontend: Vercel

```bash
cd frontend
npm install
npm run build
vercel --prod
```

Set all `VITE_*` variables in the Vercel dashboard.

## Backend: Railway

```bash
cd backend
railway login
railway init
railway variables set ENVIRONMENT=production
railway variables set API_PREFIX=/api
railway variables set ALLOWED_ORIGINS=https://your-frontend.web.app
railway variables set FIREBASE_PROJECT_ID=<project-id>
railway variables set FIREBASE_SERVICE_ACCOUNT_JSON='<compact-service-account-json>'
railway up
```

Railway uses `railway.json` and starts:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

## Backend: Render

Create a Web Service with:

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Root directory: `backend`
- Runtime: Python 3.12, matching `runtime.txt`

Add the same environment variables listed above.
