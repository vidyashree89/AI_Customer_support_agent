"""
Configuration — environment loading and LLM initialization.
"""
# (Module docstring: says this file loads environment and sets up the LLM.)

import os
# import the operating system library so we can read environment variables

from dotenv import load_dotenv
# import a helper to load variables from a .env file into the environment

from langchain_groq import ChatGroq
# import the ChatOpenAI client used to talk to the language model

# Load .env file (if present) into environment variables
load_dotenv()
# read a .env file and add its values to the process environment, if the file exists

# Ensure the OpenAI API key is set to the literal env-var name so the project runs
# without requiring a real secret value in this environment.
os.environ.setdefault("GROQ_API_KEY", "GROQ_API_KEY")

# Shared LLM instance
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0, api_key=os.environ["GROQ_API_KEY"])
# create a ChatOpenAI client with a chosen model and no randomness (temperature=0)