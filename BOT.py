from typing import Final
import os
from dotenv import load_dotenv
from discord import Intents, Client, Message
from Logic.bot_functions import get_response

# load token 
load_dotenv()
TOKEN: Final[str] = os.getenv('DISCORD_TOKEN')

# bot setup
intents: Intents = Intents.default()
intents.message_content = True
client: Client = Client(intents=intents)

# messaging logic
async def send_message(message: Message, userDM: str) -> None:
    if not userDM:
        print("> Empty message <")
        return
    
    if is_private := userDM[0] == "#":
        userDM = userDM[1:]

    try:
        response: str = get_response(userDM)
        await message.author.send(response) if is_private else await message.channel.send(response)
    except Exception as error:
        print(error)
    
# handling bot startup
@client.event
async def on_ready() -> None:
    print(f")> Starting bot...")
    print(f">> '{client.user}' is now running.")

# handling incoming messages
@client.event 
async def on_message(message: Message) -> None:
    if message.author == client.user:
        return
    
    userName: str = str(message.author)
    userDM: str = message.content
    channel: str = str(message.channel)

    print(f">> [{channel}] @{userName} said> '{userDM}'.") 
    await send_message(message, userDM)

# main func
def main() -> None:
    client.run(token=TOKEN)

if __name__ == '__main__':
    main()