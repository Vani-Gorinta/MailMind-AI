from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from prompts import ROUTER_PROMPT, EMAIL_PROMPT, REPLY_PROMPT, CATEGORY_PROMPT
from email_tools import parse_json, validate_action, validate_email, validate_category

def _ask(llm, system, user):
    json_llm = llm.bind(format="json")
    response = json_llm.invoke([
        SystemMessage(content=system),
        HumanMessage(content=user)
    ])
    return parse_json(response.content)

def run_agent(user_text, selected_action="Auto-detect task", tone="Professional", model="llama3.2"):
    if not user_text or not user_text.strip():
        raise ValueError("Please enter a message or instruction.")
    llm = ChatOllama(model=model, temperature=0.2)

    if selected_action == "Auto-detect task":
        route = _ask(llm, ROUTER_PROMPT, user_text)
        action = route.get("action", "")
        if action not in ["Generate Email", "Suggest Reply", "Categorize Email", "Clarification"]:
            raise ValueError("The model returned an unsupported action. Please retry or select an action manually.")
    else:
        action = selected_action

    if action == "Generate Email":
        data = _ask(llm, EMAIL_PROMPT, f"Instruction: {user_text}\nTone: {tone}")
        return {"action": action, **validate_email(data)}
    if action == "Suggest Reply":
        data = _ask(llm, REPLY_PROMPT, f"Incoming email:\n{user_text}\nTone: {tone}")
        return {"action": action, **validate_email(data)}
    if action == "Categorize Email":
        data = _ask(llm, CATEGORY_PROMPT, user_text)
        return {"action": action, **validate_category(data)}
    if action == "Clarification":
        return {"action": action, "message": "Please clarify whether you want to write a new email, reply to an email, or categorize a message."}
    raise ValueError("Unsupported action selected.")
