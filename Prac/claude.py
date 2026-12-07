import os 
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage

load_dotenv()

os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")

INBOX = {
    1 : {"from":"user1@example.com", "subject":"Meeting Reminder", "body":"Don't forget our meeting at 10 AM."},
    2 : {"from":"user2@example.com", "subject":"Project Update", "body":"Here is the latest update on the project."},
    3 : {"from":"user3@example.com", "subject":"Feedback Request", "body":"We'd like to get your feedback on the new design."},
    4 : {"from":"user4@example.com", "subject":"Welcome Aboard", "body":"Welcome to our team!"}
}
SENT = []

kb = {
    "black hole": "A black hole is a region of spacetime where gravity is so strong that nothing, not even light, can escape from it.",
    "quantum entanglement": "Quantum entanglement is a physical phenomenon that occurs when pairs or groups of particles are generated, interact, or share spatial proximity.",
    "machine learning": "Machine learning is a subset of artificial intelligence that involves the use of algorithms and statistical models to enable computers to improve their performance on a task through experience."
}

@tool
def read_email_tool(email_id:int):
    """
    Read an email by its ID.
    """
    email = INBOX.get(email_id)
    if not email :
        return "No email with such id"
    return {"from":email['from'], "subject":email['subject'], "body":email['body']}

@tool
def send_email_tool(to:str, subject:str, body:str)->str:
    """
    Send an email.
    """
    SENT.append({"to":to, "subject":subject, "body":body})
    return f"Sent email to {to} with subject '{subject}' and body '{body}'"

@tool
def kb(query:str)->str:
    """
    Query the knowledge base.
    """
    hits = [text for key,text in kb.items() if key in query]
    return "\n".join(hits) if hits else "NO MATCH FOUND"

model = create_agent(
    model="mistral-medium-latest",
    tools=[read_email_tool, send_email_tool, kb],
    system_prompt="You are a useful agent"
)
response = model.invoke({"messages":[HumanMessage(content="Tell me about quantum entanglement.")]})
print(response["messages"][-1].content)
