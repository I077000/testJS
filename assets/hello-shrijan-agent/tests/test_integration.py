"""Integration test for Hello Shrijan Agent end-to-end flow."""
import sys
import os
import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

from agent import SampleAgent
from tools import say_hello


def test_agent_invoke_with_greeting(mocker):
    """Integration test: agent responds with Hello Shrijan when greeted."""
    # Mock ChatLiteLLM to avoid real AI Core calls
    mock_llm = MagicMock()
    mock_response = MagicMock()
    mock_response.content = "Hello Shrijan"

    # Mock create_agent to return a graph that returns our mock response
    mock_graph = AsyncMock()
    mock_graph.ainvoke.return_value = {"messages": [mock_response]}

    mocker.patch("agent.ChatLiteLLM", return_value=mock_llm)
    mocker.patch("agent.create_agent", return_value=mock_graph)

    agent = SampleAgent()

    result = asyncio.run(
        agent.invoke("Say hello to Shrijan", "test-ctx-1", tools=[say_hello])
    )

    assert result.status == "completed"
    assert "Hello Shrijan" in result.message


def test_say_hello_tool_directly():
    """Direct tool call test: say_hello returns 'Hello Shrijan'."""
    result = say_hello.invoke({})
    assert result == "Hello Shrijan"
