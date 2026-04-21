from rq import Worker, Queue, Connection
from redis import Redis
import os

redis_conn = Redis(
    host=os.getenv("REDIS_HOST"),
    port=6379,
    password=os.getenv("REDIS_PASSWORD")
)

with Connection(redis_conn):
    worker = Worker([Queue()])
    worker.work()
