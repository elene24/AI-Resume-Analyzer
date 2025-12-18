import sys
from pathlib import Path

# 👇 THIS MUST BE FIRST
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.telemetry import logger
from ai.agent import chat_with_agent
import time


def process_query(query):
    result = chat_with_agent(query)
    return result.get("response", str(result))


def handle_query(query):
    start = time.time()
    try:
        response = process_query(query)
        logger.info({
            "query": query,
            "latency_sec": time.time() - start,
            "status": "success"
        })
        return response
    except Exception as e:
        logger.error({
            "query": query,
            "error": str(e)
        })
        raise
