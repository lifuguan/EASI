#!/bin/bash

# QA Visualization System - Quick Start Script

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
CONDA_ENV_PATH="/mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/envs/sft"
HOST="${1:-0.0.0.0}"
PORT="${2:-5001}"
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║     QA Dataset Visualization System - Quick Start          ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"

# Check if conda environment exists
if [ ! -d "$CONDA_ENV_PATH" ]; then
    echo -e "${RED}✗ Conda environment not found at: $CONDA_ENV_PATH${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Conda environment found${NC}"

# Install dependencies
echo -e "\n${YELLOW}Installing dependencies...${NC}"
conda run -p "$CONDA_ENV_PATH" pip install -q Flask Flask-CORS Pillow requests 2>/dev/null || true
echo -e "${GREEN}✓ Dependencies installed${NC}"

# Start server
echo -e "\n${YELLOW}Starting server...${NC}"
echo -e "${BLUE}Host: $HOST${NC}"
echo -e "${BLUE}Port: $PORT${NC}"
echo -e "${BLUE}Conda environment: $CONDA_ENV_PATH${NC}"

cd "$SCRIPT_DIR"

echo -e "\n${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║  Server is starting...                                     ║${NC}"
echo -e "${GREEN}║                                                            ║${NC}"
echo -e "${GREEN}║  Web Interface: http://localhost:$PORT                      ║${NC}"
echo -e "${GREEN}║                                                            ║${NC}"
echo -e "${GREEN}║  Press Ctrl+C to stop the server                          ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Run the server
conda run -p "$CONDA_ENV_PATH" python run.py --host "$HOST" --port "$PORT"
