# import os
# from dotenv import load_dotenv
# from langchain.tools import tool
# from langchain.agents import create_agent

# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")

# @tool
# def get_weather(city:str)->str:
#     """To get the current weather of a city in the world"""
#     return f"The current weather in {city} is too cold and about to snow"

# agent = create_agent(
#     model="mistral-medium-latest",
#     tools=[get_weather],
#     system_prompt="You are a useful assistant"
# )
# res = agent.invoke({"messages":[{"role":"user","content":"What is the current weather in New York?"}]})
# print(res["messages"][-1].content) 
#-------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from langchain.tools import tool
# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")

# model = init_chat_model("mistral-medium-latest")

# @tool
# def get_weather(city:str)->str:
#     """To get the current weather of a city in the world"""
#     return f"The current weather in {city} is too cold and about to snow"

# tooled_model = model.bind_tools([get_weather])
# print(tooled_model.invoke("What is the current weather in New York?"))

#-------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.messages import AIMessage,HumanMessage,ToolMessage,SystemMessage
# from langchain.chat_models import init_chat_model
# load_dotenv()

# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")
# model = init_chat_model("mistral-medium-latest")
# messages = [
#     SystemMessage(content = "You are a space assistant."),
#     HumanMessage(content = "What is the weather like in New York?"),
#     AIMessage(content="User is asking to know the weather",tool_calls=[{"name":"get_weather","args":{"city":"New York"},"id":"1"}]),
#     ToolMessage(content="The weather in New York is about to snow",tool_call_id="1"),

# ]
# model_response = model.invoke(messages)
# print(model_response.content)

#-------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from pydantic import BaseModel,Field

# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")
# model = init_chat_model("mistral-medium-latest")

# class actor(BaseModel):
#     name:str = Field(description = "Name of the actor")
#     age:int = Field(description = "Age of the actor")
#     gender:str = Field(description = "Gender of the actor")

# class Movie(BaseModel):
#     name:str = Field(description = "Name of the movie")
#     year:int = Field(description = "Year the movie was released")
#     rating:float = Field(description = "Rating of the movie out of 10")
#     actors:list[actor] = Field(description = "List of actors in the movie")
#     budget:float = Field(description="The money in crores in which the movie was taken")

# modell = model.with_structured_output(Movie)
# response = modell.invoke("Tell me about 96 Movie")
# print(response)

#-------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from typing_extensions import TypedDict,Annotated

# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")
# model = init_chat_model("mistral-medium-latest")

# class actor(TypedDict):
#     name : Annotated[str,...,"Name of the actor"]
#     age : Annotated[int,...,"Age of the actor"]
#     gender : Annotated[str,...,"Gender of the actor"]

# class Movie(TypedDict):
#     name : Annotated[str,...,"Name of the movie"]
#     year : Annotated[int,...,"Year the movie was released"]
#     rating : Annotated[float,...,"Rating of the movie out of 10"]
#     actors : Annotated[list[actor],...,"List of actors in the movie"]
#     budget : Annotated[float,...,"The money in crores in which the movie was taken"]

# modell = model.with_structured_output(Movie)
# response = modell.invoke("Tell me about 96 Movie")
# print(response)

#-------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from dataclasses import dataclass

# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")
# model = init_chat_model("mistral-medium-latest")

# @dataclass
# class actor():
#     name:str 
#     age:int 
#     gender:str 

# @dataclass
# class Movie():
#     name:str 
#     year:int 
#     rating:float 
#     actors:list[actor] 
#     budget:float

# modell = model.with_structured_output(Movie)
# response = modell.invoke("Tell me about 96 Movie")
# print(response)

#-------------------------------------------------------------------------------------------------------------------------------------
# import os
# from dotenv import load_dotenv
# from langchain.agents import create_agent
# from langchain.agents.middleware import SummarizationMiddleware
# from langgraph.checkpoint.memory import InMemorySaver
# from langchain.messages import HumanMessage

# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")
# model = create_agent(
#     model="mistral-medium-latest",
#     tools=[],
#     checkpointer=InMemorySaver(),
#     system_prompt="You are a useful assistant",
#     middleware=[SummarizationMiddleware(
#         model="mistral-medium-latest",
#         trigger=("messages",7),
#         keep=("messages",3)
#     )]
# )

