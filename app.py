from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'cinebooker_secret_key'

# --- Phase 1: In-Memory Storage (replace with AWS later) ---
users = []
bookings = []
booking_counter = 1

# Mock movie data (replace with DynamoDB scan later)
MOVIES = [
    {"Title": "Inception", "Genre": "Sci-Fi", "Language": "English",
     "PosterURL": "https://via.placeholder.com/300x400"},
    {"Title": "Interstellar", "Genre": "Drama", "Language": "English",
     "PosterURL": "https://via.placeholder.com/300x400"},
    {"Title": "The Dark Knight", "Genre": "Action", "Language": "English",
     "PosterURL": "https://via.placeholder.com/300x400"},
]

@app.route('/')
def index():
    return render_template('index.html', movies=MOVIES)  # local data, no AWS

@app.route('/book', methods=['POST'])
def book_ticket():
    global booking_counter
    data = request.json
    movie_name = data.get('movie_name')
    seats = data.get('seats', [])

    booking = {
        'booking_id': booking_counter,
        'movie': movie_name,
        'seats': seats,
        'booking_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    bookings.append(booking)
    booking_counter += 1

    print(f"🎟️ Booking Added: {booking}")
    print(f"📦 All Bookings: {bookings}")

    return jsonify({"status": "success", "message": "Booking confirmed!"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)