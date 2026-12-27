from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# llm = ChatGroq(model="llama-3.3-70b-versatile")
#
# response = llm.invoke(
#     [
#         {
#             "role": "user",
#             "content": "Explain the importance of fast language models",
#         }
#     ]
# )
#
# print(response.content)
