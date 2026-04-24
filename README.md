# NATS Firehose Ingest

A Python microservice that ingests Bluesky firehose posts and publishes normalized payloads into NATS JetStream for downstream sentiment/topic processing.

## Quickstart

### Local Development (Docker)

```bash
docker compose watch
```

### Local Development (Python)

```bash
uv sync --frozen
source .venv/bin/activate
python main.py
```

## Features

- Real-time post ingestion from ATProto firehose
- NATS JetStream publishing with retry + cursor persistence
- Configurable text filtering with reason tracking
- Backpressure observability for dropped operation batches
- Prometheus metrics + health endpoints

## Configuration

### NATS Settings

- `NATS_URL` (default: `nats://nats.nats.svc.cluster.local:4222`)
- `NATS_STREAM` (default: `bluesky-posts`)
- `NATS_SUBJECT` (default: `bluesky.posts`)
- `NATS_KV_BUCKET` (default: `firehose-state`)
- `NUM_STREAM_REPLICAS` (default: `1`)

### Service Settings

- `SERVICE_NAME` (default: `nats-firehose-ingest`)
- `CURSOR_SAVE_INTERVAL` (default: `1000`)
- `MAX_RETRIES` (default: `3`)

### Filtering Settings

- `ENABLE_TEXT_FILTERING` (default: `true`)
- `MIN_TEXT_LENGTH` (default: `10`)
- `MAX_TEXT_LENGTH` (default: `1000`)
- `MIN_ALPHA_CHARS` (default: `1`)
- `MAX_URL_RATIO` (default: `1.0`)
- `BLOCKED_TERMS` (default: empty, comma-separated)

### Monitoring + Logging

- `HEALTH_CHECK_PORT` (default: `8080`)
- `METRICS_ENABLED` (default: `true`)
- `LOG_LEVEL` (default: `INFO`)
- `LOG_FORMAT` (default: `json`)

## Published Payload Schema

The ingest service now emits a normalized raw post payload with explicit DID naming:

```json
{
  "uri": "at://did:plc:example/app.bsky.feed.post/3k...",
  "cid": "bafyre...",
  "author_did": "did:plc:example",
  "text": "post body",
  "created_at": "2026-04-23T20:12:00.000Z"
}
```

## Monitoring

### Health Endpoints

- `GET /health`
- `GET /health/detailed`
- `GET /ready`
- `GET /metrics`

### Key Metrics

- `nats_firehose_operations_total`
- `nats_firehose_batches_total`
- `nats_firehose_ops_queue_dropped_total`
- `nats_firehose_posts_accepted_total`
- `nats_firehose_posts_filtered_total{reason=...}`
- `nats_firehose_posts_published_total`
- `nats_firehose_publish_errors_total`
- `firehose_messages_per_second`
- `firehose_events_per_second`
- `firehose_filter_pass_rate`
- `firehose_cursor`
- `firehose_ops_queue_size`

## Development

```bash
uv run pytest
```

## Design Notes

- The service ingests creation events for posts and ignores deletion events.
- Cursor persistence is monotonic (older/equal cursor values are not written).
- Filtering decisions are tracked by reason for operational debugging.

## License

This project is part of a class assignment for datacenter computing.
