import discord
from discord.ext import commands
import json
import os
import math
import re

# Bot setup
intents = discord.Intents.default()
bot = commands.Bot(command_prefix='!', intents=intents)

# User data file
DATA_FILE = 'user_percentages.json'

def load_user_data():
    """Load user percentage data from JSON file"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
    return {}

def save_user_data(data):
    """Save user percentage data to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    try:
        synced = await bot.tree.sync()
        print(f'Synced {len(synced)} command(s)')
    except Exception as e:
        print(f'Failed to sync commands: {e}')

@bot.tree.command(name="percentage", description="Set your percentage from preset options")
@discord.app_commands.describe(percent="Choose a percentage")
@discord.app_commands.choices(percent=[
    discord.app_commands.Choice(name="10%", value=10),
    discord.app_commands.Choice(name="13%", value=13),
    discord.app_commands.Choice(name="15%", value=15),
    discord.app_commands.Choice(name="17%", value=17),
    discord.app_commands.Choice(name="20%", value=20)
])
async def set_percentage(interaction: discord.Interaction, percent: int):
    """Set the user's percentage preference"""
    user_data = load_user_data()
    user_id = str(interaction.user.id)
    
    user_data[user_id] = percent
    save_user_data(user_data)
    
    await interaction.response.send_message(f"Your percentage has been set to {percent}%")

def parse_prices(price_string):
    """Parse multiple prices from a string, handling both spaces and commas"""
    # Split input by both commas and whitespace first
    import re
    
    # Replace commas with spaces, then split by whitespace
    normalized_string = re.sub(r'[,\s]+', ' ', price_string.strip())
    tokens = normalized_string.split()
    
    prices = []
    for token in tokens:
        # Remove any leading/trailing whitespace or non-numeric characters except decimal point
        cleaned_token = token.strip()
        
        # Skip empty tokens
        if not cleaned_token:
            continue
            
        try:
            # Validate that the token is a proper number
            price = float(cleaned_token)
            
            # Ensure it's positive and reasonable (not NaN, not infinity)
            if price > 0 and math.isfinite(price):
                prices.append(price)
        except ValueError:
            # Skip invalid tokens silently to be user-friendly
            continue
    
    return prices

@bot.tree.command(name="calculate", description="Calculate your set percentage of prices (separate multiple prices with spaces or commas)")
@discord.app_commands.describe(prices="The price(s) to calculate percentage of - e.g. '24.99 15.50 30.00' or '24.99, 15.50, 30.00'")
async def calculate_percentage(interaction: discord.Interaction, prices: str):
    """Calculate the percentage of given prices"""
    user_data = load_user_data()
    user_id = str(interaction.user.id)
    
    if user_id not in user_data:
        await interaction.response.send_message("You haven't set a percentage yet! Use `/percentage` first.")
        return
    
    # Parse the prices from the input string
    price_list = parse_prices(prices)
    
    if not price_list:
        await interaction.response.send_message("Please enter valid positive prices. Example: `24.99 15.50 30.00` or `24.99, 15.50, 30.00`")
        return
    
    percentage = user_data[user_id]
    
    # Calculate results for each price
    results = []
    total_original = 0
    total_calculated = 0
    
    for price in price_list:
        calculated_amount = price * (percentage / 100)
        # Round down to the penny using math.floor
        rounded_amount = math.floor(calculated_amount * 100) / 100
        
        results.append({
            'original': price,
            'calculated': rounded_amount
        })
        
        total_original += price
        total_calculated += rounded_amount
    
    # Create enhanced embed response
    embed = discord.Embed(
        title=f"Percentage Calculation ({percentage}%)",
        color=0x00ff00,
        description=f"Calculated {len(price_list)} price(s)"
    )
    
    # Add individual calculations (limit to avoid embed size issues)
    calculation_text = ""
    for i, result in enumerate(results[:10]):  # Limit to 10 items to avoid embed limits
        calculation_text += f"£{result['original']:.2f} → £{result['calculated']:.2f}\n"
    
    if len(results) > 10:
        calculation_text += f"... and {len(results) - 10} more items\n"
    
    embed.add_field(name="Individual Calculations", value=calculation_text, inline=False)
    embed.add_field(name="Original Total", value=f"£{total_original:.2f}", inline=True)
    embed.add_field(name="Calculated Total", value=f"£{total_calculated:.2f}", inline=True)
    embed.add_field(name="Percentage Applied", value=f"{percentage}%", inline=True)
    
    await interaction.response.send_message(embed=embed)

# Run the bot
if __name__ == "__main__":
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print("Error: DISCORD_TOKEN environment variable not found!")
        print("Please set your Discord bot token in the environment variables.")
    else:
        bot.run(token)