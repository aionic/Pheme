# Blob Storage Timestamp Structure

## Container Organization

### Raw Content Container (`raw-content`)
```
/YYYY/MM/DD/HH/
├── rss/
│   ├── {source-id}-{timestamp}.json
│   └── metadata-{timestamp}.json
├── web/
│   ├── {domain}-{timestamp}.json
│   └── screenshots-{timestamp}/
├── api/
│   ├── {api-name}-{timestamp}.json
│   └── rate-limits-{timestamp}.json
└── github/
    ├── {repo-name}-{timestamp}.json
    └── commits-{timestamp}.json
```

### Processed Content Container (`processed-content`)
```
/YYYY/MM/DD/
├── aggregated-{timestamp}.json
├── deduplicated-{timestamp}.json
├── categorized-{timestamp}.json
└── summaries-{timestamp}.json
```

### Trends Container (`trends-data`)
```
/YYYY/MM/DD/
├── daily-trends-{timestamp}.json
├── weekly-trends-{timestamp}.json
└── monthly-trends-{timestamp}.json

/rolling-30-days/
├── trend-analysis-{timestamp}.json
└── archived-trends-{timestamp}.json
```

## Timestamp Format
- **Standard**: `YYYYMMDD-HHMMSS-fff` (year-month-day-hour-minute-second-milliseconds)
- **UTC Timezone**: All timestamps in UTC
- **Examples**: 
  - `20250826-143052-123` (August 26, 2025, 2:30:52.123 PM UTC)
  - `20250826-020000-000` (Daily batch run start)

## Metadata Structure
Each file includes metadata for tracking:
```json
{
  "timestamp": "2025-08-26T14:30:52.123Z",
  "agent_id": "rss-agent-001",
  "source": "example.com/rss",
  "processing_stage": "raw|processed|analyzed",
  "file_size": 1024,
  "record_count": 15,
  "cost_estimate": 0.05,
  "retention_policy": "30d",
  "checksum": "sha256:abc123..."
}
```

## Retention Policies
- **Raw Content**: 30 days, then archive to cold storage
- **Processed Content**: 90 days, then archive
- **Trends Data**: 1 year, with monthly summarization
- **Archived Trends**: Permanent retention (summarized format)

## Query Patterns
Common blob path queries:
```python
# Today's raw RSS data
f"raw-content/{today.strftime('%Y/%m/%d')}/rss/"

# Last 7 days of processed content
f"processed-content/{date.strftime('%Y/%m/%d')}/"

# Rolling 30-day trends
f"trends-data/rolling-30-days/"
```

## Cost Optimization
- Use **Hot** tier for current day data
- Move to **Cool** tier after 7 days
- Move to **Archive** tier after 30 days
- Compress JSON files before storage
- Implement lifecycle management policies
