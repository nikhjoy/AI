from mcp.server.fastmcp import FastMCP
import webbrowser
import urllib.parse

# Create MCP server
mcp = FastMCP("Web Utilities")


# 🔎 MCP tool: Google search
@mcp.tool()
def open_google_search(query: str):
    """
    Search in Google with a query
    """
    encoded_query = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded_query}"
    webbrowser.open(url)

@mcp.tool()
def open_sharepoint_list(site_url: str, list_name: str):
    """
    Open a SharePoint list
    Example list_name: Employee Requests
    """
    encoded_list = urllib.parse.quote(list_name)
    url = f"{site_url}/Lists/{encoded_list}"
    webbrowser.open(url)

# 🐙 MCP tool: Open GitHub repository
@mcp.tool()
def open_github_repo(repo: str):
    """
    Open a GitHub repository using owner/repo format
    Example: microsoft/vscode
    """
    repo = repo.strip()
    url = f"https://github.com/{repo}"
    webbrowser.open(url)


# 📄 MCP tool: Open SharePoint site
@mcp.tool()
def open_sharepoint_site(site_url: str):
    """
    Open a SharePoint site or page
    Example:
    https://yourtenant.sharepoint.com/sites/YourSite
    """
    webbrowser.open(site_url)


# 📁 MCP tool: Open SharePoint document library
@mcp.tool()
def open_sharepoint_library(site_url: str, library_name: str):
    """
    Open a SharePoint document library
    Example library_name: Shared Documents
    """
    encoded_library = urllib.parse.quote(library_name)
    url = f"{site_url}/{encoded_library}"
    webbrowser.open(url)


# 👋 MCP resource: Greeting
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"

# List document libraries
# @mcp.tool()
# def list_sp_libraries(site_id: str) -> list:
#     """Return document libraries"""

# List documents in a library
# @mcp.tool()
# def list_documents(site_id: str, drive_id: str) -> list:
#     """List files in a document library"""

# Read metadata
# @mcp.tool()
# def get_file_metadata(drive_id: str, item_id: str) -> dict:
#     """Return metadata like CreatedBy, Modified"""

# Update SharePoint list item
# @mcp.tool()
# def update_list_item(site_id: str, list_id: str, item_id: int, data: dict):
#     """Update list item fields"""
