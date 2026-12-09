# TODO: ADD IN HF_TOKEN TO ENV FILE
from transformers import (
    pipeline,
)  # need to login to an account to get higher rate limits on some models

# this channels a community model for text generation
generator = pipeline(task="text-generation", model="openai-community/gpt2")
# the text generator extends the sentence for 30 more tokens
print(generator("the secret to baking good cake is", max_new_tokens=30))
