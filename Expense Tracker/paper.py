from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
import os

load_dotenv()

app = FastAPI()


class Paper(BaseModel):
    topic: str
    total_marks: float
    question_type: str
    marks_per_question: float
    difficulty: str


class Question(BaseModel):
    Question: str
    Options: list[str]
    answer: str


class QuestionPaper(BaseModel):
    topic: str
    passing_marks: int
    Questions: list[Question]


client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

parser = PydanticOutputParser(pydantic_object=QuestionPaper)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a strict JSON generator. Return ONLY valid JSON output."),
        (
            "user",
            "Create a question paper on topic {topic}, of total marks {marks}, difficulty level {difficulty}, question type {question_type}, marks per question {marks_per_question}.\n\n Follow this format exactly:\n{format_instructions}"
        )
    ]
)


@app.post("/questionpaperGenerator/")
def create_papers(papers: Paper):

    try:
        chain = prompt | client | parser

        response = chain.invoke(
            {
                "topic": papers.topic,
                "marks": papers.total_marks,
                "difficulty": papers.difficulty,
                "question_type": papers.question_type,
                "marks_per_question": papers.marks_per_question,
                "format_instructions": parser.get_format_instructions()
            }
        )

        return {
            "msg": "Question paper generated successfully",
            "data": response
        }

    except Exception as e:
        return {
            "error": str(e)
        }


