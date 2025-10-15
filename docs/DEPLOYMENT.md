# Aura Arbitrage System - Deployment Guide

## Prerequisites

1. Node.js 18+ and npm
2. Python 3.10+
3. Git

## Installation

```bash
git clone https://github.com/r3d3v1l/aura-arbitrage-system.git
cd aura-arbitrage-system
npm install
pip install -r requirements.txt
```

## Configuration

1. Copy environment template:
```bash
cp .env.example .env
```

2. Edit `.env` with your configuration:
- Add your private key
- Configure RPC endpoints
- Set trading parameters

## Deployment

### Testnet Deployment
```bash
npm run deploy:testnet
```

### Mainnet Deployment
```bash
npm run deploy:mainnet
```

## Running the System

### Start the Trading Bot
```bash
python3 src/aura_enhanced.py
```

### Start the Dashboard
```bash
python3 dashboard/dashboard.py
```

Access dashboard at: http://localhost:5000

## Security Notes

- Never commit private keys to version control
- Use testnet for initial testing
- Monitor gas prices and set appropriate limits
- Implement proper error handling and logging
