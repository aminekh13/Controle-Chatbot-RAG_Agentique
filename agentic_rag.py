from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from dotenv.ipython import load_dotenv
from langchain_community.vectorstores import Chroma 
from langchain.tools import tool
from langchain.messages import HumanMessage

load_dotenv (override=True)

@tool
def get_employee_info (name:str) :
    """
    Get inforamtion about a given employee (name, salary, seniority)
    """
    print ("get_employee_info tool invoked")
    return {"name":name, "salary":12000, "seniority":5}

@tool
def send_email (email:str, subject:str, content:str) :
    """
    Send email with subject and content
    """
    print (f"sending email to {email}, subject: {subject}, content: {content}")

    return f"email succefully sent to {email}, subject: {subject}, content: {content}"

llm = ChatOpenAI (model="gpt-4o", temperature=0)
agent = create_agent (
    model = llm,
    tools = [send_email, get_employee_info],
    system_prompt = "Answer to user query using provided tools"
)

#resp = agent.invoke (input={"messages":[HumanMessage("Quel est le salaire de yassine")]})
# print(resp['messages'][-1].content)


