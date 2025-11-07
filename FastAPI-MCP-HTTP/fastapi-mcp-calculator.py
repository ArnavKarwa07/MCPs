from fastapi import FastAPI
import mcp
from fastapi_mcp import FastApiMCP

app = FastAPI(title="FastAPI MCP Calculator", version="1.0.0")

@app.post("/add")
def add(a: float, b: float) -> float:
    """Add two numbers and return the result."""
    return a + b

@app.post("/subtract")
def subtract(a: float, b: float) -> float:
    """Subtract two numbers and return the result."""
    return a - b

@app.post("/multiply")
def multiply(a: float, b: float) -> float:
    """Multiply two numbers and return the result."""
    return a * b

@app.post("/divide")
def divide(a: float, b: float) -> float:
    """Divide two numbers and return the result."""
    if b == 0:
        return float("inf")
    return a / b

mcp = FastApiMCP(app, name="Calculator MCP")
mcp.mount_http()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8002)