import redis
from app.config import settings

redis-client = redis.Redis.from_url(settings.redis_url,decode_responses=True)