import discord
import requests
from discord.ext import commands
from discord import Intents

from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Define intents
intents = Intents.default()
intents.messages = True  # Ensure the bot can read messages
intents.message_content = True  # Required for reading command content

bot = commands.Bot(command_prefix='!', intents=intents)

# ChatGroq API Configuration
api_key = os.getenv("CHATGROQ_API_KEY")
api_url = os.getenv("CHATGROQ_API_URL")

def get_chatgroq_response(prompt):
    """Send a prompt to ChatGroq and get a response."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "messages": [
            {"role": "user", "content": prompt}  # User's message
        ],
        "model": "llama-3.3-70b-versatile"  # Ensure you're using the correct model name
    }

    try:
        # Make the API request
        response = requests.post(api_url, json=payload, headers=headers)
        
        # Log the status code and full response text for debugging
        print(f"Status Code: {response.status_code}")
        print(f"Response Text: {response.text}")  # Log the raw API response text

        if response.status_code == 200:
            # Parse the JSON response
            response_json = response.json()
            print(f"Parsed API Response JSON: {response_json}")  # Log the parsed JSON response
            
            # Access the message content from the 'choices' list
            message_content = response_json['choices'][0]['message']['content']
            return message_content  # Return the content of the assistant's message
        else:
            # Return a more detailed error message from the response
            error_detail = response.json()
            return f"Error: {error_detail.get('error', {}).get('message', 'Unknown error')} (Status Code: {response.status_code})"
    except requests.exceptions.RequestException as e:
        return f"Error: Request failed - {str(e)}"

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} and ready to serve!')
@bot.command()
async def ask(ctx, *, question):
    """Command for users to interact with the ChatGroq-powered bot."""
    try:
        response = get_chatgroq_response(question)
        await ctx.send(response)
    except Exception as e:
        await ctx.send(f"An error occurred: {e}")

# Run the bot
bot_token = os.getenv("DISCORD_BOT_TOKEN")
bot.run(bot_token)