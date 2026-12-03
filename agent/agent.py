from dotenv import load_dotenv
from models import model
from objects import Answer
from prompts import agent_system_prompt
from tools import calculate_right_refund,get_today_date,get_user_purchase_history,issue_refund_ticket
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage
from uuid import uuid4

load_dotenv()

agent=create_agent(
    model=model,
    system_prompt=agent_system_prompt,
    tools=[calculate_right_refund, get_today_date, get_user_purchase_history, issue_refund_ticket],
    respsonse_format=Answer,
    checkpointer=InMemorySaver()
)

def run_conversation():
    config={"configurable": {"thread_id": str(uuid4())}}
    Question= HumanMessage(content="i want to take ")