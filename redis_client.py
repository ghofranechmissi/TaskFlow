import redis

# Connect to Redis running in Docker
r = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# Test connection

try:
    r.ping()
    print("Successfully connected to Redis!")
except redis.ConnectionError:
    print("Redis connection failed!")
