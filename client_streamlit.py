import streamlit as st
import asyncio
import os
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

st.set_page_config(page_title="MCP Resume Analyzer", page_icon="📄")
st.title("📄 AI Resume Analyzer")
st.caption("Powered by MCP (Model Context Protocol) & Groq")

async def run_mcp_analysis(file_path):
    """Encapsulated MCP client logic."""
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server.py"],
        # becauser server is subprocess and it inherits all env variables from parent 
        # and copy is used to maintain that the chnages made in child process doent affect parent 
        env=os.environ.copy()

    )

    try:
        # server doesnt need a session it runs independant
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
        # creating clientsession
                await session.initialize()
                
                # Call the analyze_resume tool
                result = await session.call_tool("analyze_resume", {"filename": file_path})
                return "\n".join([item.text for item in result.content])
    except Exception as e:
        return f"Client Error: {str(e)}"

# File Upload UI
uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "txt"])

if uploaded_file:
    # Save file temporarily
    temp_name = f"temp_{uploaded_file.name}"
    with open(temp_name, "wb") as f:
        f.write(uploaded_file.getbuffer())
        

    if st.button("Analyze with AI", type="primary"):
        with st.spinner("Server connecting and AI thinking..."):
            # Run the async function in the current loop
            analysis_result = asyncio.run(run_mcp_analysis(temp_name))
            
            st.subheader("Analysis Result")
            st.markdown(analysis_result)
            
    # Cleanup
    if os.path.exists(temp_name):
        os.remove(temp_name)