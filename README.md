# AI Observability Dashboard

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge" alt="Python">
  <img src="https://img.shields.io/badge/Flask-3.0+-green?style=for-the-badge" alt="Flask">
  <img src="https://img.shields.io/badge/Metrics-Latency%20%7C%20Cost%20%7C%20Quality-orange?style=for-the-badge" alt="Metrics">
  <br>
  <a href="#metrics">Metrics</a> •
  <a href="#installation">Installation</a> •
  <a href="#dashboard">Dashboard</a> •
  <a href="#alerts">Alerts</a>
</div>

---

## 🎯 What is this?

**Comprehensive observability dashboard** for AI/LLM applications with real-time metrics, cost tracking, and quality monitoring.

## 📊 Metrics Tracked

### ⏱️ Latency

| Percentile | Target | Current |
|------------|--------|---------|
| p50 | < 1s | 1.2s ✅ |
| p95 | < 3s | 2.5s ✅ |
| p99 | < 5s | 4.1s ✅ |

### 💰 Cost

| Metric | Value | Alert |
|--------|-------|-------|
| Daily Cost | $12.50 | ⚠️ > $20 |
| Per Request | $0.002 | ✅ Normal |
| Monthly Estimate | $375 | ✅ Budget |

### 🎯 Quality

| Metric | Target | Current |
|--------|--------|---------|
| Accuracy | > 90% | 94% ✅ |
| Hallucination Rate | < 5% | 3% ✅ |
| User Satisfaction | > 4.0 | 4.2/5 ✅ |

### 📉 Drift Detection

| Type | Threshold | Current |
|------|-----------|---------|
| Embedding Drift | < 0.05 | 0.02 ✅ |
| Token Distribution | < 0.10 | 0.05 ✅ |

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│              AI Observability Dashboard             │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐         │
│  │ Latency  │  │   Cost   │  │  Quality │         │
│  │ Monitor  │  │  Tracker │  │  Monitor │         │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘         │
│       │             │             │                │
│       └─────────────┼─────────────┘                │
│                     │                              │
│              ┌──────▼──────┐                       │
│              │  Alert      │                       │
│              │  Engine     │                       │
│              └──────┬──────┘                       │
│                     │                              │
│       ┌─────────────┼─────────────┐               │
│       │             │             │               │
│       ▼             ▼             ▼               │
│  ┌────────┐  ┌────────┐  ┌────────┐              │
│  │ Slack  │  │ Email  │  │ Pager  │              │
│  │ Alert  │  │ Alert  │  │ Duty   │              │
│  └────────┘  └────────┘  └────────┘              │
│                                                   │
└───────────────────────────────────────────────────┘
```

## 🚀 Installation

```bash
pip install -r requirements.txt
python app.py
```

Access dashboard at: http://localhost:3000

## 📈 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/metrics` | GET | Current metrics snapshot |
| `/logs` | GET | Recent application logs |
| `/alerts` | GET | Active alerts |
| `/health` | GET | Health check |

## 🔔 Alert Configuration

```python
# alerts.py
ALERT_THRESHOLDS = {
    'latency_p95': 3.0,  # seconds
    'daily_cost': 20.0,  # USD
    'accuracy': 0.90,    # percentage
    'hallucination_rate': 0.05  # percentage
}
```

## 📊 Sample Metrics Response

```json
{
  "latency": {
    "p50": 1.2,
    "p95": 2.5,
    "p99": 4.1
  },
  "cost": {
    "daily": 12.50,
    "per_request": 0.002
  },
  "quality": {
    "accuracy": 0.94,
    "hallucination_rate": 0.03
  },
  "drift": {
    "embedding_drift": 0.02,
    "token_distribution_change": 0.05
  }
}
```

---

<div align="center">
  <strong>Built by Felipe Bianchi</strong> •
  <a href="https://github.com/fell369srv-source">GitHub</a> •
  <a href="mailto:felipecesarbianchi@gmail.com">Email</a>
</div>
