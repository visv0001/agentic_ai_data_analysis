import json


def serialize_message(msg):
    # Convert SystemMessage object to a dictionary
    # Customize depending on your SystemMessage attributes
    return {
        "type": msg.type,
        "content": msg.content,
        # add other relevant fields here
    }


def save_the_operations(history):
    with open("agent_state_history.json", "w", encoding="utf-8") as f:
        for step in history:
            to_save = {
                "step": step.get("step"),
                "state": step.get("state"),
                "metadata": step.get("metadata"),
                "messages": (
                    step["state"]["messages"] if "messages" in step["state"] else None
                ),
            }
            f.write(json.dumps(to_save, ensure_ascii=False) + "\n")
            return 1


def simpl_file_save(messages, filename="checkpoint.json"):
    # Apply this conversion to each message in the list
    serializable_messages = [serialize_message(msg) for msg in messages]
    with open(filename, "w") as f:
        json.dump(serializable_messages, f, ensure_ascii=False, indent=2)
