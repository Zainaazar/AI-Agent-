import ssl, certifi, os

# Force Python to use certifi certificate
os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

ssl_context = ssl.create_default_context(cafile=certifi.where())


from crewai import Crew, Process  # Import Crew (the team manager) and Process (defines how tasks run).
from agents import researcher, news_writer  # Import the two agents you created earlier.
from tasks import research_task, write_task  # Import the research and writing tasks.

crew = Crew(
    agents=[researcher, news_writer],  # The team members: the researcher agent and the writer agent.
    tasks=[research_task, write_task],  # The tasks the crew will complete in order.
    process=Process.sequential  # Run tasks one after the other: research first, then writing.
)

## Start the task execution process with enhanced feedback
result = crew.kickoff(inputs={'topic': 'BI Tools on the quality of dicission making in pharmaciatical manifacturing companies '})  
# Run the crew with the input topic. The researcher researches the topic, 
# then the writer uses the research to write an article.

print(result)  # Print the final combined output from the crew.


