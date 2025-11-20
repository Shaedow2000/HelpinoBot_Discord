from __future__ import annotations
import discord
from random import choice, randint
# from .. import Plugin
# from core import Bot
from typing import Optional


def bad_word_detector(DM, userName):
    wordsDM: list = DM.split()
    num: int = 0
    for x in wordsDM:
        if x == 'fuck' or x == 'funck' or x == 'fack' or x == 'fyou' or x == 'fuckyou' or x =='funckyou':
            ban: bool = True
            num += 1
        elif x == 'nigga' or x == 'nigger' or x == 'niga':
            ban: bool = True
            num += 1
        elif x == 'penis' or x == 'sex' or x == 'porn' or x == 'ass' or x == 'asshole' or x == 'buthole':
            ban: bool = True
            num += 1
        else:
            ban: bool = False
        
    if ban == True:
        print(f"{userName} is banned for saying a bad word for {num} time(s)")
    else:
        ...

# # Functions/Logic for the bot to kick members from a server:
# def moderator():
#     async def predicate(interaction: Interaction):
#         target: Member = interaction.namespace.member or interaction.namespace.target
#         if not target: return True
#         assert interaction.guild is not None and isinstance(interaction.user, Member)

#         if (
#             target.top_role.position > interaction.user.top_role.position
#             or target.guild_permissions.kick_members
#             or target.guild_permissions.ban_members
#             or target.guild_permissions.manage_guild            
#         ):
#             raise app_commands.CheckFailure(f"Failed to moderate > {target}")
#         return True
#     return app_commands.check(predicate)

# class Moderate(Plugin):
#     def __init__(self, bot: Bot) -> None:
#         self.bot = bot
    
#     @app_commands.command(
#         name="kick",
#         description="kick a member from the sever"
#     )
#     @app_commands.default_permissions(kick_members=True)
#     @app_commands.describe(member="Select a member to kick from the server.")
#     async def kick_command(self, interaction: Interaction, member: Member):
#         await self.bot.success(
#             f"Successfully kicked {member} from the sever !", interaction
#         )

# async def setup(bot: Bot):
#     await bot.add_cog(Moderate(bot))
# # done