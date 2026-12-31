from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()


# Initialize OpenAI model
title_model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.5
)


# Generate conversation title
def generate_chat_title(user_input):

    prompt = f"""
    Generate a short and meaningful title for a conversation
    based on the user's first message.

    Requirements:
    - Maximum 6 words.
    - Make the title descriptive.
    - Return only the title.
    - Do not use quotation marks.

    User message: {user_input}
    """

    response = title_model.invoke(prompt)

    return response.content.strip()
