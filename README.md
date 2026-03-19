# Print-on-Demand Automation

Autonomous POD engine - monitors Etsy/Amazon trends, generates AI designs, uploads to Printful/Redbubble, promotes with ads.

## Features

- 🤖 **AI Design Generation** - DALL-E/Stable Diffusion
- 📊 **Trend Analysis** - Etsy/Amazon best sellers
- 📦 **Multi-Platform** - Printful + Redbubble
- 📢 **Auto-Promotion** - Facebook/Instagram ads
- 💰 **Profit Tracking** - Sales & revenue dashboard
- 🔄 **Fully Autonomous** - 24/7 operation

## Quick Start

```bash
# Install
pip install -e .

# Run
python -m pod.scheduler
```

## Docker

```bash
cd docker
docker-compose up -d
```

## Architecture

```
Trend Scraper → AI Designer → POD Upload → Ad Promotion → Sales
```

## Configuration

| Variable | Description |
|----------|-------------|
| `OPENAI_API_KEY` | OpenAI for DALL-E |
| `PRINTFUL_KEY` | Printful API |
| `REDBUBBLE_KEY` | Redbubble API |
| `FACEBOOK_TOKEN` | Facebook Ads |

## License

MIT
