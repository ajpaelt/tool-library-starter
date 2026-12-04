import json


def parse_tool_args(raw):
    try:
        args = json.loads(raw)
    except json.JSONDecodeError:
        return {"error": "Tool arguments were not valid JSON."}
    # Valid JSON isn't always an object ("7", "null"), so don't assume .get exists.
    tool_id = args.get("id") if isinstance(args, dict) else None
    # Some models send the id as a string of digits ("7"). Accept that, but
    # never use int() on anything else: int(7.9) is 7, and int(True) is 1.
    if isinstance(tool_id, str) and tool_id.strip().isdecimal():
        tool_id = int(tool_id)
    # bool is a kind of int in Python (True == 1), so rule it out by name.
    if not isinstance(tool_id, int) or isinstance(tool_id, bool) or tool_id < 1:
        return {"error": "id must be a positive whole number."}
    return {"id": tool_id}


print(parse_tool_args('{"id": 7}'))  # {'id': 7}
print(parse_tool_args('{"id": "7"}'))  # {'id': 7}: a string of digits is accepted
print(parse_tool_args('{"id": -1}'))  # error
print(parse_tool_args("{id: 7}"))  # error: not valid JSON
print(parse_tool_args('{"id": 7.0}'))  # error: json.loads gives the float 7.0, not the int 7
print(parse_tool_args('{"id": true}'))  # error: True is a bool, even though isinstance(True, int) is True