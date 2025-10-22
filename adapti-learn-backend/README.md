# AdaptiLearn Backend

A FastAPI-based backend for the AdaptiLearn application with authentication, learning style analysis, and content management.

## Issues Fixed

The following critical issues were identified and fixed in the authentication system:

1. **Missing import**: Removed undefined `console.log()` call in `auth_controller.py`
2. **Missing database dependency**: Fixed `auth_router.py` to properly inject database dependency for both register and login endpoints
3. **Incorrect function calls**: Updated router endpoints to pass database parameter correctly

## Prerequisites

- Python 3.8+
- MongoDB (running on localhost:27017 by default)
- pip

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

The application uses environment variables for configuration. You can either:

1. Create a `.env` file in the backend directory with:
```
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB=adapti_learn
JWT_SECRET=your-super-secret-jwt-key-change-this-in-production
JWT_ALG=HS256
CLIENT_ORIGINS=http://localhost:5173,http://localhost:3000
```

2. Or the application will use default values (not recommended for production).

## Running the Application

### Option 1: Using the run script
```bash
python run.py
```

### Option 2: Using uvicorn directly
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Authentication
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login user and get access token

### Learning Style Management
- `POST /set_style` - Set user's learning style (requires authentication)
- `GET /get_style` - Get user's learning style (requires authentication)

### Content Management
- `GET /get_content` - Get personalized content based on user's learning style (requires authentication)

### Chatbot
- `POST /chatbot` - Ask questions to the AI chatbot (requires authentication)

### Health Check
- `GET /health` - Check if the API is running

## Testing

Run the test scripts to verify endpoints:
```bash
# Test all endpoints comprehensively
python test_all_endpoints.py

# Or test individual components:
python test_auth.py      # Authentication endpoints
python test_style.py     # Style endpoints (requires authentication)
python test_content.py   # Content endpoints (requires authentication)
```

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Database

The application uses MongoDB with the following collections:
- `users` - User accounts with authentication data
- `learning_styles` - User learning style preferences
- `content` - Educational content organized by style and type

## Security Notes

- Change the `JWT_SECRET` in production
- Use HTTPS in production
- Implement proper password policies
- Add rate limiting for authentication endpoints
