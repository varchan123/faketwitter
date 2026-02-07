from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.utils import secure_filename
import requests
import os
from datetime import datetime
from pathlib import Path
import csv

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-change-this-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Create upload folder if it doesn't exist
Path(app.config['UPLOAD_FOLDER']).mkdir(parents=True, exist_ok=True)

# API endpoint (change this to your deployed FastAPI URL when on Render)
API_URL = os.getenv('API_URL', 'http://localhost:8000')
APP_URL = os.getenv('APP_URL', 'http://localhost:5000')

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Local CSV file for storing tweets
CSV_FILE = 'tweets.csv'

# Initialize CSV file if it doesn't exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'timestamp', 'text', 'image_path', 'app_link', 'username'])

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_next_id():
    """Get the next available tweet ID"""
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            if not rows:
                return 1
            return int(rows[-1]['id']) + 1
    except:
        return 1

def save_tweet_to_csv(text, image_path, username):
    """Save tweet to local CSV file"""
    tweet_id = get_next_id()
    timestamp = datetime.now().isoformat()
    app_link = APP_URL
    
    with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([tweet_id, timestamp, text, image_path, app_link, username])
    
    return tweet_id, timestamp

def get_tweets_from_csv():
    """Read tweets from local CSV file"""
    tweets = []
    try:
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            tweets = list(reader)
    except:
        pass
    return tweets

@app.route('/')
def index():
    """Main page with tweet feed"""
    if 'token' not in session:
        return redirect(url_for('login'))
    
    # Get tweets from local CSV
    tweets = get_tweets_from_csv()
    tweets.reverse()  # Show newest first
    
    # Also try to sync with FastAPI backend
    try:
        headers = {'Authorization': f'Bearer {session["token"]}'}
        response = requests.get(f'{API_URL}/tweets', headers=headers, timeout=5)
        if response.status_code == 200:
            # Backend is available, could merge data here if needed
            pass
    except:
        # Backend not available, continue with local CSV
        pass
    
    return render_template('index.html', tweets=tweets, username=session.get('username', 'User'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'GET':
        return render_template('login.html')
    
    username = request.form.get('username')
    password = request.form.get('password')
    
    try:
        # Try to authenticate with FastAPI backend
        response = requests.post(
            f'{API_URL}/token',
            data={'username': username, 'password': password},
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            session['token'] = data.get('token')
            session['username'] = data.get('username')
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error='Invalid credentials')
    except:
        # If backend is not available, use simple local auth
        # For demo purposes only - in production, always use proper auth
        if username and password:
            session['token'] = 'demo-token'
            session['username'] = username
            return redirect(url_for('index'))
        return render_template('login.html', error='Login failed')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/post', methods=['POST'])
def post_tweet():
    """Handle new tweet submission"""
    if 'token' not in session:
        return jsonify({'success': False, 'error': 'Not authenticated'}), 401
    
    try:
        text = request.form.get('text', '').strip()
        image_path = ''
        
        # Handle image upload
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to filename to avoid conflicts
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{timestamp}_{filename}"
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                image_path = f'/static/uploads/{filename}'
        
        # Save to local CSV
        tweet_id, timestamp = save_tweet_to_csv(text, image_path, session.get('username', 'User'))
        
        # Try to sync with FastAPI backend (optional)
        # Note: The FastAPI backend expects tweets.csv to be updated
        # which we're already doing above
        
        return jsonify({
            'success': True, 
            'message': 'Tweet posted successfully!',
            'tweet_id': tweet_id,
            'timestamp': timestamp
        })
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
