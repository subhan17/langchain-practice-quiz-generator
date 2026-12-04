from langchain_core.prompts import PromptTemplate

question_prompt = PromptTemplate.from_template(
    "Generate 3 beginner-level multiple-choice questions about {topic}. "
    "Provide 4 options (A, B, C, D) for each question. Do not include the answers."
)

answer_prompt = PromptTemplate.from_template(
    "For the following questions:\n\n{questions}\n\n"
    "Provide the correct answer for each question along with a detailed, beginner-friendly explanation."
)