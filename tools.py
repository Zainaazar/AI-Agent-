from dotenv import load_dotenv  # Import function to load environment variables from a .env file.

load_dotenv()  # Load all variables stored in the .env file into the system environment.

import os  # Import the os module to access environment variables and system-level functions.

os.environ['SERPER_API_KEY'] = os.getenv('SERPER_API_KEY')  
# Set the SERPER_API_KEY environment variable using the value retrieved from the .env file.

from crewai_tools import SerperDevTool  # Import the SerperDevTool used for performing search queries via Serper.

tool = SerperDevTool()  # Initialize the Serper search tool so agents or tasks can use it.
