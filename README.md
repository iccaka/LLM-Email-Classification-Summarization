# Email Classification and Summarization Tool

## Description
This **Email Classification and Summarization Tool** provides functionality to classify and summarize email messages using Ollama. Users can read email content from a document or input it directly via the console. The tool classifies messages into predefined categories such as 'Internal Update', 'Client Request', or 'Team Discussion' and generates concise summaries of the email content.

## Tools and Models Used
- **Ollama**: The primary AI tool used for classifying and summarizing email messages. The default model utilized is `mistral:7b`.
- **langchain_ollama Library**: This library facilitates interaction with the Ollama LLMs, allowing for easy querying and response handling.

## AI Assistance
The development of this solution was aided by AI tools, particularly in the following areas:
- **Docstring generation**: AI tools assisted in generating the docstring of the code, including function comments.
- **Code cleanup/formatting**: AI tools assisted in cleaning up the code by mainly formatting it properly(spaces, tabs, etc.).

## Setup Instructions
*Tested on python version **3.10.12***

To set up and run the **Email Classification and Summarization Tool**, follow these steps:


1. **Unpack the .zip archive**:
    ```bash
    # install 'unzip' if you don't have it already installed:
    $> sudo apt install unzip
    
    # unzip the 'indeavr-task.zip' archive in the desired directory:
    $> unzip indeavr-task.zip
    ```
   
2. **Install needed requirements**:
    ```bash
    # create a new virtual environment
    $> python3 -m venv venv
    
    # start the virtual environment
    $> source ./venv/bin/activate

    # install project dependencies
    $> pip3 install -r requirements.txt
    ```
   As of right now, the *requirements.txt* file is empty.

### Models used

The model/s used in this project are:
- mistral:7b