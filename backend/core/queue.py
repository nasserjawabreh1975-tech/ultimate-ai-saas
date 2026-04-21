import os
from redis import Redis
from rq import Queue

redis_conn = Redis(
    host=os.getenv("REDIS_HOST"),
    port=6379,
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True
)

q = Queue(connection=redis_conn)
