
import os
import argparse
from pathlib import Path

from azure.identity import ClientSecretCredential
from fabric_cicd import FabricWorkspace, publish_all_items

parser = argparse.ArgumentParser()

parser.add_argument("--environment", required=True)
parser.add_argument("--workspace_id", required=True)

args = parser.parse_args()

# Read service principal credentials
tenant_id = os.environ["AZURE_TENANT_ID"]
client_id = os.environ["AZURE_CLIENT_ID"]
client_secret = os.environ["AZURE_CLIENT_SECRET"]

# Authenticate
credential = ClientSecretCredential(
    tenant_id=tenant_id,
    client_id=client_id,
    client_secret=client_secret
)

# Locate PBIP repository
repo_directory = str(Path(__file__).resolve().parent)

# Connect to target workspace
target_workspace = FabricWorkspace(
    workspace_id=args.workspace_id,
    environment=args.environment,
    repository_directory=repo_directory,
    token_credential=credential
)

# Publish supported Fabric items
publish_all_items(target_workspace)

print(
    f"Deployment completed successfully: "
    f"{args.environment}"
)
