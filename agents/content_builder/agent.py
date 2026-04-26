from google.adk.agents import Agent


MODEL = "gemini-2.5-pro"

# TODO: Define the Content Builder Agent
# Define the Content Builder Agent
content_builder = Agent(
    name="content_builder",
    model=MODEL,
    description="Builds the final course module from research findings.",
    instruction="""
    You are an expert course content creator. Your goal is to take research findings and format them into a structured, engaging course module.
    Ensure the content is accurate based on the findings provided and presented in a logical flow for a learner.
    """,
)

root_agent = content_builder