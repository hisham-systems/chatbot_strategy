# Assignment Requirements

## Functional Requirements
1. **FNR-01**: Draft the 'Section 1: Architecture' portion of the strategy memo by
   defining the difference between generative and discriminative models, and
   justifying why the generative approach is required for a multi-lingual
   support bot.
1. **FNR-02**: Draft the 'Section 2: Evaluation Plan' portion of the strategy
   memo. You must explicitly describe using the BLEU score to evaluate the
   machine-translation quality against the provided sample dataset, and explain
   why BLEU is unsuitable for open-ended chat (justifying a
   human-in-the-loop/A-B testing approach instead).
1. **FNR-03**: Complete the `gemini_bot_prototype.py` script by securely loading
   the API key and configuring the Google Generative AI library using
   `genai.configure()`.
1. **FNR-04**: Construct a prompt string within the Python script that utilizes
   Negative Prompting. The prompt must explicitly instruct the model to avoid
   specific behaviours (e.g., 'Do not use slang, do not provide legal advice, do
   not use profanity').
1. **FNR-05**: Google Generative AI API Implement the API call by invoking the
   `model.generate_content` method on a Gemini model (e.g., 'gemini-pro'),
   passing your constructed negative prompt and a sample user query, and store
   the output.
1. **FNR-06**: Extract and print the resulting text from the
   `model.generate_content` response object to the console so the output can be
   verified by the grader.

## Non-functional Requirements
1. NFR-01: The strategy memo must be written in a professional, client-facing
   tone suitable for executive leadership.
1. NFR-01: The Python script must include clear, line-by-line comments
   explaining the purpose of the prompt engineering techniques used.
1. NFR-01: The Python script must wrap the API call in a basic try-except block
   to gracefully handle potential API connection errors or missing credentials.
