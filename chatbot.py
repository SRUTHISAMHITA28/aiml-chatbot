import aiml
import os
import sys
import time
import wikipediaapi

# Compatibility layer for Python 3.8+ where time.clock() was removed
if not hasattr(time, 'clock'):
    time.clock = time.time

# Initialize the kernel
kernel = aiml.Kernel()

# Initialize Wikipedia API
wiki_wiki = wikipediaapi.Wikipedia(
    language='en',
    extract_format=wikipediaapi.ExtractFormat.WIKI,
    user_agent='MyAIMLChatbot/1.0 (your_email@example.com)'
)

def setup_kernel():
    # Load the AIML files
    if os.path.isfile("bot_brain.brn"):
        kernel.bootstrap(brainFile="bot_brain.brn")
    else:
        kernel.bootstrap(learnFiles="std-startup.xml", commands="LOAD AIML B")
        kernel.saveBrain("bot_brain.brn")

def get_wiki_summary(query):
    try:
        page = wiki_wiki.page(query)
        if page.exists():
            return page.summary[:500] + "..."  # Return first 500 characters
        return "Sorry, I couldn't find information about that."
    except Exception as e:
        return "I encountered an error while searching Wikipedia."

def chat():
    print("Hello! I'm your AIML chatbot. Type 'quit' to exit.")
    
    # Main chat loop
    while True:
        try:
            user_input = input("You: ")
            
            if user_input.lower() == 'quit':
                print("Goodbye!")
                break
                
            # Check for Wikipedia search pattern
            if user_input.lower().startswith('wikipedia '):
                query = user_input[10:].strip()
                print("Bot:", get_wiki_summary(query))
            else:
                # Get response from AIML
                response = kernel.respond(user_input)
                print("Bot:", response)
                
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break
        except Exception as e:
            print("Bot: Sorry, I encountered an error. Let's try a different topic.")

if __name__ == "__main__":
    print("Initializing chatbot...")
    setup_kernel()
    chat()
