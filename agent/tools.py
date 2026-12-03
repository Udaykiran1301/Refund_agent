from langchain.tools import tool
from data import users_data
from dotenv import load_dotenv
import logging
from datetime import date
from objects import Purchaseitem
load_dotenv()
 
@tool
def get_user_purchase_history(user: str) -> dict:
    """Take the username and return the user's purchase history if the user exists."""
    logging.info(f"using get_user_purchase_history tool on user: {user}")
    if users_data.get(user):   
        return users_data[user]
    return {"error": "User name is not found"}

@tool
def calculate_right_refund(user:str, items:list[Purchaseitem])-> str:
    """this tool takes a list of the items to be returned and the username and
    will return how much the refund is worth"""

    logging.info(f"using calculate_right_refund tool to get user's: {user} refund")

    if users_data.get(user):

        total_refund = 0

        for item in items:
            if users_data[user].get(item.name):
                total_refund += users_data[user][item.name]["price"]

        return f"the value of the refund is: {total_refund}"

    return {"status": "there was no username found"}

@tool
def issue_refund_ticket(user:str, refund_amount: int) -> str:
    """this tool will send a ticket to the right team to return the refund"""

    logging.info(f"using issue_refund_ticket for user: {user}")
    return f"a refund ticket has been issued successfully with the amount of {refund_amount}"

@tool
def get_today_date() -> str:
    
    
    
    """Return today's date in YYYY-MM-DD format
    This tool takes no arguments
    only use if a user exist and an item is present for refund"""
    logging.info(f"using the date tool")
    return date.today().isoformat()

# book=Purchaseitem(name="book")
# pen=Purchaseitem(name="pen")
# # print(get_user_purchase_history.invoke("user123"))
# print(calculate_right_refund.invoke({"user": "user123", "items": [book, pen]}))
# 

print(get_today_date.invoke("user123"))