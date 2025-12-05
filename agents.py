from crewai import Agent  # Import the Agent class from the crewai library so you can create and manage AI agents in your project.
from dotenv import load_dotenv  # Import the load_dotenv function from the dotenv library, which allows Python to read environment variables from a .env file.
load_dotenv()  # Load environment variables from a .env file into the system environment so they can be accessed in Python.
import os  # Import the os module to interact with the operating system, such as accessing environment variables, file paths, and system commands.
from langchain_google_genai import ChatGoogleGenerativeAI  # Import the ChatGoogleGenerativeAI class from the langchain_google_genai module to interact with Google's Generative AI models for chat-based tasks.
from crewai import LLM  # Import the LLM class from the crewai library, which is used to create or interact with a large language model (LLM) for tasks like text generation, summarization, or question answering.
from tools import tool  # Import the 'tool' decorator or function from the tools module, which is used to define or wrap functions as tools that can be used by AI agents.

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

## Call the model 
# llm=ChatGoogleGenerativeAI(
#     model="gemini/gemini-2.5-flash",
#     verbose=True,
#     temperature=0.5)

#Stores the initialized model in the variable llm, so you can call it later 
llm = LLM(
    model="gemini/gemini-2.5-flash",  # Specify the name of the language model to use (here, a Gemini 2.5 model variant).
    temperature=0.5                   # Set the creativity/randomness of the model's responses; 0.5 is a balanced value (0 = deterministic, 1 = very creative).
)


## Creating a senior Researcher agent with memory and verbose mode
researcher = Agent(
    role="Senior Researcher",  # Defines the “role” of the AI agent; it will behave like an expert researcher.
    goal="Uncover ground breaking technologies in {topic}",  # The main objective or task the agent should accomplish.
    verbose=True,              # Enables detailed logging of the agent's thought process for debugging or transparency.
    memory=True,               # Allows the agent to remember past interactions, enabling context-aware responses.
    backstory=(                 # Provides a narrative context to influence how the agent behaves and responds.Helps the agent simulate human-like reasoning and motivation based on a narrative.
        "Driven by curiosity, you're at the forefront of"
        " innovation, eager to explore and share knowledge that could change"
        " the world."
    ),
    tools=[tool],              # Lists the tools the agent can use to perform tasks; here it uses the previously defined tool.utilities the agent can call to perform tasks.
    llm=llm,                   # Assigns the LLM instance the agent will use for generating responses and reasoning.
    allow_delegation=True      # Lets the agent delegate tasks to other agents or sub-tools if necessary.Gives the agent flexibility to assign sub-tasks to other agents if the system supports it.
)


## Create a writer agent with custom tools responsible for writing news blog
news_writer = Agent(
    role='Writer',  # Sets the agent's persona as a professional writer.
    goal='Narrate compelling tech stories about {topic}',  # Defines the agent's main objective: writing engaging tech stories.
    verbose=True,  # Enables detailed logs of how the agent reasons, useful for debugging.
    memory=True,  # Allows the agent to remember previous interactions for better context.
    backstory=(  # Provides narrative background to shape the agent's behavior and tone.
        "With a flair for simplifying complex topics, you craft "
        "engaging narratives that captivate and educate, bringing new "
        "discoveries to light in an accessible manner."
    ),
    tools=[tool],  # Specifies the tools the agent is allowed to use while completing tasks.
    llm=llm,  # Assigns the language model that powers the agent's writing and reasoning.
    allow_delegation=False  # Prevents the agent from passing tasks to other agents; it must do all writing itself.
)
