from prometheus_client import Counter

REQUESTS = Counter('requests_total', 'Total API Requests')
TASKS = Counter('tasks_total', 'Total Tasks Created')
ERRORS = Counter('errors_total', 'Errors')
