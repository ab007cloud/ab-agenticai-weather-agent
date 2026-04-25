from unittest import result

from llm import ask_llm
from mcp_client import MCPClient
from promt import SYSTEM_PROMPT
import json

mcp = MCPClient()

def run_agent(user_input: str):
    prompt = SYSTEM_PROMPT + "\nUser: " + user_input

    llm_output = ask_llm(prompt)

    # 🔍 Check if tool call
    if "TOOL_CALL:" in llm_output:
        json_part = llm_output.split("TOOL_CALL:")[1].strip()
        tool_call = json.loads(json_part)

        result = mcp.call_tool(
            tool_call["name"],
            tool_call["arguments"]
        )

    if "result" in result:
        return result["result"]["content"][0]["text"]
    else:
        return f"Error: {result}"



if __name__ == "__main__":
    while True:
        user = input("You: ")
        print("Agent:", run_agent(user))