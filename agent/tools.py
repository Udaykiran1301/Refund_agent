from langchain.tools import tool
from data import users_data
from dotenv import load_dotenv
import logging
from objects import Purchaseitem
load_dotenv()
 
@tool
def get_user_purchase_history(user: str) -> dict | None:
    """Take the username and return the user's purchase history if the user exists."""
    logging.info(f"using get_user_purchase_history tool on user: {user}")
    if users_data.get(user):   
        return users_data[user]
    return {"error": "User name is not found"}