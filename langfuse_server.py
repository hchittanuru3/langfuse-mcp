import os
from mcp.server.fastmcp import FastMCP
from langfuse import Langfuse
from dotenv import load_dotenv

load_dotenv()

langfuse = Langfuse(
    public_key=os.environ["LANGFUSE_PUBLIC_KEY"],
    secret_key=os.environ["LANGFUSE_SECRET_KEY"],
    host=os.environ.get("LANGFUSE_HOST", "https://cloud.langfuse.com"),
)

mcp = FastMCP("langfuse-mcp")


@mcp.tool()
def langfuse_list_traces(limit: int = 10) -> list:
    """List recent Langfuse traces

    Args:
        limit: Maximum number of traces to return (default: 10)

    Returns:
        List of traces with id, name, timestamp, and metadata
    """
    traces = langfuse.api.trace.list(limit=limit)
    return [
        {
            "id": t.id,
            "name": t.name,
            "timestamp": str(t.timestamp),
            "metadata": t.metadata,
        }
        for t in traces.data
    ]


@mcp.tool()
def langfuse_get_trace(trace_id: str) -> dict:
    """Get a Langfuse trace by ID

    Args:
        trace_id: The unique identifier of the trace

    Returns:
        Trace details including id, name, input, output, metadata, and observations
    """
    trace = langfuse.api.trace.get(trace_id)
    return {
        "id": trace.id,
        "name": trace.name,
        "input": trace.input,
        "output": trace.output,
        "metadata": trace.metadata,
        "session_id": trace.session_id,
        "user_id": trace.user_id,
        "tags": trace.tags,
        "observations": [
            {
                "id": obs.id,
                "name": obs.name,
                "type": obs.type,
                "input": obs.input if hasattr(obs, 'input') else None,
                "output": obs.output if hasattr(obs, 'output') else None,
                "startTime": str(obs.start_time) if hasattr(obs, 'start_time') else None,
                "endTime": str(obs.end_time) if hasattr(obs, 'end_time') else None,
            }
            for obs in (trace.observations or [])
        ],
    }


@mcp.tool()
def langfuse_search_by_session(session_id: str, limit: int = 10) -> list:
    """Search traces by session ID

    Args:
        session_id: The session ID to search for
        limit: Maximum number of traces to return (default: 10)

    Returns:
        List of traces with id, name, timestamp, session_id, and metadata
    """
    traces = langfuse.api.trace.list(
        limit=limit,
        session_id=session_id
    )
    return [
        {
            "id": t.id,
            "name": t.name,
            "timestamp": str(t.timestamp),
            "session_id": t.session_id,
            "metadata": t.metadata,
        }
        for t in traces.data
    ]


if __name__ == "__main__":
    mcp.run()
