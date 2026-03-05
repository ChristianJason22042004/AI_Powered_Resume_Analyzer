import os
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types
from PyPDF2 import PdfReader
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

# Initialize MCP Server
server = Server("ai-resume-analyzer-server")

# Initialize LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
    api_key=os.getenv("GROQ_API_KEY")
)

@server.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="analyze_resume",
            description="Analyze a resume and classify it",
            inputSchema={  # <-- Change this from input_schema to inputSchema
                "type": "object",
                "properties": {
                    "filename": {"type": "string", "description": "Path to resume file"}
                },
                "required": ["filename"]
            }
        )
    ]
@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    if name != "analyze_resume":
        return [types.TextContent(type="text", text="Unknown tool")]

    filename = arguments.get("filename")
    if not filename or not os.path.exists(filename):
        return [types.TextContent(type="text", text=f"Error: File '{filename}' not found.")]

    # 1. Extract Content
    content = ""
    try:
        if filename.lower().endswith(".pdf"):
            reader = PdfReader(filename)
            content = "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
        else:
            with open(filename, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
    except Exception as e:
        return [types.TextContent(type="text", text=f"Extraction Error: {str(e)}")]

    # 2. AI Analysis
    messages = [
        SystemMessage(content="""You are a professional HR Recruiter. 
        Analyze the resume and return: 
        - Role Classification (Developer, Manager, Designer, Data Scientist)
        - Key Skills
        - Confidence Score (0-100%)
        - Status (Hired/Rejected) and Justification."""),
        HumanMessage(content=f"Resume Content:\n{content}")
    ]
    
    try:
        response = llm.invoke(messages)
        return [types.TextContent(type="text", text=response.content)]
    except Exception as e:
        return [types.TextContent(type="text", text=f"LLM Error: {str(e)}")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())