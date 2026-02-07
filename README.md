# FakeTwitter App

A Twitter-like web application built with Flask that allows users to post text and images with timestamps. The app stores tweets in a CSV file and integrates with a FastAPI backend for authentication.

## Features

- 🔐 User authentication (OAuth2 with FastAPI backend)
- 📝 Post text tweets (up to 280 characters)
- 🖼️ Upload and display images
- ⏰ Automatic timestamps for all tweets
- 💾 CSV storage with tweet data
- 🌐 Responsive Twitter-like UI
- 🔗 App link included in each tweet record

## Project Structure

```
faketwitter-app/
├── app.py                  # Main Flask application
├── FakeTwitterAPI.py       # FastAPI backend (authentication)
├── templates/
│   ├── index.html         # Main feed page
│   └── login.html         # Login page
├── static/
│   └── uploads/           # Uploaded images storage
├── tweets.csv             # Tweet data storage
├── users.json             # User credentials
├── requirements.txt       # Python dependencies
├── Procfile              # Render deployment config
├── render.yaml           # Render service config
└── README.md             # This file
```

## CSV Format

The `tweets.csv` file stores tweets with the following columns:

| Column | Description |
|--------|-------------|
| id | Unique tweet ID |
| timestamp | ISO 8601 timestamp |
| text | Tweet text content |
| image_path | Path to uploaded image |
| app_link | Link to the app |
| username | Username of the poster |

Example:
```csv
id,timestamp,text,image_path,app_link,username
1,2024-02-07T10:30:00.123456,Hello World!,/static/uploads/20240207_103000_image.jpg,http://localhost:5000,testuser
```

## Local Setup

### Prerequisites

- Python 3.11 or higher
- pip package manager

### Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the Flask app:
```bash
python app.py
```

4. (Optional) Run the FastAPI backend in a separate terminal:
```bash
uvicorn FakeTwitterAPI__1_:app --reload --port 8000
```

5. Open your browser and navigate to:
```
http://localhost:5000
```

### Default Login Credentials

If the FastAPI backend is running, use:
- Username: `testuser` / Password: `password123`
- Username: `demo` / Password: `demo`

If the backend is not available, you can use any username/password for demo purposes.

## Deployment to Render

### Option 1: Quick Deploy (GitHub)

1. Push this code to a GitHub repository

2. Go to [Render Dashboard](https://dashboard.render.com/)

3. Click "New +" → "Web Service"

4. Connect your GitHub repository

5. Configure the service:
   - **Name**: `faketwitter-app`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

6. Add environment variables:
   - `SECRET_KEY`: Generate a random secret key
   - `APP_URL`: Your Render app URL (e.g., `https://faketwitter-app.onrender.com`)
   - `API_URL`: FastAPI backend URL (if deployed separately)

7. Click "Create Web Service"

### Option 2: Manual Deploy

1. Install Render CLI:
```bash
npm install -g render-cli
```

2. Login to Render:
```bash
render login
```

3. Deploy:
```bash
render deploy
```

### Setting Up FastAPI Backend on Render

If you want to deploy the FastAPI backend separately:

1. Create a new Web Service on Render

2. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn FakeTwitterAPI__1_:app --host 0.0.0.0 --port $PORT`

3. Update the `API_URL` environment variable in your Flask app to point to the FastAPI backend URL

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `PORT` | Port number (auto-set by Render) | No |
| `SECRET_KEY` | Flask secret key for sessions | Yes |
| `APP_URL` | Your app's URL | Yes |
| `API_URL` | FastAPI backend URL | No |

## API Integration

The Flask app integrates with the FastAPI backend for:

1. **Authentication** (`POST /token`):
   - Validates user credentials
   - Returns access token

2. **Tweet Retrieval** (`GET /tweets`):
   - Fetches all tweets from backend
   - Requires authentication token

### Fallback Mode

If the FastAPI backend is unavailable, the app operates in fallback mode:
- Simple demo authentication (any username/password)
- Reads/writes tweets from local `tweets.csv`
- All core functionality remains available

## Usage

### Posting a Tweet

1. Log in with your credentials
2. Type your tweet (max 280 characters)
3. (Optional) Click the image icon to upload a photo
4. Click "Tweet" to post

### Viewing Tweets

- All tweets appear in the feed below the compose box
- Newest tweets appear first
- Each tweet shows:
  - Username
  - Timestamp
  - Text content
  - Image (if attached)

## File Persistence on Render

⚠️ **Important**: Render's free tier uses ephemeral storage, meaning:
- Uploaded files and CSV data will be lost on app restart
- For production, consider using:
  - Render's persistent disks (paid)
  - Cloud storage (AWS S3, Cloudinary)
  - External database (PostgreSQL, MongoDB)

## Development

### Adding New Features

The codebase is structured for easy extension:

- **Authentication**: Modify `login()` route in `app.py`
- **Tweet Storage**: Update `save_tweet_to_csv()` function
- **UI Changes**: Edit templates in `templates/` directory
- **Styling**: Modify inline CSS in HTML templates

### Running Tests

```bash
# Test Flask app
python app.py

# Test FastAPI backend
uvicorn FakeTwitterAPI__1_:app --reload --port 8000
```

## Troubleshooting

### Issue: Images not displaying
- Check that `static/uploads/` directory exists
- Verify file permissions
- Ensure image paths are correct in CSV

### Issue: Authentication fails
- Verify FastAPI backend is running
- Check `users.json` file exists
- Confirm API_URL environment variable is correct

### Issue: CSV not updating
- Check write permissions for `tweets.csv`
- Verify app has access to filesystem
- On Render, remember storage is ephemeral

## Security Notes

⚠️ **For Production Use**:

1. Change the default `SECRET_KEY`
2. Use HTTPS for all connections
3. Implement proper password hashing (bcrypt)
4. Add CSRF protection
5. Sanitize user inputs
6. Set up rate limiting
7. Use environment variables for sensitive data

## License

This is a demo project for educational purposes.

## Support

For issues or questions, please check:
- FastAPI docs: https://fastapi.tiangolo.com/
- Flask docs: https://flask.palletsprojects.com/
- Render docs: https://render.com/docs
