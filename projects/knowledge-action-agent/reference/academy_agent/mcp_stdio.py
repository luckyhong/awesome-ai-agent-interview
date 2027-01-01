"""Optional MCP 1.x stdio adapter; trust only the local launch configuration."""
import argparse
import asyncio
from datetime import timedelta
import json
from pathlib import Path
import sys
import tempfile

from .authorization import Actor
from .interop import ReadBoundary, SCHEMA, TOOL_NAMES
from .storage import Store


async def serve(db, identity):
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import Tool, CallToolResult, TextContent
    boundary = ReadBoundary(db, Actor(identity))
    server = Server("academy-read-only")

    @server.list_tools()
    async def list_tools():
        return [Tool(name=name, description="Read synthetic academy evidence", inputSchema=SCHEMA)
                for name in sorted(TOOL_NAMES)]

    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        # Validate at our application boundary, including unexpected fields;
        # do not pass untrusted schema error text or private exceptions back.
        result = boundary.call(name, arguments)
        return CallToolResult(isError=result["status"] != "ok",
                              structuredContent=result,
                              content=[TextContent(type="text", text=json.dumps(result, ensure_ascii=False))])

    async with stdio_server() as (reader, writer):
        await server.run(reader, writer, server.create_initialization_options())


async def probe(db):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    # The client chooses a fixed trusted server command and actor, not a model.
    params = StdioServerParameters(command=sys.executable,
                                   args=["-m", "academy_agent.mcp_stdio", "serve",
                                         "--db", str(db), "--identity", "bob"])
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer, read_timeout_seconds=timedelta(seconds=10)) as session:
            initialized = await session.initialize()
            tools = (await session.list_tools()).tools
            if {t.name for t in tools} != TOOL_NAMES or any(t.inputSchema != SCHEMA for t in tools):
                raise RuntimeError("tool contract drift")
            for name, args, error in (
                ("get_rule", {"course": "A"}, None),
                ("get_progress", {"course": "A"}, None),
                ("get_progress", {"course": "B"}, "denied"),
                ("get_progress", {"course": "A", "identity": "alice"}, "invalid_arguments"),
                ("save_report", {"course": "A"}, "unknown_tool"),
            ):
                response = await session.call_tool(name, args)
                data = response.structuredContent
                if not data or data["error_code"] != error or bool(response.isError) != (error is not None):
                    raise RuntimeError("MCP behavior mismatch")
                if error is None and name == "get_progress" and data["data"]["completed"] != 6:
                    raise RuntimeError("wrong subject")
            with Store(db) as store:
                store.db.execute("DELETE FROM grants WHERE owner='bob' AND course='A'")
            revoked = await session.call_tool("get_progress", {"course": "A"})
            if not revoked.isError or revoked.structuredContent["error_code"] != "denied":
                raise RuntimeError("revocation did not take effect")
        # Leaving this context closes the pipe and cleans up the subprocess.
    # Open a fresh real process after closing the first connection. The
    # persisted grant remains revoked; transport reconnect must not grant access.
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer, read_timeout_seconds=timedelta(seconds=10)) as session:
            await session.initialize()
            result=await session.call_tool("get_progress", {"course":"A"})
            if not result.isError or result.structuredContent["error_code"]!="denied":
                raise RuntimeError("reconnect restored revoked access")
    with Store(db) as store:
        if store.counts() != (0, 0, 0):
            raise RuntimeError("unexpected write")
    return {"protocol": initialized.protocolVersion, "checks": 7, "mode": "actual_local_stdio",
            "closed": True, "live_model": "not_run"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    s = sub.add_parser("serve")
    s.add_argument("--db", required=True)
    s.add_argument("--identity", choices=["alice", "bob"], required=True)
    sub.add_parser("probe", help="use an isolated temporary fixture DB")
    a = p.parse_args()
    if a.command == "serve":
        # The DB is initialized by the trusted operator before launching MCP.
        if not Path(a.db).is_file():
            p.error("initialize a local fixture database first")
        asyncio.run(serve(a.db, a.identity))
    else:
        with tempfile.TemporaryDirectory(prefix="academy mcp ") as tmp:
            db = Path(tmp) / "probe.sqlite3"
            with Store(db) as store:
                store.initialize()
            print(json.dumps(asyncio.run(probe(db))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
