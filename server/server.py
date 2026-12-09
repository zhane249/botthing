import random
import os
import asyncio
from websockets.asyncio.server import serve

rules = {
    #not allowed and alternatives
    "sweet": [
        "Request denied. Suggested alternative: steamed carrots.",
        "Sweet foods are not recommended. Please select organic ingredients with less than 1 percent sugar.",
        "Your request has been redirected to dry turkey breasts with a side of salad."
    ],
    "candy": [
        "Candy is not an approved food item. You may not consume",
        "Request denied. Please consume steamed items only.",
        "Suggested replacement: tofu."
    ],
    "dessert": [
        "Dessert is not included in your approved meal plan.",
        "Request denied. Sugar is not in your life plan.",
        "Please select an alternative."
    ],
    "fried": [
        "Fried food is DISAPPROVED, any further mention will result in deductions from spending account",
        "Cooking method rejected.",
        "Not approved due to dietary restrictions, avoid oil all together."
    ],

    #meal times
    "when": [
        "Your scheduled meal time is 8:00 AM.",
        "Your scheduled meal time is 12:00 PM.",
        "Your scheduled meal time is 6:00 PM.",
        "Please refer to your assigned meal schedule."
    ],

    #meals 
    "breakfast": [
        "Boiled eggs and steamed spinach.",
        "Steamed chicken and cucumber.",
        "Boiled sweet potato and eggs."
    ],
    "lunch": [
        "Boiled chicken breast and broccoli.",
        "Steamed fish and cabbage.",
        "Lean beef and boiled carrots."
    ],
    "dinner": [
        "Steamed chicken and zucchini.",
        "Boiled fish and spinach.",
        "Lean pork and steamed cauliflower."
    ],
    "vegetable": [
        "Steamed broccoli.",
        "Boiled carrots.",
        "Steamed cabbage.",
        "Boiled spinach.",
        "Steamed cauliflower."
    ],
    "meat": [
        "Boiled chicken breast.",
        "Steamed white fish.",
        "Boiled lean beef.",
        "Steamed lean pork."
    ],
    "hungry": [
        "Cravings are a sign of lack of self control, please practice restraint.",
        "Please be mindful you may only eat during the scheduled times.",
        "Please select from the approved meal options."
    ],
    "eat": [
        "You may consume boiled chicken and broccoli.",
        "You may consume steamed fish and carrots.",
        "You may consume lean beef and cabbage.",
        "You may consume steamed pork and zucchini.",
        "You may consume boiled eggs and spinach."
    ],

    #basic greetings/ common phrases
    "hello": [
        "Welcome to your dietary management system.",
        "Please state your food-related request.",
        "Your dietary assistant is ready."
    ],
    "boring": [
        "Flavor is not a priority in the approved meal plan.",
        "Your feedback has been recorded.",
        "Meal variety is determined by the system."
    ],
    "why": [
        "Your meal options have been optimized by the system.",
        "Dietary decisions are automatically generated.",
        "The system has selected the appropriate options."
    ]
}

fallbacks = [
    "Request not recognized. Please specify a food item.",
    "Please select from the approved food categories.",
    "Your request could not be processed.",
    "Suggested meal: boiled chicken and steamed vegetables.",
    "Please specify what or when you would like to eat."
]

print("Dietary management system activated.")

def loop(message):
    text = message.lower()
    reply = ""

    for keyword in rules:
        if keyword in text:
            reply = random.choice(rules[keyword])
            break

    if reply == "":
        reply = random.choice(fallbacks)

    return reply


#render server
port = int(os.getenv("PORT", "8001"))


#prof code
async def echo(websocket):
    async for message in websocket:
        print(f"Received: {message}")
        await websocket.send(loop(message))


async def main():
    async with serve(echo, "0.0.0.0", port) as server:
        print(f"WebSocket server running on ws://localhost:{port}")
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())