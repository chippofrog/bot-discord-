import discord
from discord.ext import commands
import config

def setup_ticket(bot):

    @bot.command()
    async def openticket(ctx):
        guild = ctx.guild
        category = guild.get_channel(config.TICKET_CATEGORY_ID)

        ticket_number = len(category.channels) + 1
        channel = await guild.create_text_channel(
            name=f"ticket{ticket_number:05}",
            category=category
        )

        await channel.set_permissions(ctx.author, read_messages=True, send_messages=True)
        await channel.set_permissions(guild.default_role, read_messages=False)

        admin = guild.get_member(config.ADMIN_USER_ID)
        if admin:
            await channel.set_permissions(admin, read_messages=True, send_messages=True)
            await admin.send(f"📩 Ticket baru: {channel.name}")

        await channel.send(
            f"🎫 **Ticket Pembelian**\n"
            f"Klik tombol di bawah untuk beli.\n"
            f"Admin akan segera respon."
        )