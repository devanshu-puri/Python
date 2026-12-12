from fastapi import FastAPI

from src.utils.db import Base, engine

from src.tasks.models import TaskModel
from src.tasks.router import task_routes

from src.user.router import user_routes
# Open the binder (Base), 
# read the entire checklist (metadata), 
# build every single shelf that doesn't exist yet (create_all), 
# and build them at this exact address (engine)!

Base.metadata.create_all(engine)
app = FastAPI(title="this is my task management application")

app.include_router(task_routes) 
app.include_router(user_routes)