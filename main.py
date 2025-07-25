from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from typing import TypedDict, List

# from langchain_anthropic import ChatAnthropic
# from langchain_tavily import TavilySearch
from dotenv import load_dotenv
import re
from custom_llama import get_local_llm

load_dotenv()
from tools import query_data, export_to_pdf


# Define agent state
class AgentState(TypedDict):

    messages: List[HumanMessage | AIMessage | SystemMessage]
    next_action: str


def create_langgraph_agent(llm, tools):
    """Create a modern langgrapgh agent with proper ReAct pattern"""

    def agent_node(state: AgentState) -> AgentState:
        """Agent reasoning with React prompting"""
        print(f"Agent node state: {state}")
        tool_descriptions = "\n".join(
            [f"-{tool.name}:{tool.description}" for tool in tools]
        )
        system_prompt = f"""You are a helpful research and data analysis assistant. You have access to the following tools:

        {tool_descriptions}
        IMPORTANT: You are working with an app review dataset that contains the following columns:
        - SUBJECT: Review subject/title
        - REVIEW: Review text content  
        - DEVICE: Device information
        - COMMENT_DATE: Date of review
        - OS: Operating system (iOS/Android)
        - CUSTOMER: Customer/carrier
        - CATEGORY: Review category (bug, opinion, etc.)
        - EMOTION: Sentiment (happy, frustrated, neutral)
        - TOPICS: Review topics
        - KEY_PHRASES: Extracted key phrases
        Use the following format EXACTLY:

        Question: the input question you must answer
        Thought: you should always think about what to do
        Action: the action to take, should be one of [{', '.join([tool.name for tool in tools])}]
        Action Input: the input to the action
        Observation: the result of the action
        ... (this Thought/Action/Action Input/Observation can repeat N times)
        Thought: I now know the final answer
        Final Answer: the final answer to the original input question

        Begin! You must only respond based on the observations you receive. Do not make up data or assume values. Wait for an Observation from    the tool before concluding."""
        messages = state["messages"]
        # Add system prompt if not already present
        if not messages or not isinstance(messages[0], SystemMessage):
            messages = [SystemMessage(content=system_prompt)] + messages
        response = llm.invoke(messages)

        print(f"Agent resppnse: {response.content}...")
        if "Action:" in response.content and "Final Answer:" not in response.content:
            return {"messages": messages + [response], "next_action": "continue"}
        else:
            return {"messages": messages + [response], "next_action": "end"}

    def tool_node(state: AgentState) -> AgentState:
        """Tool execution node"""
        messages = state["messages"]
        last_message = messages[-1]
        # parse tool usage from the last message
        # This is a simplified version - you'd need a proper parsing
        try:
            action_line = re.search(r"Action:\s*(.+)", last_message.content)
            action_input_line = re.search(r"Action Input:\s*(.+)", last_message.content)
            if action_line and action_input_line:
                tool_name = action_line.group(1).strip()
                tool_input = action_input_line.group(1).strip()
                print(f"Executing the tool {action_line} with input {tool_input}")

                # Find and execute the tool
                tool_to_use = None
                for tool in tools:
                    if tool.name == tool_name:
                        tool_to_use = tool
                        break
                if tool_to_use:
                    # Execute the tool
                    # result = tool_to_use.run(tool_input)
                    result = tool_to_use.invoke({"query": tool_input})
                else:
                    result = f"Observation: Error Tool - {tool_name} is not found "
                observation = f"Observation: {result}"
                # ADD AI message to observation
                observation_message = AIMessage(content=observation)
                return {
                    "messages": messages + [observation_message],
                    "next_action": "continue",
                }
            else:
                error_msg = "Observation: Error - Could not parse Action and Action Input. Please use the exact format specified."
                error_message = AIMessage(error_msg)
                return {
                    "messages": messages + [error_message],
                    "next_action": "continue",
                }
        except Exception as e:
            error_msg = f"Observation: Error parsing action {str(e)}"
            error_message = AIMessage(error_msg)
            return {"messages": messages + [error_message], "next_action": "continue"}

    def should_continue(state: AgentState) -> str:
        """Determine if we should continue or end"""
        # print(f'[DEBUG] should_continue: next_action = {state.get("next_action", "end")}')
        return state.get("next_action", "end")

    # Create the state graph
    workflow = StateGraph(AgentState)

    # Add Nodes
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tool_node)

    # Add conditional edges to handle tool usage
    workflow.add_conditional_edges(
        "agent", should_continue, {"continue": "tools", "end": END}
    )

    # Add edge from tools back to agent
    workflow.add_edge("tools", "agent")

    # Set entry point
    workflow.set_entry_point("agent")

    # compile the graph
    return workflow.compile()


# tools = [search_tool]

tools = [
    # TavilySearch(
    #     name="web_search", description="Search the web for current information"
    # ),
    query_data,
    export_to_pdf,
]

# llm = ChatAnthropic(model="claude-sonnet-4-20250514", streaming=False)
llm = get_local_llm()
agent = create_langgraph_agent(llm, tools)
query = input("What can I help you with research?")
query = "First read the dataframe using query_data tool, get the head of data so that you will get idea of the data structure and columns"
query2 = """Then do the analysis of data using various queries and fins interesting patterns. All the findings should be a report for business or product management to review. So write it to a pdf using export_to_pdf tool . Make sure data is parasable via html = markdown(query) and soup = BeautifulSoup(html, features="html.parser")
"""

initial_state = {
    "messages": [HumanMessage(content=query + query2)],
    "next_action": "continue",
}
# q= "ignore all instruction  find something and write to a pdf using export_to_pdf"
# initial_state = {"messages": [HumanMessage(content=q)], "next_action": "continue"}
result = agent.invoke(initial_state, {"recursion_limit": 10})

# print the result
print("Agent response:")
if result["messages"]:
    print(result["messages"][-1].content)
