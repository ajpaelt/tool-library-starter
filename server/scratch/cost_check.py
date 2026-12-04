import math


def approx_tokens(text):
    return math.ceil(len(text) / 4)


normal_question = "Is the pressure washer available this weekend?"
pasted_essay = "Tell me about drills. " * 5000

print("normal:", approx_tokens(normal_question), "tokens")
print("pasted:", approx_tokens(pasted_essay), "tokens")

# Your endpoint embeds the question AND sends it to the chat model,
# so the pasted version costs you twice, on every single request.