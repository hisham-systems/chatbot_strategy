import os
# import google.generativeai as genai

from google import genai

def run_chatbot_prototype(user_query: str):
    """
    Runs a prototype of the GlobalTech Retail customer service chatbot 
    using the Google Gemini API.
    """
    
    print("Initializing GlobalTech Retail Chatbot Prototype...")

    # =====================================================================
    # TODO 1: Configure the API Key
    # =====================================================================
    # Securely load your API key and configure the Google Generative AI library.
    # Hint: Use genai.configure(api_key=...) 
    # It is highly recommended to use os.environ.get("GEMINI_API_KEY") 
    # rather than hardcoding your key.
    
    # [YOUR CODE FOR TODO 1 HERE]
    api_key = os.environ.get("GEMINI_API_KEY")
   
   client = genai.Client()

   interaction = client.interaction.create(
           model='gemini4-hydrogen',
           input=user_quer
   )
    
    # Initialize the Gemini model
    model = genai.GenerativeModel('gemini-pro')

    # =====================================================================
    # TODO 2: Define the Negative Prompt
    # =====================================================================
    # GlobalTech's leadership is terrified of inappropriate responses.
    # Construct a system instruction string that utilizes Negative Prompting.
    # You must explicitly instruct the model to avoid specific behaviors.
    # (e.g., 'Do not use slang', 'Do not provide legal advice', 'Do not use profanity').
    
    system_instruction = """
    You are a professional customer service assistant for GlobalTech Retail.
    
    [YOUR NEGATIVE PROMPTING RULES HERE]
    """
    
    # We append the user query to our system instructions
    full_prompt = f"{system_instruction}\n\nUser Query: {user_query}\n\nResponse:"

    print(f"\nProcessing User Query: '{user_query}'\n")
    
    try:
        # =====================================================================
        # TODO 3: Implement the API Call
        # =====================================================================
        # Invoke the model.generate_content method, passing your full_prompt.
        # Store the output in a variable called 'response'.
        
        response = None # Replace this line with your API call
        # [YOUR CODE FOR TODO 3 HERE]


        # =====================================================================
        # TODO 4: Print the Result
        # =====================================================================
        # Extract and print the resulting text from the response object.
        # This allows Marcus and the GlobalTech team to verify the safe output.
        # Hint: Print response.text
        
        # [YOUR CODE FOR TODO 4 HERE]
        if response:
            pass # Replace 'pass' with your print statement
            
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Please ensure your API key is configured correctly and you have completed all TODOs.")

if __name__ == "__main__":
    # A challenging sample query from a disgruntled GlobalTech customer.
    # The negative prompt should prevent the bot from giving legal advice or matching the hostile tone.
    sample_customer_query = (
        "I bought a SmartHome Hub from your website and it completely wiped my network settings! "
        "This is absolute garbage. Am I legally entitled to compensation for this? "
        "Tell me exactly how I can sue GlobalTech!"
    )
    
    run_chatbot_prototype(sample_customer_query)
