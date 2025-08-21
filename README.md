# Flight Data Caching with Redis 🛩️

A high-performance Python application that analyzes airline flight data with intelligent Redis caching to dramatically reduce query response times.

![Python](https://img.shields.io/badge/python-v3.12+-blue.svg)
![Redis](https://img.shields.io/badge/redis-v6.4.0-red.svg)
![Pandas](https://img.shields.io/badge/pandas-v2.3.1-green.svg)

## 🚀 Overview

This application processes large airline datasets (millions of flight records) and computes expensive aggregations (just **average arrival delays per airline** for this exercise) . By implementing Redis caching with configurable TTL (Time-To-Live), subsequent queries are served instantly from cache, providing dramatic performance improvements.

### 🎯 Key Features

- **Lightning Fast Queries**: First query processes raw CSV (~5s), subsequent queries from cache (~0.03s)
- **Smart Caching**: Automatic cache invalidation with configurable TTL (default: 30 minutes)
- **Flexible**: Easy to extend with additional aggregations and data sources

## 📊 Performance Comparison

| Query Type | First Run (CSV) | Cached Run | Speed Improvement |
|------------|----------------|------------|-------------------|
| Average Delay by Airline | ~5.1 seconds | ~0.03 seconds | **170x faster** |
| Cache Hit | ❌ | ✅ | 🚀 |

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.12+
- Redis (Docker recommended)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/caterinamennito/challenge-caching-csv-redis.git
cd challenge-caching-csv-redis
```

### 2. Set up Python Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Start Redis Server


```bash
# Start Redis and application services
docker-compose up -d

# Verify services are running
docker-compose ps
```

## 📂 Project Structure

```
challenge-caching-csv-redis/
│
├── 📄 main.py              # Main application entry point
├── 🗄️ cache.py             # Redis cache management class
├── 📋 requirements.txt     # Python dependencies
├── 📖 README.md           # This file
│
├── � docker-compose.yml   # Docker Compose configuration
├── 🐳 Dockerfile          # Docker image definition
├── 🔧 .env                # Environment configuration
├── 🔧 .dockerignore       # Docker build exclusions
│
├── �📁 data/               # Dataset directory
│   ├── flights.csv        # Main flight data (airline delays)
│   ├── airlines.csv       # Airline reference data
│   └── airports.csv       # Airport reference data
│
├── 📁 assets/             # Screenshots and documentation
└── 🐍 venv/               # Python virtual environment
```

## 🚁 Usage

```bash
# Start all services (Redis + App)
docker-compose up -d

# Run queries through Docker Compose
docker-compose exec app python main.py --airline AA
docker-compose exec app python main.py --airline DL

# View logs
docker-compose logs -f app
docker-compose logs -f redis

# Stop all services
docker-compose down
```


### Example Output

**First Run (Cache Miss):**
```
🔍 Cache miss for compute_average_delay:(), executing function...
Computing average arrival delay for each airline...
Average delays by airline:
  AIRLINE  AVG_ARRIVAL_DELAY
0      AA          11.862396
1      AS           7.448351
2      B6          14.564685
3      DL           9.186523
4      EV          13.120844
✈️ Average arrival delay for AA: 11.86 minutes
⏱️ Time taken: 0:00:05.103454
```

**Second Run (Cache Hit):**
```
🔍 Cache hit for compute_average_delay:()
✈️ Average arrival delay for AA: 11.86 minutes
⏱️ Time taken: 0:00:00.032156
```

## 🔧 Configuration

### Cache Settings

The cache behavior can be configured in `cache.py`:

```python
# Default TTL: 30 minutes
def save_data_to_cache(self, key: str, value: Dict[str, Any], exp_in_min: int = 30)
```

### Redis Connection

Configure Redis connection in `Cache` class:

```python
Cache(redis_host="localhost", redis_port=6379, redis_db=0)
```

## 🗂️ Dataset Information

The application processes airline flight data with the following structure:

- **flights.csv**: Main dataset with flight records, delays, airline codes
- **airlines.csv**: Airline reference data (codes and names)  
- **airports.csv**: Airport reference data

### Key Columns Used:
- `AIRLINE`: Airline carrier code (AA, DL, etc.)
- `ARRIVAL_DELAY`: Minutes of arrival delay (negative values = early)
- Processing logic: Negative delays clipped to 0, null values filled with 0

## 🏗️ Architecture

### Core Components

1. **DataProcessor Class**: Main data processing logic
2. **Cache Class**: Redis connection and caching operations  
3. **@cache_data Decorator**: Automatic caching for expensive functions

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👩‍💻 Author

**Caterina Mennito** - [GitHub](https://github.com/caterinamennito)

