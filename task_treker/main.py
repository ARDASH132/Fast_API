from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Разрешить все источники
    allow_methods=["*"],        # Разрешить все методы
    allow_headers=["*"],        # Разрешить все заголовки
)
class Tasks(BaseModel):
    task : str
    is_completed : bool=False

tasks_bd=[]
@app.get('/tasks')
def task():
    return tasks_bd
@app.get('/tasks/{id}')
def search(id:int):
    for task in tasks_bd:
        if  task['tasks_id']==id:
            return task
    raise HTTPException (status_code=404,detail="Задача не найдена")
@app.post('/tasks/add')
def add(tas: Tasks):
     
     new_task={
         "tasks_id" : len(tasks_bd)+1,
         "task" : tas.task,
         "is_completed": tas.is_completed

     }
     for task in tasks_bd:
         if task["task"]==new_task["task"]:
         
           raise HTTPException (status_code=409, detail="Такая задача уже есть")
     
     tasks_bd.append(new_task)
     return new_task
    
    
@app.delete('/tasks/{id}')
def delete(id:int):
    for task in tasks_bd:
        if task["tasks_id"]==id:
            tasks_bd.remove(task)
            return tasks_bd
    raise HTTPException(status_code=404,detail=f"Задача с ID {id} не найдена")
@app.put('/tasks/{id}')
def update_task(id: int, updated_task: Tasks):
    for task in tasks_bd:
        if task["tasks_id"] == id:
            task["task"] = updated_task.task
            task["is_completed"] = updated_task.is_completed
            return task
    raise HTTPException(status_code=404, detail=f"Задача с ID {id} не найдена")
 

