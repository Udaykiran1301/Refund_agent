from pydantic import BaseModel, Field

class Answer(BaseModel):
    answer: str = Field(..., description="answer for our question.") 
    conversation: bool=Field(..., description=" This is an indicator to know if the conversation should still continue or no .if the agent has made the decision about the refund this should be false. if the conversation still need mre ta;k tyen its true",default=True)
    
    
class Purchaseitem(BaseModel):
    name: str = Field(..., description="name of the item purchased.") 
    