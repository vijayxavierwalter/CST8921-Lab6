import os
from azure.identity import DefaultAzureCredential
from azure.mgmt.resource import ResourceManagementClient

cred = DefaultAzureCredential()

client = ResourceManagementClient(
    cred,
    os.environ["AZURE_SUBSCRIPTION_ID"]
)

rg = os.environ["AZURE_RG"]

if client.resource_groups.check_existence(rg):
    print(f"Deleting {rg}...")
    client.resource_groups.begin_delete(rg).result()
    print("Deleted.")
else:
    print("Resource group not found.")