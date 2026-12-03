import json
from typing import Optional
from fastapi import FastAPI, HTTPException
from openai import OpenAI
from pydantic import BaseModel, Field
import os

orders = {
    "A100": {
        "order_id": "A100",
        "customer": "Rohan Sharma",
        "item": "Mechanical Keyboard",
        "quantity": 1,
        "status": "shipped",
        "carrier": "BlueDart",
        "tracking_id": "BD98451203",
        "eta": "2026-12-05",
        "total_inr": 4599,
    },
    "A101": {
        "order_id": "A101",
        "customer": "Ananya Verma",
        "item": "USB-C Docking Station",
        "quantity": 1,
        "status": "processing",
        "carrier": None,
        "tracking_id": None,
        "eta": "2026-12-07",
        "total_inr": 3299,
    },
    "A102": {
        "order_id": "A102",
        "customer": "Vikram Nair",
        "item": "27-inch IPS Monitor",
        "quantity": 2,
        "status": "delivered",
        "carrier": "Delhivery",
        "tracking_id": "DL44219087",
        "eta": "2026-12-01",
        "total_inr": 31998,
    },
    "A103": {
        "order_id": "A103",
        "customer": "Meera Joshi",
        "item": "Wireless Mouse",
        "quantity": 1,
        "status": "cancelled",
        "carrier": None,
        "tracking_id": None,
        "eta": None,
        "total_inr": 1499,
    },
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order",
            "description": "Fetch details for an existing order by order_id (such as A100).",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The order ID to look up, e.g. A100 or A101.",
                    }
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "create_order",
            "description": "Create a new order record in the orders store.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "New order ID like A104.",
                    },
                    "customer": {
                        "type": "string",
                        "description": "Customer full name.",
                    },
                    "item": {
                        "type": "string",
                        "description": "Ordered item name.",
                    },
                    "quantity": {
                        "type": "integer",
                        "description": "Number of units.",
                    },
                    "status": {
                        "type": "string",
                        "description": "Order status, e.g. processing or shipped.",
                    },
                    "carrier": {
                        "type": "string",
                        "description": "Shipping carrier name (optional).",
                    },
                    "tracking_id": {
                        "type": "string",
                        "description": "Shipment tracking ID (optional).",
                    },
                    "eta": {
                        "type": "string",
                        "description": "Estimated arrival date YYYY-MM-DD (optional).",
                    },
                    "total_inr": {
                        "type": "integer",
                        "description": "Total order amount in INR.",
                    },
                },
                "required": ["order_id", "customer", "item", "quantity", "status", "total_inr"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "update_order",
            "description": "Update fields on an existing order by order_id.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Existing order ID to update, e.g. A101.",
                    },
                    "customer": {"type": "string"},
                    "item": {"type": "string"},
                    "quantity": {"type": "integer"},
                    "status": {"type": "string"},
                    "carrier": {"type": "string"},
                    "tracking_id": {"type": "string"},
                    "eta": {"type": "string"},
                    "total_inr": {"type": "integer"},
                },
                "required": ["order_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "delete_order",
            "description": "Delete an existing order by order_id.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The order ID to delete, e.g. A103.",
                    }
                },
                "required": ["order_id"],
            },
        },
    },
]

class OrderCreate(BaseModel):
    order_id: str = Field(..., min_length=4, max_length=10, pattern=r"^A\d{3,}$")
    customer: str = Field(..., min_length=3, max_length=100)
    item: str = Field(..., min_length=3, max_length=100)
    quantity: int = Field(..., ge=0)
    status: str = Field(..., min_length=3, max_length=20)
    carrier: Optional[str] = Field(default=None, min_length=3, max_length=50)
    tracking_id: Optional[str] = Field(default=None, min_length=3, max_length=50)
    eta: Optional[str] = Field(default=None, min_length=3, max_length=20)
    total_inr: int = Field(..., ge=0)

class OrderUpdate(BaseModel):
    customer: Optional[str] = Field(default=None, min_length=3, max_length=100)
    item: Optional[str] = Field(default=None, min_length=3, max_length=100)
    quantity: Optional[int] = Field(default=None, ge=0)
    status: Optional[str] = Field(default=None, min_length=3, max_length=20)
    carrier: Optional[str] = Field(default=None, min_length=3, max_length=50)
    tracking_id: Optional[str] = Field(default=None, min_length=3, max_length=50)
    eta: Optional[str] = Field(default=None, min_length=3, max_length=20)
    total_inr: Optional[int] = Field(default=None, ge=0)

app = FastAPI()

@app.get("/orders/{order_id}")
def get_order_id(order_id: str):
    order = orders.get(order_id.strip().upper())
    if not order:
        raise HTTPException(status_code=404, detail=f"order {order_id} not found")
    return order

@app.post("/orders", status_code=201)
def create_order(order: OrderCreate):
    order_id = order.order_id.strip().upper()
    if order_id in orders:
        raise HTTPException(status_code=400, detail=f"order {order_id} already exists")
    orders[order_id] = order.model_dump()
    return order.model_dump()

@app.put("/orders/{order_id}")
def update_order(order_id: str, payload: OrderUpdate):
    clean_id = order_id.strip().upper()
    if clean_id not in orders:
        raise HTTPException(status_code=404, detail=f"order {order_id} not found")
    else:
        updates = payload.model_dump(exclude_unset=True)
        orders[clean_id].update(updates)
        return orders[clean_id]

@app.delete("/orders/{order_id}")
def delete_order(order_id: str):
    order_id = order_id.strip().upper()
    if order_id in orders:
        del orders[order_id]
        return {"message": f"order {order_id} deleted successfully"}
    else:
        raise HTTPException(status_code=404, detail=f"order {order_id} not found")

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

messages = [{"role": "system", "content": "you are friendly chatbot who solves querry nicely"}]

def main():
    while True:
        user_input = input("You: ")
        if user_input.lower() in ("exit", "quit"):
            break

        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            tools=tools,
            temperature=0.5,
            max_tokens=200,
        )
        assistant_message = response.choices[0].message

        assistant_msg = {
            "role": "assistant",
            "content": assistant_message.content,
        }
        if assistant_message.tool_calls:
            assistant_msg["tool_calls"] = [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in assistant_message.tool_calls
            ]
        messages.append(assistant_msg)

        if assistant_message.tool_calls:
            for tool_call in assistant_message.tool_calls:
                name = tool_call.function.name
                args = json.loads(tool_call.function.arguments or "{}")
                try:
                    if name == "get_order":
                        tool_result = get_order_id(args.get("order_id", ""))
                    elif name == "create_order":
                        tool_result = create_order(OrderCreate(**args))
                    elif name == "update_order":
                        clean_args = {k: v for k, v in args.items() if k != "order_id" and v is not None}
                        tool_result = update_order(args.get("order_id", ""), OrderUpdate(**clean_args))
                    elif name == "delete_order":
                        tool_result = delete_order(args.get("order_id", ""))
                    else:
                        tool_result = {"error": f"Unknown tool: {name}"}
                except HTTPException as exc:
                    tool_result = {"error": exc.detail, "status_code": exc.status_code}
                except Exception as exc:
                    tool_result = {"error": str(exc)}

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(tool_result),
                })

            result = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=messages,
                tools=tools,
                temperature=0.5,
                max_tokens=200,
            )
            final_reply = result.choices[0].message.content or ""
            messages.append({"role": "assistant", "content": final_reply})
        else:
            final_reply = assistant_message.content or ""

        print(f"Assistant: {final_reply}\n")

if __name__ == "__main__":
    main()
    



    
        


