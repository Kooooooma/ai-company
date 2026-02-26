# LangGraph ReAct Agent Telegram Bot

This is a demo of a ReAct agent built with LangGraph that communicates via a Telegram bot.

## Prerequisites

- Python 3.10+
- OpenAI API Key
- Telegram Bot Token

## Installation

1.  Clone the repository.
2.  Install the dependencies:

    ```bash
    pip install -r requirements.txt
    ```

3.  Set up environment variables:

    Copy `.env.example` to `.env`:

    ```bash
    cp .env.example .env
    ```

    Edit `.env` and add your OpenAI API Key and Telegram Bot Token.

## Usage

Run the bot:

```bash
python bot.py
```

The bot will start and listen for messages. You can interact with it on Telegram.

## Tools

The agent has access to the following tools:

- `multiply(a, b)`: Multiplies two numbers.
- `get_weather(city)`: Gets the weather for a given city (mocked).

## Structure

- `agent.py`: Contains the LangGraph agent logic.
- `bot.py`: Contains the Telegram bot logic.
- `tools.py`: Contains the tools used by the agent.
