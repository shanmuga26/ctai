import sys
from modules.utils import load_environment, print_banner
from modules.speech_to_text import listen_for_command
from modules.text_to_speech import speak_response
from modules.gemini_ai import CTGeminiAssistant

def main():
    """Main function to run the CT Voice Assistant."""
    
    # Define the closing phrases list here, or in a utils file
    CLOSE_COMMANDS = ["thank you", "bye", "goodbye", "exit", "stop", "quit"]

    try:
        # 1. Load Environment and Initialize AI
        api_key = load_environment()
        assistant = CTGeminiAssistant(api_key=api_key)
        
        print_banner("CT Gemini Voice Assistant Initialized")
        
        # 2. Greeting and Initial Prompt
        initial_greeting = "Hello! I am your CT Machine Specialist Assistant. Ask me anything about Computed Tomography."
        speak_response(initial_greeting)

        # 3. Main Conversation Loop
        while True:
            # a. Get user input (text command)
            command = listen_for_command()

            # --- CRITICAL POINT: ADD CLOSING LOGIC HERE ---
            if command:
                
                # Check if ANY closing phrase is in the user's command
                is_closing = any(phrase in command for phrase in CLOSE_COMMANDS)
                
                if is_closing:
                    # 4. Say a goodbye message
                    farewell_message = "Thank you for using the CT Assistant. Goodbye!"
                    speak_response(farewell_message)
                    
                    # 5. Terminate the program cleanly
                    sys.exit(0)
                
                # b. Get AI response for any other question
                # The Gemini model will also use your knowledge base to answer
                ai_response = assistant.get_response(command)
                
                # c. Speak the response
                speak_response(ai_response)
            
            # If command is empty (e.g., timeout/didn't understand), the loop continues
            # and restarts listening.

    except ValueError as e:
        print(f"\n--- FATAL ERROR --- \n{e}")
        print("Please ensure your .env file is correctly set up.")
    except Exception as e:
        print(f"\n--- CRITICAL ERROR --- \nAn unhandled error occurred: {e}")

if __name__ == "__main__":
    main()
