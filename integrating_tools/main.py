from fastapi import FastAPI
from models import Developer, Project

app = FastAPI
@app.post("/developers/")
def create_developer(developer: Developer):
    return { "message":"developer created sucessfully", "developer":developer}

@app.post("/projects/")
def create_developer(project: Project):
    return { "message":"project created sucessfully", "project":project}

@app.get("/projects/")
def get_project(project: Project):
    sample_projects = Project (
        title="Sample Project",
        description="This is a description"
        languages=["Python", "Javascript"],
        lead_developer= Developer(name="John Doe", experience=5)
    )

    return("projects": sample_projects)