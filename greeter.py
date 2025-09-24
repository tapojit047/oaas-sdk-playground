from oaas_sdk2_py import oaas, OaasObject
from pydantic import BaseModel

class GreetRequest(BaseModel):
    name: str

class GreetResponse(BaseModel):
    message: str

@oaas.service("Greeter", package="example")
class Greeter(OaasObject):
    greeting_count: int = 0

    @oaas.method()
    async def greet(self, req: GreetRequest) -> GreetResponse:
        self.greeting_count += 1
        return GreetResponse(message=f"Hello, {req.name}! (Greeting #{self.greeting_count})")
