# Online Retail Recommendation System

An intelligent recommendation system that provides personalized product suggestions using collaborative filtering, content-based filtering, and hybrid approaches.

## Features

- **Collaborative Filtering**: User-based and item-based recommendations
- **Content-Based Filtering**: Recommendations based on product attributes and categories
- **Hybrid Approach**: Combines multiple algorithms for improved accuracy
- **Personalization**: Based on browsing history, purchases, ratings, and interests
- **Real-time API**: Flask backend with REST endpoints
- **Interactive UI**: React-based frontend for user interactions

## Project Structure

```
online-retail-recommendation-system/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── models/
│   │   ├── collaborative_filtering.py
│   │   ├── content_based.py
│   │   ├── hybrid_model.py
│   │   └── recommendation_engine.py
│   ├── data/
│   │   ├── preprocessing.py
│   │   ├── loader.py
│   │   └── datasets/
│   ├── routes/
│   │   ├── api.py
│   │   ├── users.py
│   │   ├── products.py
│   │   └── recommendations.py
│   ├── database/
│   │   ├── db_config.py
│   │   ├── models.py
│   │   └── schema.sql
│   └── utils/
│       ├── helpers.py
│       └── validators.py
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── Home.js
│   │   │   ├── ProductCard.js
│   │   │   ├── RecommendationList.js
│   │   │   ├── UserProfile.js
│   │   │   └── SearchBar.js
│   │   ├── pages/
│   │   │   ├── ProductDetails.js
│   │   │   ├── UserDashboard.js
│   │   │   └── Recommendations.js
│   │   ├── styles/
│   │   │   ├── App.css
│   │   │   └── components.css
│   │   ├── api/
│   │   │   └── client.js
│   │   ├── App.js
│   │   └── index.js
│   ├── package.json
│   └── .env
├── docs/
│   ├── ARCHITECTURE.md
│   ├── API_DOCUMENTATION.md
│   ├── DATABASE_SCHEMA.md
│   └── SETUP_GUIDE.md
├── tests/
│   ├── test_models.py
│   ├── test_api.py
│   └── test_preprocessing.py
├── .gitignore
├── .env.example
└── docker-compose.yml
```

## Technology Stack

### Frontend
- HTML, CSS, JavaScript
- React.js
- Axios (API client)

### Backend
- Python 3.8+
- Flask
- SQLAlchemy (ORM)

### Machine Learning
- Scikit-learn
- Pandas
- NumPy
- TensorFlow (optional for deep learning)

### Database
- MySQL / MongoDB
- SQLite (for development)

## Installation & Setup

### Backend Setup

1. Clone the repository
```bash
git clone https://github.com/codered333/online-retail-recommendation-system.git
cd online-retail-recommendation-system
```

2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
cd backend
pip install -r requirements.txt
```

4. Configure database
```bash
cp .env.example .env
# Edit .env with your database credentials
```

5. Run migrations
```bash
python app.py
```

### Frontend Setup

1. Navigate to frontend directory
```bash
cd frontend
```

2. Install dependencies
```bash
npm install
```

3. Configure API endpoint
```bash
cp .env .env.local
# Update REACT_APP_API_URL if needed
```

4. Start development server
```bash
npm start
```

## API Endpoints

- `GET /api/recommendations/<user_id>` - Get personalized recommendations
- `GET /api/products/<product_id>` - Get product details
- `POST /api/users/register` - Register new user
- `POST /api/ratings` - Submit product rating
- `GET /api/browsing-history/<user_id>` - Get user browsing history

## Machine Learning Models

### Collaborative Filtering
- User-based: Finds similar users and recommends their purchases
- Item-based: Recommends similar products based on user interactions

### Content-Based Filtering
- Analyzes product features and user preferences
- Recommends products similar to user's previous purchases

### Hybrid Approach
- Combines collaborative and content-based filtering
- Weights recommendations based on confidence scores

## Data Preparation

Supported datasets:
- Amazon Product Dataset
- Online Retail Dataset (UCI ML Repository)
- Custom retail data

Data should contain:
- User profiles
- Product catalog
- Ratings/Reviews
- Purchase transactions
- Browsing behavior

## Testing

```bash
# Run backend tests
cd backend
pytest tests/

# Run frontend tests
cd frontend
npm test
```

## Performance Optimization

- Caching frequently accessed recommendations
- Database indexing on user_id and product_id
- Batch processing for model training
- API rate limiting and pagination

## Contributing

1. Create a feature branch
2. Make your changes
3. Submit a pull request

## License

MIT License

## Contact

For questions or support, please open an issue on GitHub.
