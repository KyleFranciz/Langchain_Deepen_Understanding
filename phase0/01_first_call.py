import asyncio
import os

from anthropic import AsyncAnthropic

# client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
client = AsyncAnthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
MODEL = "claude-haiku-4-5"
messages = [
    {"role": "user", "content": "This is the first test message"}
]  # example question


# function to structure messages to add to chat history
def get_user_message() -> dict[str, str]:
    message = input()

    # makes sure that the response isn't blank
    while message.strip() == "":
        print("Please enter a question you want to ask the agent...")
        message = input()
    messages_dict = {"role": "user", "content": message.capitalize()}
    return messages_dict


# TODO: Make a tool for the agent to use


async def test_async(model=MODEL):
    keep_goin = True
    message_history = []  # keep the chat history

    print("Welcome, ask your first message with the agent")
    print("If at anytime you want to leave the chat enter: Q")
    # keep looping till the user wants to end the convo
    while keep_goin:

        message = (
            get_user_message()
        )  # store the message structure as long as it's not empty
        # check the message to see if it's Q, if it is break the loop
        if message.get("content") == "Q":
            break

        # add the message to the global chat history
        message_history.append(message)

        async with client.messages.stream(
            max_tokens=1025,
            messages=message_history,  # pass the chat history to the llm on each run
            model=model,
        ) as stream:
            # async for loop
            async for text in stream.text_stream:
                # each text is streamed until fone
                print(text, end="", flush=True)
            print()

            # final message block is printed
            final_message = await stream.get_final_message()
            print(final_message.to_json)

    print("It was nice chatting with you, until next time :=)")


asyncio.run(test_async())


# async_test(client, messages)

# create the message structure to be sent to claudes api
# message_stream = await client.messages.create(
#     max_tokens=1025,
#     messages=[{"role": "user", "content": "Say hi claude"}],
#     model="claude-haiku-4-5",
#     stream=True,
# )

# for event in message_stream:
#     print(event.message.content)


# loop through the response that we get back from claude
# for message_blocks in message.content:
#     if message_blocks.type == "text":
#         print(message_blocks.text)

# view of the full message object that we get from the llm provider:
# print(message)  # shows the full message
# print(message.content[0].text)  # shows the message content from the llm
# print(
#     f"Input Tokens: {message.usage.input_tokens}, Output Tokens: {message.usage.output_tokens}"
# )  # show the input and output tokens used
# print(f"Reason for stopping: {message.stop_reason}")
