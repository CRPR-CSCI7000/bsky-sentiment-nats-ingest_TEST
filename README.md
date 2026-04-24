# NATS Firehose Ingest

A Python microservice for ingesting Bluesky firehose posts into NATS JetStream for downstream processing.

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

- Real-time ATProto post ingestion
- NATS JetStream publishing with cursor persistence
- Author quality-gating (DID validation + optional DID blocklist)
- Reasoned filtering decisions for drop diagnostics
- Prometheus metrics and health endpoints

## Configuration

### NATS Settings

- `NATS_URL` (default: `nats://nats.nats.svc.cluster.local:4222`)
- `NATS_STREAM` (default: `bluesky-posts`)
- `NATS_SUBJECT` (default: `bluesky.posts`)
- `NATS_KV_BUCKET` (default: `firehose-state`)

### Filtering Settings

- `ENABLE_TEXT_FILTERING` (default: `true`)
- `MIN_TEXT_LENGTH` (default: `10`)
- `MAX_TEXT_LENGTH` (default: `1000`)
- `ENABLE_AUTHOR_DID_VALIDATION` (default: `true`)
- `AUTHOR_DID_BLOCKLIST` (default: empty CSV)

### Monitoring Settings

- `HEALTH_CHECK_PORT` (default: `8080`)
- `LOG_LEVEL` (default: `INFO`)
- `LOG_FORMAT` (default: `json`)

## Author Quality-Gating

Author quality-gating is enabled by default:

- Posts are rejected if author DID is missing.
- Posts are rejected if author DID does not match DID format.
- Posts are rejected if author DID appears in `AUTHOR_DID_BLOCKLIST`.

Filtering decisions are recorded with reason labels (`author_missing`, `invalid_author_did`, `author_blocklisted`, `too_short`, `too_long`, etc.).

## Published Payload Schema

The raw post payload now publishes the author identifier under `author_did`.

```json
{
  "uri": "at://did:plc:example/app.bsky.feed.post/3k...",
  "cid": "bafyre...",
  "author_did": "did:plc:example",
  "text": "post body",
  "created_at": "2026-04-23T20:12:00.000Z"
}
```

## Health and Metrics

- `GET /health`
- `GET /ready`
- `GET /metrics`

Key metrics include:

- `nats_firehose_posts_accepted_total`
- `nats_firehose_posts_filtered_total{reason=...}`
- `nats_firehose_posts_published_total`

## License

This project is part of a class assignment for datacenter computing.
