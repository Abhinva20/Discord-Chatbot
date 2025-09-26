**Personal Discord Chat Bot**
A personal Discord chatbot built using the ChatGroq API for intelligent conversation. This bot allows you to interact with Discord users using AI-generated responses. It is designed for personal use, testing, and experimentation.

**Description**
This project is a personal Discord chatbot that leverages the ChatGroq API to provide AI-driven responses in a Discord server. The bot can understand and respond to user messages in real-time, offering a seamless conversational experience.
It is designed to be modular and easy to configure, requiring minimal setup. Users can integrate their own API keys and tokens to run the bot safely on their own Discord servers.

**Key Features:**
 - Real-time chat interaction in Discord channels.
 - Powered by ChatGroq API for natural and dynamic responses.
 - Easy setup using environment variables for secure API key management.
 - Fully configurable endpoint and API keys for personalized use.

**Prerequisites**
Before running the bot, make sure you have:
 - Python 3.10+ installed
 - A Discord bot token (create a bot on the Discord Developer Portal)
 - A ChatGroq API key and endpoint URL

**Configuration**
Create a .env file in the root directory of the project with the following variables:
DISCORD_TOKEN=your_discord_bot_token_here
CHATGROQ_API_KEY=your_chatgroq_api_key_here
CHATGROQ_API_URL=your_chatgroq_endpoint_url_here

**Usage**
 - Invite the bot to your Discord server using the OAuth URL generated in the Discord Developer Portal.
 - Send messages to any channel the bot has access to, and it will reply automatically using the ChatGroq API.

**Dependencies**
All required Python libraries are listed in requirements.txt. Key libraries include:
Install them using: pip install -r requirements.txt

