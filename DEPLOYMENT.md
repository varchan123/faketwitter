# Quick Deployment Guide for Render

## 🚀 Deploy Your FakeTwitter App in 5 Minutes

### Step 1: Prepare Your Files

All files are ready! Just make sure you have:
- ✅ app.py
- ✅ FakeTwitterAPI.py
- ✅ templates/ folder
- ✅ static/ folder
- ✅ requirements.txt
- ✅ Procfile
- ✅ users.json

### Step 2: Push to GitHub

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: FakeTwitter app"

# Create a new repository on GitHub, then:
git remote add origin https://github.com/YOUR-USERNAME/faketwitter-app.git
git branch -M main
git push -u origin main
```

### Step 3: Deploy on Render

1. Go to https://dashboard.render.com/

2. Click **"New +"** → **"Web Service"**

3. Connect your GitHub repository

4. Configure:
   ```
   Name: faketwitter-app
   Environment: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app
   ```

5. Add Environment Variables:
   - `SECRET_KEY`: `your-super-secret-key-here-change-me`
   - `APP_URL`: (will be provided after deploy, like `https://faketwitter-app.onrender.com`)

6. Click **"Create Web Service"**

7. Wait for deployment (3-5 minutes)

### Step 4: Update APP_URL

After deployment:

1. Copy your app URL (e.g., `https://faketwitter-app.onrender.com`)
2. Go to your service settings
3. Update the `APP_URL` environment variable with this URL
4. Save changes (app will redeploy)

### Step 5: Access Your App

Visit your app URL and login with:
- Username: `demo`
- Password: `demo`

## 🎉 Done!

Your FakeTwitter app is now live!

---

## Optional: Deploy FastAPI Backend Separately

If you want to deploy the FastAPI backend on Render:

1. Create another Web Service

2. Configure:
   ```
   Name: faketwitter-api
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn FakeTwitterAPI:app --host 0.0.0.0 --port $PORT
   ```

3. After deployment, update your Flask app's `API_URL` environment variable:
   ```
   API_URL: https://faketwitter-api.onrender.com
   ```

---

## Important Notes

### Free Tier Limitations

Render's free tier has some limitations:
- ⏱️ Apps spin down after 15 minutes of inactivity
- 💾 Storage is ephemeral (resets on restart)
- 🐌 First request after spin-down is slower

### Data Persistence

For production with persistent data:
1. Upgrade to Render's paid plan with persistent disks, OR
2. Use external database (PostgreSQL, MongoDB), OR
3. Use cloud storage for images (AWS S3, Cloudinary)

### Getting Your App URL

Your app URL will be:
```
https://YOUR-APP-NAME.onrender.com
```

Replace `YOUR-APP-NAME` with what you named your service.

---

## Troubleshooting

**Problem**: Build fails
- Solution: Check requirements.txt has all dependencies

**Problem**: App crashes on start
- Solution: Check logs in Render dashboard
- Ensure gunicorn is in requirements.txt

**Problem**: 502 Bad Gateway
- Solution: App is still deploying, wait a minute

**Problem**: Images disappear after restart
- Solution: This is expected on free tier (ephemeral storage)
- Use cloud storage for production

---

## Need Help?

Check the main README.md for detailed documentation!
