from oaas_sdk2_py import oaas, OaasObject, OaasConfig
from pydantic import BaseModel

# Configure OaaS
config = OaasConfig(async_mode=True, mock_mode=True)
oaas.configure(config)

# Define request/response models
class GreetRequest(BaseModel):
    name: str

class GreetResponse(BaseModel):
    message: str

# Create your service
@oaas.service("Greeter", package="example")
class Greeter(OaasObject):
    greeting_count: int = 0
    
    @oaas.method()
    async def greet(self, req: GreetRequest) -> GreetResponse:
        self.greeting_count += 1
        return GreetResponse(message=f"Hello, {req.name}! (Greeting #{self.greeting_count})")

    # Accessor: persisted read of the 'greeting_count' field
    @oaas.getter("greeting_count")
    async def get_count(self) -> int:
        ...

# Usage
async def main():
    greeter = Greeter.create(local=True)
    response = await greeter.greet(GreetRequest(name="World"))
    count = await greeter.get_count()
    print(f"{response.message} | Total greetings: {count}")

main()