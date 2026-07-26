from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage , AIMessage
from dotenv import load_dotenv
load_dotenv()
model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash")
history = []
while True:
    user = input("you :")
    if user.lower() == "exit":
        break
    history.append(HumanMessage(content = user))
    response =  model.invoke(history)
    print("AI  : " , response.content)
    history.append(AIMessage(content = response.content))
  