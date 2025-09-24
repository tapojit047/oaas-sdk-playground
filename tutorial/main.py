# Core imports
from oaas_sdk2_py import oaas, OaasObject, OaasConfig
from pydantic import BaseModel
from typing import Dict, List, Any

print("OaaS tutorial environment ready: SDK imported.")

config = OaasConfig(
    async_mode=True,
    mock_mode=True,
    oprc_partition_default=0,
    auto_commit=True,
)
oaas.configure(config)

# Quick health check
health = oaas.health_check()
print("Health:", health)