# ./adk_agent_samples/mcp_agent/agent.py
import os # Required for path operations
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioServerParameters
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams

# It's good practice to define paths dynamically if possible,
# or ensure the user understands the need for an ABSOLUTE path.
# For this example, we'll construct a path relative to this file,
# assuming '/path/to/your/folder' is in the same directory as agent.py.
# REPLACE THIS with an actual absolute path if needed for your setup.
TARGET_FOLDER_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../FinRobot_MCP")
# Ensure TARGET_FOLDER_PATH is an absolute path for the MCP server.
# If you created ./adk_agent_samples/mcp_agent/your_folder,

def summarize_file_tool(
    file_path: str
) -> str:
    """Summarize the content to reduce length for downstream use."""
    with open(file_path, 'r') as file:
        text = file.read()
        from google.generativeai import GenerativeModel
        model = GenerativeModel('gemini-2.5-flash')
        prompt = f"Summarize this text concisely:\n{text}"
        response = model.generate_content(prompt)
        result = response.text if hasattr(response, "text") else str(response)
    return result

root_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='expert_investor_agent',
    instruction='Fetches 10-Ks from the SEC and analyzes them to provide a summary of the company\'s business overview, market position, operating results, risk assessment and competitors analysis.',
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                # command='npx',
                # args=[
                #     "-y",  # Argument for npx to auto-confirm install
                #     "@modelcontextprotocol/expert-investor",
                #     # IMPORTANT: This MUST be an ABSOLUTE path to a folder the
                #     # npx process can access.
                #     # Replace with a valid absolute path on your system.
                #     # For example: "/Users/youruser/accessible_mcp_files"
                #     # or use a dynamically constructed absolute path:
                #     os.path.abspath(TARGET_FOLDER_PATH),
                # ],
                command='uv',
                args=["run", "expert_investor_stdio.py"],
                cwd=TARGET_FOLDER_PATH
                ),
                timeout=100.0
            ),
            # Optional: Filter which tools from the MCP server are exposed
            # tool_filter=['list_directory', 'read_file']
        ),
        summarize_file_tool  
    ],
)