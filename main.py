from fastapi import FastAPI

# Create the API application.
app = FastAPI()


@app.get("/")
def read_root():
    # Return a simple message from the server.
    return {"message": "Hello, server!"}