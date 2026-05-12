# Fullstack CI/CD App
**Student:** Ahmatbek | **ID:** 230104029

Task Manager — Full-Stack app with CI/CD pipeline.

## Stack
- **Frontend:** HTML + JS served by Nginx
- **Backend:** Python Flask REST API
- **Database:** PostgreSQL (Railway)
- **CI:** GitHub Actions (pytest)
- **CD:** Railway.app (auto-deploy on push)

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/data | Get all tasks |
| POST | /api/data | Add a task `{ "title": "..." }` |
| DELETE | /api/data/:id | Delete a task by ID |

## Railway Deployment

### 1. Create PostgreSQL
New Project → Database → PostgreSQL  
(Railway auto-generates `DATABASE_URL`)

### 2. Deploy Backend
New → Deploy from GitHub repo  
Root Directory: `/backend`  
Variables:
- `DATABASE_URL` → reference from PostgreSQL service
- `PORT` = `5000`

Then: Settings → Networking → Generate Domain → copy URL

### 3. Deploy Frontend
New → Deploy from GitHub repo  
Root Directory: `/frontend`  
Variables:
- `VITE_API_URL` = `https://<your-backend-url>`

Then: Settings → Networking → Generate Domain

## CI (GitHub Actions)
Tests run automatically on every push to `main`.  
Check the Actions tab for the green checkmark ✅
