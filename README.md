# Simple AIML Chatbot

A basic chatbot implementation using Python and AIML (Artificial Intelligence Markup Language) with Wikipedia integration.

## Features

- Simple conversation patterns using AIML
- Wikipedia search functionality (type "wikipedia [your query]")
- Persistent brain file for faster loading after first run
- Basic error handling

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## Installation

1. Clone this repository or download the files
2. Navigate to the project directory:
   ```
   cd aiml_chatbot
   ```
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the chatbot:
   ```
   python chatbot.py
   ```
2. Start chatting! The bot will respond to your messages based on the AIML patterns.
3. To search Wikipedia, type "wikipedia" followed by your query.
4. Type 'quit' to exit the program.

## Examples

```
You: Hello
Bot: Hello! How can I help you today?

You: What can you do?
Bot: I can have simple conversations with you! Try asking me about the weather, tell me a joke, or ask me to look something up on Wikipedia by saying "wikipedia [your query]".

You: wikipedia Python programming
Bot: [Shows a summary about Python programming from Wikipedia]

You: Tell me a joke
Bot: Why don't scientists trust atoms? Because they make up everything!

You: quit
Bot: Goodbye!
```

## Customizing the Bot

You can edit the AIML files to add more patterns and responses:

- `basic_chat.aiml` - Contains the main conversation patterns
- `std-startup.xml` - The AIML file that loads other AIML files

## License

This project is open source and available under the MIT License.
