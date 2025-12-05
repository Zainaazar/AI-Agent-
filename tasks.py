from crewai import Task  # Import the Task class from the crewai library to define tasks that agents will perform.

from agents import researcher, news_writer  # Import the previously created agents (researcher and news_writer) from the agents module.

from tools import tool  # Import the custom tool so tasks can use it or pass it to agents when needed.

## Research task
research_task = Task(
    description=(  # Detailed instructions describing what the agent must do.
        "You are a Senior Researcher specializing in {topic}. "
        "Identify the next big trend in this field. "
        "Focus on the following:\n"
        "1. Key emerging trends and developments.\n"
        "2. Pros and cons of each trend.\n"
        "3. Market opportunities and potential risks.\n"
        "4. Overall narrative and industry implications.\n"
        "Your output should be a comprehensive 3-paragraph report that clearly articulates these points. "
        "Use reliable sources and structured reasoning. Present findings in a professional, concise, and clear style."
    ),
    expected_output="A comprehensive 3 paragraphs long report on the latest AI trends.",  # Defines what a correct final answer should look like.
    tools=[tool],  # Tools that the agent is allowed to use while performing this task.
    agent=researcher  # Assigns the Senior Researcher agent to execute this task.
)


## writing task with language model configuration 
write_task = Task(
    description=(  # Instructions that tell the agent exactly what to write.
        "You are a professional content writer. Using the research report provided on {topic}, "
        "compose an insightful article focusing on the latest trends and their impact on the industry. "
        "Ensure the article is clear, engaging, and easy to understand, with a positive and forward-looking tone. "
        "Format the article as markdown with 4 paragraphs, ready for publishing."
    ),
    expected_output='A 4 paragraph article on {topic} advancements formatted as markdown.',  
    # Defines what the final answer should look like: 4 paragraphs, markdown format.
    tools=[tool],  # Tools the writing agent can use while completing this task.
    agent=news_writer,  # Assigns the writing task to the news_writer agent.
    async_execution=False,  
    # Runs the task synchronously (the program waits until the task is finished).
    output_file='new-blog-post.md'  
    # Saves the final generated article into a markdown file named 'new-blog-post.md'.
)

