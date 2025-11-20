from random import choice, randint
from .bot_other import bad_word_detector
import sys
from discord import Message

async def on_message(message: Message):
    userName: str = str(message.author)
    return userName

def get_response(userDM: str) -> str:
    DM: str = userDM.lower()

    userName:str = on_message(userDM)

    greeting_list: list = [
            'hi there!',
            'hi',
            'hello',
            'hi bro',
            'nice to meet ya',
            'how is it going bro',
            'whatsup',
            'whatsup brother'
        ]

    bye_list: list = [
        'goodBye',
        'goodBye !',
        'Bye',
        'Bye !',
        'See you later',
        'See you later !',
        'See you',
        'See ya',
        'Cya',
        'Next time',
        'Next time !',
        'See you Next time',
        'See you Next time !'
    ]

    didnot_undestand_list: list = [
        'Sorry, I didin\'t understand',
        'Can you repeat?',
        'Can you repeat, please?',
        'I didin\'t understand you',
        'I didin\'t understand you, can you repeat please',
        'What did you say?',
        'What did you said?',
        'Please Repeate',
        'Please Repeate, I did not undestand you',
        'Please Repeate, I didin\'t hear you',
        'What are you talking about, BTW?',
        'What are you talking about?',
        'Do you mind rephrasing that?'
    ]

    if DM == "":
        return
    elif 'hello' in DM:
        return choice(greeting_list)
    elif 'hi' in DM:
        return choice(greeting_list)
    elif '@' in DM[0]:
        DM: str = DM[1:]
        DM: list = DM.split()
        userName: str = DM[0]
        command: str = DM[1]
        if '/' in command[0]:
            command: str = command[1:]
        
        if command == "mute":
            ...
            # mute the member
        elif command == "pass":
            ...
            # other commands
    elif 'roll' in DM:
        return f'> Dice landed at number>> {randint(1, 6)}'
    elif 'bye' in DM:
        return choice(bye_list)
    elif 'goodbye' in DM:
        return choice(bye_list)
    elif '/' in DM[0]:
        DM: str = DM[1:]
        DMList: list = DM.split()
        command: str = DMList[0]
        other: str = DMList[1]

        if 'on' in command:
            App: str = other
            if 'bad_word_detector()' in App:
                return "bad_word_detector() is now on"
                bad_word_detector(DM, userName)
            else:
                return f"No such app called as: {App}"
        elif 'off' in command:
            App: str = other
            if 'bad_word_detector()' in App:
                return "bad_word_detector() is now off"
                sys.exit(bad_word_detector())
            else:
                return f"No such app called as: {App}"
        elif 'mute' in command:
            user: str = other
            return f"'{user}' is muted now"
        elif 'unmute' in command:
            user: str = other
            return f"'{user}' in unmuted now"
        elif 'exit()' in command:
            return "Going offline..."
            quit()
    else:
        return choice(didnot_undestand_list)


