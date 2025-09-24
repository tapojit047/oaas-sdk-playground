import asyncio
from oaas_sdk2_py import oaas, OaasConfig
from greeter import Greeter, GreetRequest  # adjust if your file is named differently

async def run():
    # Configure OaaS once at startup
    oaas.configure(OaasConfig(async_mode=True, mock_mode=True))

    # Create the service object locally (mock mode)
    greeter = Greeter.create(local=True)

    # Call the method
    resp = await greeter.greet(GreetRequest(name="Tapajit"))
    print(resp.message)

if __name__ == "__main__":
    asyncio.run(run())
