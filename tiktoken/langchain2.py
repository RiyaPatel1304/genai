
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uvicorn
import openai
import os


# Set your OpenAI API Key
openai.api_key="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"
openai.api_key = "YOUR_OPENAI_API_KEY"

app = FastAPI(title="Question Paper Generator API")



class QuestionPaperRequest(BaseModel):
    topic: str
    totalMarks: int 
    questionType: str 
    markPerQuestion: int 



class QuestionPaperResponse(BaseModel):
    topic: str
    totalQuestions: int
    questions: List[str]




def generate_questions(topic, total_marks, question_type, marks_per_question):
    total_questions = total_marks // marks_per_question

    prompt = f"""
    Generate {total_questions} {question_type} questions on topic "{topic}".

    Rules:
    - Each question carries {marks_per_question} marks
    - Only generate questions
    - Number properly
    - Keep difficulty medium
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert question paper generator."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        content = response["choices"][0]["message"]["content"]

        question_list = content.split("\n")

        cleaned_questions = [
            q.strip()
            for q in question_list
            if q.strip()
        ]

        return cleaned_questions

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



@app.post("/questionpaperGenerator", response_model=QuestionPaperResponse)
def question_paper_generator(data: QuestionPaperRequest):

    total_questions = data.totalMarks // data.markPerQuestion

    questions = generate_questions(
        data.topic,
        data.totalMarks,
        data.questionType,
        data.markPerQuestion
    )

    return {
        "topic": data.topic,
        "totalQuestions": total_questions,
        "questions": questions
    }



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)