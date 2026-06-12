# Setup Guide - Online Retail Recommendation System

## Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- MySQL 5.7 or higher (or MongoDB)
- Git

## Backend Setup

### 1. Clone Repository
```bash
git clone https://github.com/codered333/online-retail-recommendation-system.git
cd online-retail-recommendation-system
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure Database

#### MySQL Setup
```bash
# Create database
mysql -u root -p
```

```sql
CREATE DATABASE retail_recommendation;
USE retail_recommendation;
```

#### Environment Configuration
```bash
cp .env.example .env
```

Edit `.env` with your database credentials:
```
DB_TYPE=mysql
DB_HOST=localhost
DB_PORT=3306
DB_USERNAME=root
DB_PASSWORD=your_password
DB_NAME=retail_recommendation
```

### 5. Initialize Database
```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### 6. Run Backend Server
```bash
python app.py
```

Server will run on `http://localhost:5000`

## Frontend Setup

### 1. Navigate to Frontend Directory
```bash
cd frontend
```

### 2. Install Dependencies
```bash
npm install
```

### 3. Configure API Endpoint
```bash
echo "REACT_APP_API_URL=http://localhost:5000/api" > .env
```

### 4. Start Development Server
```bash
npm start
```

Frontend will run on `http://localhost:3000`

## Loading Sample Data

### 1. Prepare Dataset

Place your CSV file in `backend/data/datasets/` directory.

Required columns:
- user_id
- product_id
- rating
- timestamp (optional)

### 2. Load Data via Python

```python
from data.preprocessing import DataPreprocessor
import pandas as pd
from app import create_app, db
from database.models import User, Product, Rating

app = create_app()
with app.app_context():
    # Load and preprocess data
    df = DataPreprocessor.load_dataset('data/datasets/sample_data.csv')
    df = DataPreprocessor.clean_data(df)
    df = DataPreprocessor.filter_by_interactions(df)
    
    # Add to database
    for _, row in df.iterrows():
        rating = Rating(
            user_id=row['user_id'],
            product_id=row['product_id'],
            rating=row['rating']
        )
        db.session.add(rating)
    
    db.session.commit()
    print("Data loaded successfully!")
```

## Testing

### Backend Tests
```bash
cd backend
pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Docker Setup (Optional)

### Build and Run with Docker

```bash
# Build images
docker-compose build

# Start services
docker-compose up
```

Services will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- MySQL: localhost:3306

## Troubleshooting

### Port Already in Use
```bash
# On Linux/macOS
lsof -i :5000
kill -9 <PID>

# On Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Database Connection Error
- Verify MySQL is running
- Check credentials in .env file
- Ensure database exists

### Module Not Found Error
```bash
# Reinstall requirements
pip install --upgrade pip
pip install -r requirements.txt
```

## Next Steps

1. Load sample datasets
2. Train ML models
3. Customize recommendation algorithms
4. Deploy to production
