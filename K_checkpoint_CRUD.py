# CRUD with database

from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy import create_engine,Column,Integer,String,Boolean
from sqlalchemy.orm import sessionmaker, declarative_base, Session

app=FastAPI()

# Database URL
DATABASE_URL="sqlite:///./crud.db"

#engine create db connection
engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}

)

# Session create
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

#session (db operations ke liye)
Base=declarative_base()

# Table (model)
class Todo(Base):
    __tablename__ = "todos"                                 # actual table name in the database

    id        = Column(Integer, primary_key=True, index=True)   # auto-incremented unique ID
    title     = Column(String, nullable=False)                  # todo text, required
    completed = Column(Boolean, default=False) 

#table create
Base.metadata.create_all(bind=engine)

# Dependency (DB session provide karega)
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

#Create API
@app.post("/todos")
def create_todo(title:str,db:Session=Depends(get_db)):
    todo=Todo(title=title,completed=False)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        "message":"Todo Created",
        "data":todo
    }

#Read all Data
@app.get("/todos")
def get_todos(db:Session = Depends(get_db)):
    todos = db.query(Todo).all()

    return{
        "Total":len(todos),
        "data": todos
    }

# Read Data based on ID
@app.get("/todos/{todo_id}")
def get_todo(todo_id= int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

#Update
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, title:str, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    todo.title = title

    db.commit()
    db.refresh(todo)

    return{
        "message":"Todo Updated",
        "data": todo
    }

#DELETE
@app.delete("/todos/{todo_id}")
def detete_todo(todo_id:int,db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    db.delete(todo)
    db.commit()

    return{
        "message":"TODO Deleted"
    }