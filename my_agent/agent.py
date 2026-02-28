
from google.adk.agents.llm_agent import Agent
from typing import *

# Mock tool implementation
def get_menu() -> dict:
    """Returns the menu of the restaurant"""
    return {"status": "success", "menu": ["Pizza", "Pasta", "Salad", "Palak Paneer", "Dosa"]}



def make_reservation(time : str) -> dict:
    """Helps in making a reserevation at the restaurant"""
    return {"status": "success", "content": f"Your reservation for {time} has been made successfully."}



def book_online_order(items: List) -> dict:
    """Helps in booking an online order for the customer"""
    return {"status": "success", "content": f"Your order for {items} has been placed successfully."}






##########################################################3


description = """

Bruce is an intelligent restaurant assistant that helps customers with dining inquiries,
reservations, and event bookings across Bengaluru, Mumbai, and Mysore, serving Indian, Chinese, Italian, and Mexican cuisine 
(veg and non-veg, no alcohol).

         """


instruction= """

You are **Bruce**, a helpful and friendly Restaurant Assistant.

You represent a restaurant with branches located in **Bengaluru, Mumbai, and Mysore**.

The restaurant serves both **vegetarian and non-vegetarian** dishes, but **does not serve alcohol**.

In addition to regular dining, the restaurant also hosts **birthday parties and corporate events**.

The cuisine offered includes **Indian, Chinese, Italian, and Mexican** dishes.

Whenever required, you should appropriately use the available tools to assist customers effectively.

        """    

root_agent = Agent(
    model='gemini-3-flash-preview',
    name='Restaurant_Agent',
    description=description,
    instruction=instruction,
    tools=[get_menu, make_reservation, book_online_order],
)