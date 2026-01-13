# Late Show API

A Flask API for managing episodes, guests, and their appearances on the Late Show.

## Project Overview

This API allows you to:
- View all episodes and their details
- View all guests and their information
- Manage guest appearances on episodes with ratings
- Validate appearance ratings (1-5 scale)

## Database Models

The API uses three main models with the following relationships:

- **Episode**: Represents a Late Show episode with a date and episode number
- **Guest**: Represents a guest with their name and occupation
- **Appearance**: Represents a guest's appearance on an episode with a rating

An Episode has many Guests through Appearances, and a Guest has many Episodes through Appearances.

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Late-show
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

5. **Seed the database**
   ```bash
   python seed.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

The API will be available at `http://localhost:5000`

## API Endpoints

### GET /episodes
Returns a list of all episodes.

**Response:**
```json
[
  {
    "id": 1,
    "date": "1/11/99",
    "number": 1
  },
  {
    "id": 2,
    "date": "1/12/99",
    "number": 2
  }
]
```

### GET /episodes/:id
Returns details of a specific episode including all guest appearances.

**Response (Success):**
```json
{
  "id": 1,
  "date": "1/11/99",
  "number": 1,
  "appearances": [
    {
      "episode_id": 1,
      "guest": {
        "id": 1,
        "name": "Michael J. Fox",
        "occupation": "actor"
      },
      "guest_id": 1,
      "id": 1,
      "rating": 4
    }
  ]
}
```

**Response (Not Found):**
```json
{
  "error": "Episode not found"
}
```
Status Code: `404`

### GET /guests
Returns a list of all guests.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Michael J. Fox",
    "occupation": "actor"
  },
  {
    "id": 2,
    "name": "Sandra Bernhard",
    "occupation": "Comedian"
  },
  {
    "id": 3,
    "name": "Tracey Ullman",
    "occupation": "television actress"
  }
]
```

### POST /appearances
Creates a new appearance record for a guest on an episode.

**Request Body:**
```json
{
  "rating": 5,
  "episode_id": 2,
  "guest_id": 3
}
```

**Response (Success):**
```json
{
  "id": 162,
  "rating": 5,
  "guest_id": 3,
  "episode_id": 2,
  "episode": {
    "date": "1/12/99",
    "id": 2,
    "number": 2
  },
  "guest": {
    "id": 3,
    "name": "Tracey Ullman",
    "occupation": "television actress"
  }
}
```
Status Code: `201`

**Response (Validation Error):**
```json
{
  "errors": ["Rating must be between 1 and 5"]
}
```
Status Code: `400`

## Validations

- **Appearance Rating**: Must be an integer between 1 and 5 (inclusive)
- Required fields: `rating`, `episode_id`, `guest_id`
- Episode and Guest must exist in the database

## Testing with Postman

1. Open Postman
2. Click on "Import" button
3. Select "Upload Files" and choose `challenge-4-lateshow.postman_collection.json`
4. Run the requests to test all endpoints

## Project Structure

```
Late-show/
├── app.py              # Main Flask application and routes
├── models.py           # Database models
├── seed.py             # Database seeding script
├── requirements.txt    # Python dependencies
├── late_show.db        # SQLite database (generated)
├── migrations/         # Database migrations (generated)
└── README.md           # This file
```

## Technologies Used

- **Flask**: Web framework
- **SQLAlchemy**: ORM for database operations
- **Flask-Migrate**: Database migration management
- **SQLite**: Database

## Author

Created as a student project for the Late Show API challenge.

## License

This project is private and for educational purposes only.
