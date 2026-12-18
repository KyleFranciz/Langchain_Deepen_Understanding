import asyncio
import os
from datetime import datetime

from anthropic import AsyncAnthropic, beta_tool

# NOTE: Initialize the async client globally
# client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
client = AsyncAnthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)  # async client for anthropic

# model I went with to minimize costs
MODEL = "claude-haiku-4-5"

# dummy example message
messages = [
    {"role": "user", "content": "This is the first test message"}
]  # example question


# function to structure messages to add to chat history
def get_user_message() -> dict[str, str]:
    message = input()  # get user message

    # makes sure that the response isn't blank
    while message.strip() == "":
        print("Please enter a question you want to ask the agent...")
        message = input()
    # store the response while its not empty
    messages_dict = {"role": "user", "content": message.capitalize()}
    return messages_dict


# function to store the agent message
def store_agent_message(agent_output: str) -> dict[str, str]:
    return {"role": "assistant", "content": agent_output}


# TODO: Make a tool for the agent to use
@beta_tool
def get_current_time():
    """Get the current time if the user asks about the time

    Args:
        None.

    Returns:
        A string of the current time in this format "%H:%M:%S"
    """

    # get the current time
    time_right_now = datetime.now()
    # stringify and format the time
    final_time = time_right_now.strftime("%H:%M:%S")
    # return formatted time
    return {"time": final_time}


# async function to test chatbot loop
async def test_async_loop(model=MODEL):
    keep_goin = True
    message_history = []  # keep the chat history in a global history
    # NOTE: If there was a database we would pull in the chat history instead and add to the db

    print("Welcome, ask your first message with the agent")
    print("If at anytime you want to leave the chat enter: Q")
    # keep looping till the user wants to end the convo
    while keep_goin:
        # store the user input and message structure as long as it's not empty
        message = get_user_message()

        # check the message to see if it's Q, if it is break the loop and quit
        if message.get("content") == "Q":
            break

        # add the message to the global chat history
        message_history.append(message)

        # start of async await stream to get the live messages back streamed
        async with client.messages.stream(
            max_tokens=1025,
            messages=message_history,  # pass the chat history to the llm on each run
            tools=[get_current_time.to_dict()],
            model=model,
        ) as stream:
            # async for loop
            async for text in stream.text_stream:
                # each text is streamed until fone
                print(text, end="", flush=True)
            print()

            # get the final message block with the different message breakdown
            final_message = await stream.get_final_message()
            # create an empty string to house the whole output (might be a more impressive way to house the response)
            assistant_text = "".join(
                block.text for block in final_message.content if block.type == "text"
            )
            # add the agents message that was generated in the final response
            message_history.append(store_agent_message(assistant_text))

            # check to see if there was a tool request to be used
            # next - first instance of "tool_used" is then stored and the loop stops once its found
            tool_used = next(
                (block for block in final_message.content if block.type == "tool_use"),
                None,
            )
            # ^ NOTE: first block that matches is stored, if None that value gets stored

            # if there is a tool being used
            if tool_used is not None:
                # print the tool that was requested
                print("Tool Requested: ", tool_used.name)
                # if its the "get_current_time" tool call the func
                if tool_used.name == "get_current_time":
                    # call the function to get the time
                    tool_results: dict[str] = get_current_time.func()
                    # print the result
                    print(
                        "Time: ", tool_results.get("time")
                    )  # from the dict get the "time" to display

            # print(final_message.to_json())

    # message for when the convo is done
    print("It was nice chatting with you, until next time :=)")


asyncio.run(test_async_loop())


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
