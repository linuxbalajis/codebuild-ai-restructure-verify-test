from fastapi import FastAPI

app = FastAPI()


@app.get("/widgets")
def list_widgets():
    """Returns all widgets."""
    return []
