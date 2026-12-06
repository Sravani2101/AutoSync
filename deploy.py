
import os
from pathlib import Path

from azure.identity import ClientSecretCredential
from fabric_cicd import FabricWorkspace, publish_all_items

# Get repository location
repo_directory = str(Path(__file__).resolve().parent)

# Get credentials from GitHub Secrets
tenant_id = os.environ["AZURE_TENANT_ID"]
client_id = os.environ["AZURE_CLIENT_ID"]
client_secret = os.environ["AZURE_CLIENT_SECRET"]

# Authenticate with Microsoft Entra ID
credential = ClientSecretCredential(
    tenant_id=tenant_id,
    client_id=client_id,
    client_secret=client_secret
)

# Read deployment configuration
workspace_id = os.environ["WORKSPACE_ID"]
environment = os.environ["ENVIRONMENT"]

# Connect to the target Fabric workspace
target_workspace = FabricWorkspace(
    workspace_id=workspace_id,
    environment=environment,
    repository_directory=repo_directory,
    item_type_in_scope=["Report", "SemanticModel"],
    token_credential=credential
)

# Deploy Power BI artifacts
print("Starting Power BI deployment...")

publish_all_items(target_workspace)

print("Power BI deployment completed successfully!")
