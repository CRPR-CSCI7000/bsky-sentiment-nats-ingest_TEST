from fastapi import FastAPI, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from .metrics import firehose_cursor, nats_connected, ops_queue_size


def create_health_api() -> FastAPI:
    app = FastAPI()

    @app.get("/health")
    async def health():
        return {"status": "ok"}

    @app.get("/health/detailed")
    async def health_detailed():
        return {
            "status": "ok",
            "nats_connected": nats_connected._value.get() == 1,
            "queue_size": int(ops_queue_size._value.get()),
            "cursor": int(firehose_cursor._value.get()),
        }

    @app.get("/ready")
    async def ready():
        return {"ready": nats_connected._value.get() == 1}

    @app.get("/metrics")
    async def metrics():
        data = generate_latest()
        return Response(content=data, media_type=CONTENT_TYPE_LATEST)

    return app
