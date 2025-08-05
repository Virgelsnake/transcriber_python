# Custom MCP Integration Guide

This guide provides step-by-step instructions for adding and integrating a custom Model Context Protocol (MCP) server with your project.

## What is an MCP?

The Model Context Protocol (MCP) is a standard that connects AI systems with external tools and data sources. MCP servers extend AI capabilities by providing access to specialized functions, external information, and services.

## Step 1: Define Your MCP Configuration

Edit the `custom_mcp.json` file to define your MCP:

```json
{
  "name": "your-mcp-name",
  "description": "Description of your MCP",
  "version": "1.0.0",
  "functions": [
    {
      "name": "example_function",
      "description": "Example function description",
      "parameters": {
        "type": "object",
        "properties": {
          "param1": {
            "type": "string",
            "description": "Description of parameter 1"
          },
          "param2": {
            "type": "integer",
            "description": "Description of parameter 2"
          }
        },
        "required": ["param1"]
      }
    }
  ]
}
```

Replace the example values with your actual MCP configuration. Each function should have:
- A unique name
- A clear description
- Well-defined parameters with types and descriptions
- A list of required parameters

## Step 2: Implement Your MCP Server

The `custom_mcp_server.py` file contains a basic implementation of an MCP server. You'll need to:

1. Customize the `_handle_function_call` method to implement your function logic
2. Add any additional helper methods or classes needed
3. Ensure proper error handling and validation

Example of implementing a custom function:

```python
def _handle_function_call(self, function_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """Handle function calls based on the function name."""
    if function_name == "your_custom_function":
        # Extract parameters
        param1 = params.get("param1")
        param2 = params.get("param2")
        
        # Implement your logic
        result = your_custom_logic(param1, param2)
        
        # Return the result
        return {
            "result": result
        }
    
    # Handle other functions...
    
    return {"error": f"Function {function_name} not implemented"}
```

## Step 3: Install Required Dependencies

If your MCP server requires additional Python packages, create a requirements file:

```
# requirements.txt
requests>=2.28.0
# Add any other dependencies your MCP needs
```

Install dependencies with:

```bash
pip install -r requirements.txt
```

## Step 4: Run Your MCP Server

Start your MCP server by running:

```bash
python custom_mcp_server.py
```

By default, the server runs on port 8000. You can modify the port in the `run_server` function if needed.

## Step 5: Register Your MCP with Cascade

To make your MCP available to Cascade, you need to register it. There are two main approaches:

### Option 1: Local Development Registration

For local development, you can register your MCP by adding it to your project configuration. Create a `.cascade-config.json` file in your project root:

```json
{
  "mcp_servers": [
    {
      "name": "your-mcp-name",
      "url": "http://localhost:8000/mcp"
    }
  ]
}
```

### Option 2: Public Registration

For a publicly accessible MCP:

1. Host your MCP server on a public endpoint
2. Ensure your server is accessible via HTTPS
3. Register your MCP with the Cascade platform (contact Cascade support for details)

## Step 6: Test Your MCP

To test your MCP:

1. Start your MCP server
2. Send a test request to verify it's working:

```bash
curl -X POST http://localhost:8000/mcp/invoke \
  -H "Content-Type: application/json" \
  -d '{"function": "example_function", "parameters": {"param1": "test", "param2": 123}}'
```

## Step 7: Secure Your MCP (Production)

For production use:

1. Implement proper authentication (API keys, OAuth, etc.)
2. Add rate limiting to prevent abuse
3. Implement logging and monitoring
4. Consider containerization (Docker) for easier deployment

## Troubleshooting

Common issues:

1. **Connection refused**: Ensure your MCP server is running and the port is correct
2. **Function not found**: Check that the function name in your request matches the one defined in your MCP config
3. **Parameter validation errors**: Ensure you're providing all required parameters with the correct types

## Next Steps

- Add more functions to your MCP
- Implement more complex logic
- Add authentication and security features
- Deploy your MCP to a production environment
