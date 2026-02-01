import requests
from msal import PublicClientApplication

# ============================
# CONFIG (replace values)
# ============================
CLIENT_ID = "90055804-5867-4cba-8040-3b31b4e3cec5"
TENANT_ID = "37bd2f92-bcb0-4297-a97d-6829e9366b69"

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPES = ["Sites.Read.All"]

# ============================
# AUTHENTICATION
# ============================
app = PublicClientApplication(
    client_id=CLIENT_ID,
    authority=AUTHORITY
)

accounts = app.get_accounts()
result = None

if accounts:
    result = app.acquire_token_silent(SCOPES, account=accounts[0])

if not result:
    result = app.acquire_token_interactive(scopes=SCOPES)

if "access_token" not in result:
    raise Exception("Authentication failed")

access_token = result["access_token"]

# ============================
# TEST GRAPH CALL
# ============================
headers = {
    "Authorization": f"Bearer {access_token}"
}

# List SharePoint sites you have access to
response = requests.get(
    "https://graph.microsoft.com/v1.0/sites?search=*",
    headers=headers
)

print("Status:", response.status_code)
print(response.json())
