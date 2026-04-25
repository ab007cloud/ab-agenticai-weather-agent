import subprocess
import json

class MCPClient:
    def __init__(self):
        self.proc = subprocess.Popen(
            ["python", "../mcp-server/server.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True
        )
        self.request_id = 1

        # ✅ initialize connection
        self.initialize()

    def send(self, payload):
        self.proc.stdin.write(json.dumps(payload) + "\n")
        self.proc.stdin.flush()
        return json.loads(self.proc.stdout.readline())

    def initialize(self):
        # Step 1: initialize
        init_request = {
            "jsonrpc": "2.0",
            "id": self.request_id,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {
                    "name": "weather-agent",
                    "version": "1.0"
                }
            }
        }

        self.request_id += 1
        self.send(init_request)

        # Step 2: initialized (notification)
        initialized_notification = {
            "jsonrpc": "2.0",
            "method": "notifications/initialized"
        }

        self.proc.stdin.write(json.dumps(initialized_notification) + "\n")
        self.proc.stdin.flush()

    def call_tool(self, name, arguments):
        request = {
            "jsonrpc": "2.0",
            "id": self.request_id,
            "method": "tools/call",
            "params": {
                "name": name,
                "arguments": arguments
            }
        }

        self.request_id += 1

        return self.send(request)