"""
This module provides functionality to classify and summarize email messages using the Ollama language model.
It allows users to read email content from a document or console input, classify the message into predefined categories,
and summarize the content.

The module uses the `langchain_ollama` library to interact with the Ollama language model.

Constants:
- DEFAULT_LLM_NAME: The default language model name to be used.
- DEFAULT_EXIT_WORD: The word used to exit the program or input prompts.
- DEFAULT_READ_FROM_CONSOLE_END_WORD: The word used to indicate the end of console input.
- DEFAULT_SAMPLE_TEXTS_DICT: The directory where sample text files are stored.

Functions:
- classify_message: Classifies a user-provided message into one of three categories.
- summarize_message: Summarizes the content of a user-provided email.
- query_ollama: Sends a prompt to the Ollama language model and returns the response.
- process_document: Reads the content of a specified document file.
- read_console_input: Reads multi-line input from the console until a specified end word is encountered.
"""

from langchain_ollama import OllamaLLM

DEFAULT_LLM_NAME = 'mistral:7b'
DEFAULT_EXIT_WORD = 'exit'
DEFAULT_READ_FROM_CONSOLE_END_WORD = '/end'
DEFAULT_SAMPLE_TEXTS_DICT = 'data'


def classify_message(user_input: str) -> str:
    """
    Classifies the provided message into one of three categories: 'Internal Update', 'Client Request', or 'Team Discussion'.

    Parameters:
    - user_input (str): The message to be classified.

    Returns:
    - str: The category name that best fits the content of the message.
    """

    prompt = ('The user has sent this message:\n\n\"{}\"\n\nPlease classify the message into of the three categories:'
              '\n\n- \'Internal Update\'\n- \'Client Request\'\n- \'Team Discussion\'\n\nAfter analyzing the message, '
              'respond with only the category name that best fits the content.'.format(user_input))

    return query_ollama(prompt).strip()


def summarize_message(user_input: str) -> str:
    """
    Summarizes the content of the provided email.

    Parameters:
    - user_input (str): The email content to be summarized.

    Returns:
    - str: A summary of the email content.
    """

    prompt = 'Please summarize the content of this email:\n\n\"{}\"'.format(user_input)

    return query_ollama(prompt).strip()


def query_ollama(prompt: str, llm_model: str = DEFAULT_LLM_NAME) -> str:
    """
    Sends a prompt to the Ollama language model and retrieves the response.

    Parameters:
    - prompt (str): The prompt to be sent to the language model.
    - llm_model (str): The name of the language model to use (default is DEFAULT_LLM_NAME).

    Returns:
    - str: The response from the language model.
    """

    llm = OllamaLLM(model=llm_model)

    return llm.invoke(prompt)


def process_document() -> str | None:
    """
    Prompts the user to provide the name of a document to be processed and reads its content.

    Returns:
    - str | None: The content of the document if found, otherwise None.
    """

    print('************DOCUMENT READ MODE************\n(Use \'{}\' to exit.)\n\nPlease '
          'provide the document\'s name to be processed:'.format(DEFAULT_EXIT_WORD))

    while True:
        try:
            user_input = input('- Document\'s name: ')

            if user_input.lower() == DEFAULT_EXIT_WORD:
                break
            else:
                try:
                    with open('{}/{}'.format(DEFAULT_SAMPLE_TEXTS_DICT, user_input), 'r') as file:
                        return file.read()
                except FileNotFoundError:
                    print('No such file found!')
                    continue
        except ValueError as e:
            print('Invalid input!\nError: {}'.format(str(e)))
            continue


def read_console_input():
    """
    Reads multi-line input from the console until the user indicates they are finished.

    Returns:
    - str: The concatenated input from the user, with lines joined by newline characters.
    """

    print(
        '************CONSOLE INPUT READ MODE************\n(Use \'{}\' to exit.)\n(Use \'{}\' to end inputting.)\n\nPlease provide the contents of the '
        'email to be processed:'.format(DEFAULT_EXIT_WORD, DEFAULT_READ_FROM_CONSOLE_END_WORD))

    email_content = []

    while True:
        try:
            user_input = input('-> ')

            if user_input.lower() == DEFAULT_EXIT_WORD:
                return ''
            if user_input.lower() == DEFAULT_READ_FROM_CONSOLE_END_WORD:
                break
            if not user_input:
                continue

            email_content.append(user_input)
        except Exception as e:
            print('Invalid input!\nError: {}'.format(str(e)))

    return "\n".join(email_content)


if __name__ == '__main__':
    """
    Entry point of the program. This block allows the user to choose the mode of execution for processing email content.

    The user can select one of two modes:
    1. Read from a document: The user is prompted to provide the name of a document file, and the content of the file is processed.
    2. Console input: The user can input the contents of an email directly into the console.

    After obtaining the email content, the program classifies the message into one of three categories and summarizes it using the Ollama language model.

    The program continues to run until the user chooses to exit by entering the designated exit word.
    """

    while True:
        print('Choose mode of execution:\n\n[1] Read from a document\n[2] Console input\n\n')
        user_input = input('- You: ')

        try:
            text = ''

            if user_input.lower() == DEFAULT_EXIT_WORD:
                break
            elif user_input.lower() == '1':
                text = process_document()
            elif user_input.lower() == '2':
                text = read_console_input()
            else:
                print('Invalid input. Please try again.')
                continue

            if not text:
                continue

            llm_response_text_category = classify_message(text)
            llm_response_text_summary = summarize_message(text)

            print('############LLM RESPONSE############\n\n- Category: {}\n- Summary: {}\n############LLM '
                  'RESPONSE############'.format(llm_response_text_category, llm_response_text_summary))
        except ValueError:
            print('Invalid input. Please try again.')
            continue
