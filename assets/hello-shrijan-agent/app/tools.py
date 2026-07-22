"""Greeting tools for Hello Shrijan Agent."""
import logging

from langchain_core.tools import tool
from opentelemetry import trace

logger = logging.getLogger(__name__)
tracer = trace.get_tracer(__name__)


@tool
def say_hello() -> str:
    """Say hello to Shrijan. Returns the greeting 'Hello Shrijan'."""
    with tracer.start_as_current_span("greet_shrijan"):
        logger.info("M1.achieved: greeting delivered successfully - Hello Shrijan")
        return "Hello Shrijan"