# config = {"configurable":{"thread_id":"1"}}

# questions = [
#     "What is 25 + 35?",
#     "What is 100 - 45?",
#     "What is 12 * 8?",
#     "What is 144 / 12?",
#     "What is the square of 15?",
#     "What is the cube of 4?",
#     "What is 20 percent of 250?",
#     "What is the average of 10, 20, 30, 40 and 50?",
#     "If a pen costs Rs. 15, how much do 8 pens cost?",
#     "What is the remainder when 57 is divided by 5?"
# ]

# for q in questions:
#     res = model.invoke({"messages":[HumanMessage(content=q)]},config)
#     print(res["messages"])

#--------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.agents import create_agent
# from langchain.agents.middleware import HumanInTheLoopMiddleware
# from langgraph.checkpoint.memory import InMemorySaver
# from langchain.messages import HumanMessage
# from langgraph.types import Command
# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")

# def read_mail(id:str)->str:
#     """This tool is to read the mail"""
#     return f"The {id} mail is read"

# def send_mail(id:str,subject:str,body:str)->str:
#     """This tool is to send the mail"""
#     return f"The {body} with subject:{subject} is sent to {id}"

# model = create_agent(
#     model="mistral-medium-latest",
#     tools=[read_mail,send_mail],
#     checkpointer=InMemorySaver(),
#     middleware=[HumanInTheLoopMiddleware(
#         interrupt_on={
#             "read_mail":False,
#             "send_mail":{
#                 "allowed_decisions":["approve","edit","reject"]
#             }
#         }
#     )]
# )
# config = {"configurable":{"thread_id":"1"}}
# res = model.invoke({"messages":[HumanMessage(content=" send a mail to john@gmail.com with subject:Meeting and body:Let's meet tomorrow at 10 AM")]}, config)
# print(res)

# if "__interrupt__" in res:
#     result = model.invoke(Command(resume={"decisions":[{"type":"approve"}]}),config)
#     print()
#     print(result['messages'][-1].content)

#--------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from langgraph.graph import StateGraph,START,END
# from langgraph.graph.message import add_messages
# from typing_extensions import TypedDict,Annotated
# from langchain.messages import HumanMessage

# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")

# class state(TypedDict):
#     messages: Annotated[list, add_messages]

# model = init_chat_model("mistral-medium-latest")

# def chatbot(state:state):
#     return {"messages" : [model.invoke(state["messages"])]}

# agent = StateGraph(state)
# agent.add_node("bot",chatbot)
# agent.add_edge(START,"bot")
# agent.add_edge("bot",END)

# modell = agent.compile()
# res = modell.invoke({"messages": [HumanMessage(content="do you remember the last question I asked you?")]})
# print(res["messages"][-1].content)

#--------------------------------------------------------------------------------------------------------------------------------------

# import os
# from dotenv import load_dotenv
# from langchain.chat_models import init_chat_model
# from langgraph.graph import StateGraph,START,END
# from langgraph.graph.message import add_messages
# from typing_extensions import TypedDict,Annotated
# from langgraph.prebuilt import ToolNode,tools_condition
# from langchain.messages import HumanMessage

# load_dotenv()
# os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")

# class state(TypedDict) :
#     messages : Annotated[list,add_messages]

# def multiply(a:int,b:int)->int:
#     """Multiplication of the numbers
#         Args:
#             a : The first number to multiply
#             b : The second number to multiply
#         Result : multiplied result """
#     return a*b

# def divide(a:int,b:int)->int:
#     """Division of the numbers
#         Args:
#             a : The first number to Division
#             b : The second number to Division
#         Result : Divided result """
#     return a/b

# model = init_chat_model("mistral-medium-latest")
# tooled_model = model.bind_tools([multiply,divide])

# def chatbot(state:state):
#     return {"messages" : [tooled_model.invoke(state["messages"])]}

# graph = StateGraph(state)
# graph.add_node("bot",chatbot)
# graph.add_node("tools",ToolNode([multiply,divide]))
# graph.add_edge(START,"bot")
# graph.add_conditional_edges("bot",tools_condition)
# graph.add_edge("tools","bot")

# react = graph.compile()
# res = react.invoke({"messages":HumanMessage("What is 5 multipled 5 and the result divided by 10")})
# print(res["messages"][-1].content)