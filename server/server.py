import random
import os
import asyncio
from websockets.asyncio.server import serve

rules ={
    #dresscode
    "hoodie":[
        "Are we going to bed or the airport?",
        "Love that we are valuing comfort!",
        "Do you have an exam coming up? Or pulling an all-nighter?"
    ],
    "sweatpants":[
        "No one's going to be sweating looking at your fit for sure.",
        "Yay! Is it pajama day?",
        "Now when are you going to wash those?"
    ],
    "tanktop":[
        "going to the gym? At least pick a cute top...",
        "are those DIY?",
        "put on deoderant if you are exposing your pits..."
    ],
    "dressshirt":[
        "Okay employment!",
        "Tuck it in please! Or are you going for the just woke up look?",
        "chic! What are you doing for the bottom?"
    ],
    "dress":[
        "Not bad, finally you have proper plans?",
        "the price tag is still on, darling...",
        "twirl!"
    ],
    "jeans":[
        "Are you going for the millinial look? Step away from the sneakers!",
        "Predictable...but I guess its everyday.",
        "Jeans aren't for you honey."
    ],
#conv
    "hello":[
        "let's start fresh today, outfits determine the mood afterall!",
        "Come on slow poke! You gotta match the look to the weather and temperture!",
        "Don't take too long picking the outfit out!"
    ],
    "boring":[
        "I agree, where's the pizzaz?",
        "Time to get some new clothes!",
        "Where's the color?!"
    ],
    "ugly":[
        "You just have to find the right shell, hermit crab.",
        "Just a styling issue, lets see...",
        "Everyone has a look that works for them! Don't be impatient, we will find it!"
    ]
}

fallbacks =[
    "You want to walk out the door like that?",
    "Interesting, I see.",
    "Hmmm...no, do NOT do that.",
    "Now that's a choice Miranda would approve!",
    "Are you sure? Uhhh...look closer in the mirror darling."
]

print("You're here. Let's hear what we are working with today.")

def loop (message):
  text = message.lower()
  reply =""

  for keyword in rules:
    if keyword in text:
      reply = random.choice(rules[keyword])


7t5  if reply == "":
      reply = random.choice(fallbacks)

  return(reply)
# troubleshooting render.com server
port = int(os.getenv("PORT", "8001"))



# prof code 
async def echo(websocket):
    async for message in websocket:
        print(f"Received: {message}")
        await websocket.send(loop(message))

async def main():
# Starts the server on localhost at port 
    async with serve(echo, "0.0.0.0", port) as server:
        print(f"WebSocket server running on ws://localhost:{port}")
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())
