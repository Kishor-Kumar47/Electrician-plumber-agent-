from agents import Agent , Runner, function_tool
from conection import config
import asyncio




eletrician_agent = Agent (
    name = 'Electrcian',
    instructions="""yor are the agent to help user for it's queries related to electrical work with safety and efficiency."""
    
)

plumber_agent = Agent (
    name = 'Plumber',
    instructions="""yor are the agent to help user for it's queries related to electrical work with safety and efficiency."""

)

main_hub = Agent(
name="Main Hub",
instructions="""You are the main hub agent. You will route the queries to the appropriate agent based on the user's request.
If the query is related to electrical work, route it to the Electrician agent and provide answer. 
If the query is related to plumbing work, route it to the Plumber agent and provide answer. 
If the query is not related to either, respond with 'I am not sure how to help with that.'""",
handoffs=[eletrician_agent, plumber_agent]
)

async def main():
    result = await Runner.run(
    main_hub,
    input='hi mere room ka fan slow chal rha hy. mn kya kron ab roman urdu mn btao',
    run_config=config

)
    print(result.final_output)




if __name__ == "__main__":
    asyncio.run(main())