import os
import json
from groq import Groq
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

orders = {
    "A100": {"status": "shipped", "item": "wireless headphones", "refund_eligible": False},
    "A101": {"status": "delivered", "item": "mechanical keyboard", "refund_eligible": True},
    "A102": {"status": "processing", "item": "usb-c hub", "refund_eligible": True},
    "A103": {"status": "cancelled", "item": "desk lamp", "refund_eligible": False},
    "A104": {"status": "delayed", "item": "portable ssd", "refund_eligible": True},
}

def get_order_status(order_id :str):
    order=orders.get(order_id.strip().upper())
    if not order:
        return json.dumps({'error':f"{order_id}not found"})
    return json.dumps({"order_id":order_id.strip().upper(),**order})

def cancel_order(order_id:str):
    order=orders.get(order_id.strip().upper())
    if not order:
        return json.dumps({'error':f"{order_id}not found"})
    if order["status"] in ["shipped","delivered"]:
        return json.dumps({"error":f"Order {order_id} cannot be cancelled as it is already {order['status']}"})
    order["status"]="cancelled"
    return json.dumps({"message":f"Order {order_id} has been successfully cancelled."})

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Get the status of an order by order ID in format A10x where x is a digit (e.g. A100).",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The order ID, e.g. A100",
                    }
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_order",
            "description": "Cancel an order by order ID if it has not already shipped or been delivered.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The order ID, e.g. A102",
                    }
                },
                "required": ["order_id"],
            },
        },
    },
]

def main() -> None:
    message=[{"role":"system","content":"you are a friendly chatbot who solves querry and talk nicely"}]
    while True:
        user_input=input("You: ")
        message.append({"role":"user","content":user_input})

        if user_input.lower() in ("exit","quit"):
            break
        
        responce =client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=message,
            tools=tools,
            )
        
        responce_message=responce.choices[0].message
        message.append(responce_message)
        
        
        if responce_message.tool_calls:
            for tool_call in responce_message.tool_calls:
                if tool_call.function.name=="get_order_status":
                    args=json.loads(tool_call.function.arguments)
                    result=get_order_status(args.get("order_id",""))
                    message.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": result,
                        })
                elif tool_call.function.name =="cancel_order":
                    args=json.loads(tool_call.function.arguments)
                    result=cancel_order(args.get("order_id",""))
                    message.append({
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": result,
                        })
            final_response= client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=message,
                tools=tools,
            )
            message.append(final_response.choices[0].message)
            print("Assistant:", final_response.choices[0].message.content)
        else:
            print("Assistant:", responce_message.content)
    



if __name__ == "__main__":
  main()