from crewai import Agent, Crew, Task, LLM
from dotenv import load_dotenv
import os

load_dotenv()

print("\n-----Travel Planner-----")
city = input("\nWhich city your want to expore: ")
if not city:
    raise ValueError("City name cannot be empty.")

llm = LLM(model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"))

planner = Agent(role= "Travel Agent", 
                goal= "Suggest travel places for the given city input", 
                backstory= "You 15 years of experience in the travel industry as a travel planner.", 
                verbose=True,
                llm=llm)
task = Task(description= "Suggest exactly three places to visit in {city}",
            expected_output="Numbered list - Place Name - When to visit (less than 30 words)",
            agent=planner)

crew = Crew(agents=[planner], tasks=[task])

print(crew.kickoff(inputs={"city": city}))

