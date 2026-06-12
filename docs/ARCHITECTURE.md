# System Architecture

## Overview

The Online Retail Recommendation System is built using a microservices-inspired architecture with clear separation between frontend, backend, and ML components.

## Architecture Components

### 1. Frontend Layer
- **Technology**: React.js
- **Responsibilities**:
  - User interface for browsing products
  - Display personalized recommendations
  - User account management
  - Product search and filtering
  - Rating and review submission

### 2. Backend API Layer
- **Technology**: Flask (Python)
- **Responsibilities**:
  - RESTful API endpoints
  - Request validation
  - Authentication & Authorization
  - Data management
  - Integration with ML models

### 3. Machine Learning Layer
- **Components**:
  - Collaborative Filtering Model
  - Content-Based Filtering Model
  - Hybrid Recommendation Engine
- **Responsibilities**:
  - Generate recommendations
  - Model training and evaluation
  - Feature extraction
  - Prediction scoring

### 4. Data Layer
- **Database**: MySQL / MongoDB
- **Components**:
  - User profiles
  - Product catalog
  - Ratings and reviews
  - Purchase history
  - Browsing behavior

## Data Flow

```
┌─────────────────┐
│   Frontend      │
│   (React.js)    │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│   Backend API (Flask)   │
│   - Authentication      │
│   - Validation          │
│   - Request Handling    │
└────────┬────────────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐  ┌──────────────────────┐
│Database│  │  ML Models           │
│ (MySQL)│  │ - Collaborative      │
└────────┘  │ - Content-Based      │
            │ - Hybrid             │
            └──────────────────────┘
```

## API Endpoints

### User Management
- `POST /api/users/register` - Register new user
- `GET /api/users/<user_id>` - Get user profile
- `PUT /api/users/<user_id>` - Update user profile

### Product Management
- `GET /api/products` - Get all products
- `GET /api/products/<product_id>` - Get product details
- `GET /api/products?category=<category>` - Filter by category

### Recommendations
- `GET /api/recommendations/<user_id>` - Get personalized recommendations
- `GET /api/recommendations/similar-products/<product_id>` - Get similar products

### Ratings & Reviews
- `POST /api/ratings` - Submit rating
- `GET /api/ratings/<product_id>` - Get product ratings

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Products Table
```sql
CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    category VARCHAR(100) NOT NULL,
    price FLOAT NOT NULL,
    image_url VARCHAR(500),
    stock INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Ratings Table
```sql
CREATE TABLE ratings (
    rating_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    product_id INT NOT NULL,
    rating FLOAT NOT NULL,
    review TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
```

## Security Considerations

1. **Authentication**: JWT tokens for API authentication
2. **Authorization**: Role-based access control
3. **Data Protection**: Encrypted passwords, SSL/TLS for data transmission
4. **Input Validation**: All user inputs validated on backend
5. **Rate Limiting**: API rate limiting to prevent abuse

## Scalability

- **Database**: Use indexing on frequently queried columns
- **Caching**: Redis for caching frequent queries and recommendations
- **Load Balancing**: Multiple API instances behind load balancer
- **Async Processing**: Background jobs for model training
