# Discord Percentage Bot

## Overview

This is a Discord bot built with discord.py that allows users to set and store their percentage preferences from a predefined list. The bot uses slash commands for user interaction and persists user data in a local JSON file. The application appears to be designed for scenarios where users need to track personal percentage values, possibly for financial calculations, gaming statistics, or other percentage-based activities.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Bot Framework
- **Discord.py Library**: Uses the modern discord.py library with slash commands (`@bot.tree.command`) for better user experience
- **Command System**: Implements Discord's application commands (slash commands) rather than traditional prefix-based commands
- **Intents**: Uses default Discord intents for basic bot functionality

### Data Storage
- **Local JSON Storage**: User percentage preferences are stored in a local `user_percentages.json` file
- **File-based Persistence**: Simple file I/O operations for loading and saving user data
- **User Identification**: Uses Discord user IDs as unique identifiers for data storage

### Command Structure
- **Percentage Selection**: Provides predefined percentage choices (10%, 13%, 15%, 17%, 20%) through Discord's choice system
- **Input Validation**: Uses Discord's built-in choice validation to ensure only valid percentages are accepted
- **User-specific Data**: Each user's percentage preference is stored individually

### Error Handling
- **File Safety**: Handles cases where the JSON data file doesn't exist or contains invalid data
- **Graceful Degradation**: Returns empty data structure if file operations fail

## External Dependencies

### Discord Integration
- **discord.py**: Python library for Discord bot development
- **Discord API**: Full integration with Discord's slash command system and user interaction features

### Data Persistence
- **Local File System**: JSON file storage for user percentage data
- **No Database**: Currently uses file-based storage instead of a traditional database system

### Runtime Environment
- **Python Standard Library**: Uses built-in `json`, `os`, and `math` modules
- **No External APIs**: All functionality is self-contained without third-party service dependencies