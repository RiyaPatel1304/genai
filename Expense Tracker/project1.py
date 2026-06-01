from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
import os


# Load Environment Variables


load_dotenv()

app = FastAPI()

# Input Models

class ProjectRequest(BaseModel):
    project_name: str
    project_type: str
    technologies: list[str]
    description: str
    difficulty: str


# Output Models

class Module(BaseModel):
    module_name: str
    module_description: str


class GeneratedProject(BaseModel):
    project_name: str
    summary: str
    tech_stack: list[str]
    modules: list[Module]
    estimated_time: str
    secret_key: str


# OpenAI Client

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)



# Parser

parser = PydanticOutputParser(
    pydantic_object=GeneratedProject
)


# Prompt Template

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a strict JSON generator. Return ONLY valid JSON."
        ),

        (
            "user",
            """
Generate a complete software project.

Project Name {project_name}, Project Type {project_type}, Technologies {technologies},Description{description}, Difficulty Level {difficulty}, Follow this format exactly {format_instructions}
"""
        )
    ]
)


# API Endpoint

@app.post("/projectGenerator/")
def generate_project(project: ProjectRequest):

    try:

        chain = prompt | client | parser

        response = chain.invoke(
            {
                "project_name": project.project_name,
                "project_type": project.project_type,
                "technologies": ", ".join(project.technologies),
                "description": project.description,
                "difficulty": project.difficulty,
                "format_instructions": parser.get_format_instructions()
            }
        )

        return {
            "msg": "Project generated successfully",
            "data": response
        }

    except Exception as e:

        return {
            "error": str(e)
        }