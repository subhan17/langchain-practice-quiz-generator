from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain , SequentialChain
from prompts import question_prompt, answer_prompt

# To Load GOOGLE_API_KEY from .env
load_dotenv()

# Initialize Google Gemini LLM (temperature=0.5 balances creativity and consistency)
llm = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite",
    temperature = 0.5,
)

# 1. Question generation chain
question_chain = LLMChain(
    llm=llm,
    prompt=question_prompt,
    output_key="questions",
)

answer_chain = LLMChain(
    llm=llm,
    prompt=answer_prompt,
    output_key="answers",
)

quiz_chain = SequentialChain(
    chains = [question_chain,answer_chain],
    input_variables = ["topic"],
    output_variables = ["questions","answers"],
    verbose = True,
)

def run_quiz_generator():
    print("=== Practice Quiz Generator ===")
    while True:
        topic = input("\nEnter a quiz topic (or 'quit' to exit): ").strip()
        if topic.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if not topic:
            print("Please enter a valid topic.")
            continue

        result = quiz_chain.invoke({"topic": topic})

        print("\n" + "=" * 50)
        print(f"PRACTICE QUIZ: {topic.upper()}")
        print("=" * 50)
        print(result["questions"])

        print("\n" + "=" * 50)
        print("ANSWERS & EXPLANATIONS")
        print("=" * 50)
        print(result["answers"])


if __name__ == "__main__":
    run_quiz_generator()