# 🚀 Live Hosting Guide - Groww Stock & Bond Portfolio Tracker

Your complete code has already been committed and pushed to your GitHub repository:
👉 **[https://github.com/Pritanjan/Stock_Recommendation](https://github.com/Pritanjan/Stock_Recommendation)**

---

## 🌟 Method 1: Deploy on Render (Recommended • 100% Free • 2 Minutes)

Render is the simplest way to host this project because the FastAPI backend directly serves the interactive web dashboard, meaning you only need **one single free service** with zero configuration headaches!

### Quick Steps:
1. Go to **[dashboard.render.com](https://dashboard.render.com/)** and sign in with your GitHub account.
2. Click **New +** (top right) and choose **Web Service**.
3. Select **Build and deploy from a Git repository** and connect your repo: `Pritanjan/Stock_Recommendation`.
4. Fill in these settings:
   - **Name**: `groww-portfolio-tracker` (or any name you like)
   - **Region**: Singapore or Frankfurt (closest to India)
   - **Branch**: `master`
   - **Root Directory**: `my_stock/backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Instance Type**: `Free`
5. Click **Create Web Service**.
6. Render will build and deploy your site in about 1–2 minutes. Once finished, you will receive a public HTTPS URL (e.g. `https://groww-portfolio-tracker.onrender.com`) that you can open on your phone, laptop, or share with anyone!

---

## ⚡ Method 2: Deploy on Railway (Free Tier • Instant)

1. Go to **[railway.app](https://railway.app/)** and log in with GitHub.
2. Click **New Project** > **Deploy from GitHub repo**.
3. Select `Pritanjan/Stock_Recommendation`.
4. Under **Settings**:
   - **Root Directory**: `my_stock/backend`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Under **Networking**, click **Generate Domain** to get your public live URL.

---

## ☁️ Method 3: Deploy on Koyeb (Free Always • Fast in India)

1. Go to **[app.koyeb.com](https://app.koyeb.com/)** and log in with GitHub.
2. Click **Create App** > **GitHub**.
3. Select `Pritanjan/Stock_Recommendation`.
4. Settings:
   - **Work Directory**: `my_stock/backend`
   - **Build Type**: `Buildpack`
   - **Run Command**: `uvicorn main:app --host 0.0.0.0 --port 8000`
5. Click **Deploy**.

---

## 💻 Method 4: Dual Service (Vercel Frontend + Render Backend)

If you prefer using the Next.js React frontend:
1. Deploy `my_stock/backend` to Render (as outlined in Method 1).
2. Go to **[vercel.com](https://vercel.com/)** > **Add New Project** > Select `Pritanjan/Stock_Recommendation`.
3. Set **Root Directory** to `my_stock/frontend`.
4. Add Environment Variable:
   - `NEXT_PUBLIC_API_URL` = `https://your-backend.onrender.com`
5. Click **Deploy**.
