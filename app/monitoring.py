import mlflow
from app.config import settings
import time

if settings.mlflow_tracking_uri:
    mlflow.set_tracking_uri(settings.mlflow_tracking_uri)


def log_query_run(question: str, top_k: int, latency: float, answer: str, extra: dict | None = None):
    with mlflow.start_run(nested=False):
        mlflow.log_param('question', question)
        mlflow.log_param('top_k', top_k)
        mlflow.log_metric('latency', latency)
        if extra:
            for k, v in extra.items():
                try:
                    mlflow.log_param(k, str(v))
                except Exception:
                    pass
        # short snapshot
        mlflow.log_text(answer, 'answer.txt')
