from enum import Enum

from fastapi import FastAPI

app: FastAPI = FastAPI(title="Learning FastAPI Documentation")

# Basic of how to make an API with FastAPI

# 1. Import
# 2. Instantiate the app
# 3. get a basic healthcheck endpoint


@app.get("/")
async def root() -> dict[str, str]:
    """API HealthCheck Endpoint"""
    return {"message": "Hello World!"}


# There is datavalidation under the hood via pydantic


@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}


# this only gets to take in integers due to the type hinting.

# ORDER MATTERS


@app.get("/users/me")
async def read_user_me():
    return {"user_id": "the current user"}


@app.get("/users/{user_id}")
async def read_user(user_id: str):
    return {"user_id": user_id}


# This prints "the current user" when calling the endpoint /users/me. If swapped the pattern of the static endpoint
# would mathc the one with parameter having "me" as the parameter, and would print "me"!! So order matters
# BETTER YET GIVE BETTER NAMES

# ANOTHER IMPORTANT PART: do NOT redefine a path operation


@app.get("/users")
async def read_users():
    return ["Rick", "Morty"]


@app.get("/users")
async def read_users2():
    return ["Bean", "Elfo"]


# Sicne we have the same endpoint, the first will be the one taking place, it overrides the second completely
# Strange: Why in docs there is the function read_users2 from the second endpoint?
# ANSWER: IT is not saying there are two endpoints.

# It is simply using the function name (read_users2) as the operation ID / summary for that path in the documentation.

# The OpenAPI generator ends up documenting the last registered operation for that duplicate path, even though the router will dispatch requests to the first one.
# This mismatch is one reason duplicate path operations are considered an error and should be avoided.


class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images!"}
    return {"model_name": model_name, "message": "Have some residuals!"}
