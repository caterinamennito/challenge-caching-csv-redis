import os
import sys
import redis
import json
from typing import Dict, Any, Optional
from datetime import timedelta


class Cache:
    def __init__(
        self,
        redis_host: Optional[str] = None,
        redis_port: Optional[int] = None,
        redis_db: int = 0,
    ):
        """Establish connection with Redis."""

        # Use environment variables for Docker Compose compatibility
        redis_host = redis_host or os.getenv("REDIS_HOST", "localhost")
        redis_port = redis_port or int(os.getenv("REDIS_PORT", "6379"))
        redis_db = redis_db or int(os.getenv("REDIS_DB", "0"))

        try:
            client = redis.Redis(
                host=redis_host,
                port=redis_port,
                db=redis_db,
                decode_responses=False,
                socket_connect_timeout=5,
                socket_timeout=5,
                retry_on_timeout=True,
            )
            # Verify that Redis is responding
            ping = client.ping()
            if ping is True:
                self.client = client
                print(f"✅ Connected to Redis at {redis_host}:{redis_port}")
            else:
                print("Connection established but Redis not responding to ping!")
        # Log error and stop the process if not responding
        except redis.ConnectionError as ex:
            print(f"Redis Connection Error: {ex}")
            print(f"Tried connecting to: {redis_host}:{redis_port}")
            # Stop code execution
            sys.exit(1)

    def save_data_to_cache(
        self, key: str, value: Dict[str, Any], exp_in_min: int = 30
    ) -> None:
        """
        Save data to redis.

        :param key: the key used to store the data in Redis.
        :param value: the value associated to the key to save in Redis.
        :param exp_in_min: The number of minutes before expiration of the cached data in Redis.
        """
        # Convert the dict to string to be able to store it on Redis
        str_value = json.dumps(value)

        # Store data in cache with the defined key
        self.client.setex(
            key,
            timedelta(minutes=exp_in_min),
            value=str_value,
        )

    def get_data_from_cache(self, key: str) -> Dict[str, Any] | None:
        """
        Get data from redis.

        :param key: the key used to store the data in Redis.
        :return data: A dictionary with the data cached if found, None if nothing found with the key.
        """
        # Try to get the data from cache
        data = self.client.get(key)

        # Return None if the key doesn't exist (so the data is not in cache yet)
        if data is None:
            print(f"Cache miss for key: {key}")
            return None

        # Load data from string to dict
        data_dict = json.loads(data)

        # Return the cached data
        return data_dict
