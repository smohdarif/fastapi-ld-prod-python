import multiprocessing

bind = "0.0.0.0:8000"
workers = max(2, multiprocessing.cpu_count() // 2)
worker_class = "uvicorn.workers.UvicornWorker"
accesslog = "-"   # stdout
errorlog = "-"    # stderr
loglevel = "info"
timeout = 30
graceful_timeout = 30
preload_app = True
