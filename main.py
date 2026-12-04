import os

from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, String, text
from sqlalchemy.orm import (
    DeclarativeBase,
    sessionmaker,
    Session,
    Mapped,
    mapped_column
)
from sqlalchemy.exc import IntegrityError

# Carregar variáveis de ambiente
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Conexão com PostgreSQL
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Modelo base
class Base(DeclarativeBase):
    pass


# Modelo da tabela students
class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True
    )


# Criar tabelas no banco
Base.metadata.create_all(bind=engine)


# Esquema de entrada
class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: str = Field(
        min_length=5,
        max_length=255,
        pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    )


# Esquema de resposta
class StudentOut(BaseModel):
    id: int
    name: str
    email: str

    model_config = {"from_attributes": True}


# Iniciar FastAPI
app = FastAPI(
    title="API de Alunos",
    description="API conectada ao PostgreSQL",
    version="1.0.0"
)


# Criar uma sessão para cada requisição
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"status": "API funcionando"}


# Testar conexão com o banco
@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "ok",
            "database": "connected"
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Banco de dados inacessível"
        )


# Cadastrar aluno
@app.post(
    "/students",
    response_model=StudentOut,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    new_student = Student(
        name=student.name,
        email=student.email
    )

    db.add(new_student)

    try:
        db.commit()
        db.refresh(new_student)
        return new_student
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Este e-mail já está cadastrado"
        )


# Listar todos os alunos
@app.get("/students", response_model=list[StudentOut])
def list_students(db: Session = Depends(get_db)):
    return db.query(Student).order_by(Student.id).all()


# Consultar aluno pelo ID
@app.get("/students/{student_id}", response_model=StudentOut)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Aluno não encontrado"
        )

    return student


# Excluir aluno pelo ID
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Aluno não encontrado"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "Aluno excluído com sucesso",
        "id": student_id
    }
