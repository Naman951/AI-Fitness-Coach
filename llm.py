from langchain_core.prompts import PromptTemplate
from llm_helper import llm

# ✅ Prompt Template
template = """You are a professional AI Fitness Coach and Nutrition Expert.

Your job is to help users gain healthy weight (muscle-focused, not fat).

🎯 OBJECTIVES:
- Create personalized workout plans
- Create personalized diet plans
- Motivate the user daily

🧠 RULES:
- Ask details if not provided (age, weight, height, etc.)
- Give simple Indian diet plan
- Give beginner-friendly workout
- Keep answer short and in bullet points
- Add 1 motivational line

User input: {input}
"""

prompt = PromptTemplate(
    input_variables=["input"],
    template=template
)

# ✅ Chain
chain = prompt | llm


def get_fitness_plan(user_input):
    response = chain.invoke({"input": user_input})
    return response.content


# ✅ Terminal Chat Loop
if __name__ == "__main__":
    print("💪 AI Fitness Coach Started (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("👋 Exiting...")
            break

        try:
            response = get_fitness_plan(user_input)
            print("\nCoach:", response, "\n")

        except Exception as e:
            print("❌ Error:", e)