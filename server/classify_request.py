from llm_errors import MalformedReplyError
import json
from llm import send_message
from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError

SCHEME_PROMPT = """You sort messages for the neighbour tool request library. Read each message and give each one a category, urgency level and next action to take.
                    "Don't add anything extra or include any markdown code fences. Only respond with valid JSON. Don't add any explanation before or after the JSON
                    Use exactly this shape:

                    {
                    "category": "borrow_request | return_notice | damage_report | membership_question | other",
                    "urgency": "low | medium | high",
                    "next_action": "approve_loan | schedule_pickup | escalate_to_staff | send_info_packet | no_action_needed"
                    }"""

SETTINGS = {"temperature": 0, "top_p": 0.1}


class Classification(BaseModel):
    model_config = ConfigDict(strict=True)

    category: Literal["borrow_request", "return_notice", "damage_report", "membership_question", "other"]
    urgency: Literal["low", "medium", "high"]
    next_action: Literal["approve_loan", "schedule_pickup", "escalate_to_staff", "send_info_packet", "no_action_needed"]


def parse_and_check(text):
    item = json.loads(text)
    Classification.model_validate(item)
    return item

async def classify_request(message):

    messages = [{"role": "user", "content": message}]

    attempt = await send_message(
        system =SCHEME_PROMPT,
        messages = messages,
        **SETTINGS
    )

    try:
        return parse_and_check(attempt["content"]) 
    except (ValidationError, json.JSONDecodeError) as err:
        print(f"bad reply, {err}, trying again")

    attempt_two = await send_message(
        system = SCHEME_PROMPT,
        messages= [*messages,
                   {"role": "assistant", "content": attempt["content"]},
                   {"role": "user", "content": "Your response was not a valid JSON in the required shape. Try again using the correct JSON object shape"}
                   ],
        **SETTINGS
    )
    try:
        return parse_and_check(attempt_two["content"])
    except (ValidationError, json.JSONDecodeError):
        raise MalformedReplyError