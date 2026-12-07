import discord
from discord import app_commands
from discord.ext import commands


class General(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    #check bot latency in ms
    @app_commands.command(name="ping", description="Check if the bot is online")
    async def ping(self, interaction: discord.Interaction):
        latency = round(self.bot.latency * 1000)
        await interaction.response.send_message(f"Latency is: {latency} ms")

    #show all commands
    @app_commands.command(name="help", description="Show all available commands")
    async def help_command(self, interaction: discord.Interaction):
        commands_list = self.bot.tree.get_commands()

        embed = discord.Embed(title="Chibot Commands", description="Here are all available commands:", color=discord.Color.blurple())

        for command in commands_list:
            embed.add_field(name=f"/{command.name}", value=command.description, inline=False)

        await interaction.response.send_message(embed=embed)

    #show info for specified user
    @app_commands.command(name="userinfo", description="Info about the specified user")
    async def userinfo(self, interaction: discord.Interaction, member: discord.Member = None):
        if member is None:
            member = interaction.user

        embed = discord.Embed(title=f"Information about {member.display_name}", description=f"Here is the information on {member.mention}", color=discord.Color.blurple())

        user_info = {
            "username": member.name,
            "displayname": member.display_name,
            "accountcreated": member.created_at.strftime("%d-%m-%Y %H:%M:%S UTC"),
            "serverjoined": member.joined_at.strftime("%d-%m-%Y %H:%M:%S UTC"),
            "userid": member.id
        }

        embed.add_field(name="Username", value=user_info["username"], inline=True)
        embed.add_field(name="Display name", value=user_info["displayname"], inline=True)
        embed.add_field(name="Account Created", value=user_info["accountcreated"], inline=True)
        embed.add_field(name="Date Joined", value=user_info["serverjoined"], inline=True)
        embed.add_field(name="User ID", value=user_info["userid"], inline=True)

        await interaction.response.send_message(content=member.mention, embed=embed)

    #show info for the current server
    @app_commands.command(name="serverinfo", description="Info about current server")
    async def serverinfo(self, interaction: discord.Interaction):
        guild = interaction.guild
        embed = discord.Embed(title=f"Information about {guild.name}", description=f"Here is the information on {guild.name}", color=discord.Color.blurple())

        server_info = {
            "servername": guild.name,
            "serverowner": guild.owner, 
            "membercount": guild.member_count,
            "creationdate": guild.created_at.strftime("%d-%m-%Y %H:%M:%S UTC")
        }
        
        embed.add_field(name="Server Name", value=server_info["servername"], inline=True)
        embed.add_field(name="Server Owner", value=server_info["serverowner"], inline=True)
        embed.add_field(name="Member Count", value=server_info["membercount"], inline=True)
        embed.add_field(name="Server Creation Date", value=server_info["creationdate"], inline=True)

        await interaction.response.send_message(embed=embed)

    #show specified users pfp
    @app_commands.command(name="viewpfp", description="View a specified user's profile picture")
    async def viewpfp(self, interaction : discord.Interaction, member : discord.Member = None):
        if member is None:
            member = interaction.user
        
        user_info = {"pfp": member.display_avatar.url, "displayname": member.display_name}

        embed = discord.Embed(title=f"{member.display_name}", color=discord.Color.blurple())
        embed.set_image(url=user_info["pfp"])

        await interaction.response.send_message(embed=embed)

    #show bot info
    @app_commands.command(name="botinfo", description="View the info on this bot")
    async def botinfo(self, interaction : discord.Interaction):
        bot_info = {"username": self.bot.user.name, "creationdate": self.bot.user.created_at.strftime("%d-%m-%Y %H:%M:%S UTC")}
        
        embed = discord.Embed(title=f"Info about {self.bot.user.name}", description=f"Here is the info for {self.bot.user.name}, aka this bot", color=discord.Color.blurple())

        embed.add_field(name="Name", value=bot_info["username"], inline=True)
        embed.add_field(name="Creation Date", value=bot_info["creationdate"], inline=True)

        await interaction.response.send_message(embed=embed)

    #show info for specified role
    @app_commands.command(name="roleinfo", description="Info about the specified role")
    async def roleinfo(self, interaction : discord.Interaction, role : discord.Role):
        role_info = {
            "rolename": role.name, 
            "rolecolour": str(role.colour), 
            "roleID": role.id,
            "mentionable": role.mentionable,
            "usernumbers": len(role.members)
            }
        embed = discord.Embed(title=f"Info about {role.name}", description=f"Here is the info for {role.name}", color=discord.Color.blurple())

        embed.add_field(name="Name", value=role_info["rolename"], inline=True)
        embed.add_field(name="Colour", value=role_info["rolecolour"], inline=True)
        embed.add_field(name="Role ID", value=role_info["roleID"], inline=True)
        embed.add_field(name="Mentionable?", value=role_info["mentionable"], inline=True)
        embed.add_field(name="No. of Users", value=role_info["usernumbers"], inline=True)

        await interaction.response.send_message(embed=embed)

    #shows info for the specified channel
    @app_commands.command(name="channelinfo", description="Shows information for the specified channel")
    async def channelinfo(self, interaction : discord.Interaction, channel: discord.abc.GuildChannel = None):
        
        if channel is None:
            channel = interaction.channel
        
        channel_info = {
            "channelname": channel.name, 
            "channeltype": channel.type,
            "slowmode": channel.slowmode_delay,
            "userlimit": channel.user_limit
        }

        embed = discord.Embed(title=f"Info about {channel.name}", description=f"Here is the info for {channel.name}")

        

async def setup(bot):
    await bot.add_cog(General(bot))
