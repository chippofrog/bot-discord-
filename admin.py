import discord
from discord.ext import commands
import config
from invoice import generate_invoice

def setup_admin(bot):

    @bot.command()
    async def done(ctx, produk, durasi, harga):
        if ctx.author.id != config.ADMIN_USER_ID:
            return

        invoice = generate_invoice(produk, durasi, harga)

        embed = discord.Embed(
            title="🧾 INVOICE PEMBELIAN",
            color=0x9b59b6
        )
        embed.add_field(name="Invoice ID", value=invoice["id"], inline=False)
        embed.add_field(name="Produk", value=produk)
        embed.add_field(name="Durasi", value=durasi)
        embed.add_field(name="Harga", value=harga)
        embed.set_image(url=config.QRIS_IMAGE_URL)

        await ctx.send(embed=embed)

    @bot.command()
    async def closeticket(ctx):
        await ctx.channel.delete()