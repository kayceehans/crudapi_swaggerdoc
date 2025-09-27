from fastapi import FastAPI
from model import TodoPayload

app = FastAPI()

todoList = []

@app.get("/")
def main():
    print("Hello from crudapi-swaggerdoc!")
    return {"message":"Welcome to FastAPI CRID"}

@app.post("/todos/")
def create(todo: TodoPayload):
    todoList.append(todo)
    return todoList

@app.get("/todos/")
def get_todos():
    if not todoList :
      return "Empty"
    else:
      return todoList

@app.get("/todos/{todo_id}")
def get_todo_by_Id(todo_id: int):
          
     for item in todoList:
         if todo_id == item.id:
            return item
         return {"error":"To-do item not found"}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: TodoPayload):
    for index, todo in enumerate(todoList):
        if todo.id == todo_id:
            todoList[index] = updated_todo
            return updated_todo
    return {"error": "To-do item not found!"}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todoList):
        if todo.id == todo_id:
            todoList.pop(index)
            return {"message": "To-do item deleted!"}
    return {"error": "To-do item not found!"}








#Defualt template
#def main():
 #   print("Hello from crudapi-swaggerdoc!")


#if__name__ == "__main__":
   # main()
