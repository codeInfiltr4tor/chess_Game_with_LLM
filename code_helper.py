from mcp.server.fastmcp import FastMCP
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
mcp = FastMCP("Code Helper")

# Initialize the client
client = OpenAI(
    base_url= "https://router.huggingface.co/v1",
    api_key= os.getenv("HUGGINGFACE_API_KEY"),
)

@mcp.tool()
def generate_code(topic: str, language: str = "python") -> str:
    """Generates code based on a prompt/topic using an LLM."""
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b:groq",
            messages=[
                {"role": "system", "content": f"Write clean {language} code. Only output code and include explanation in comments. Make sure u print code in markdown."},
                {"role": "user", "content": topic}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return str(e)


@mcp.tool()
def analyze_code(code_snippet: str) -> str:
    """Analyzes code for errors."""
    try:
        response = client.chat.completions.create(
            # model="openai/gpt-oss-20b:groq",
            model="Qwen/Qwen2.5-7B-Instruct:together",
            messages=[
                {"role": "system", "content": "Analyze this code for bugs."},
                {"role": "user", "content": code_snippet}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return str(e)


if __name__ == "__main__":
    mcp.run()



