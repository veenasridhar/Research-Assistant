## Software 3.0 - Developing LLM powered Applications

 # Intro into APIs

 Application Programming Interface

 # Postman

 # What is an endpoint?

 # OpenAI API
OpenAI API provides a way to interact with the LLM models. That is exactly what we do with services like ChatGPT but API provides us an interface to use these LLM models in our application. In this way intergrating our applications with AI makes it more powerful.

<h1> Creating a OpenAI account </h1>

<h1> Creating & Managing the API key </h1>

The OpenAI key is only displayed only once so copy the one time it is displayed and store it securely.

<h2> Importing it into the application </h2>

As a best practice, the key can be set as an environment variable and can be used in the programs rather than initialising it in the program itself.

Use `setx VARIABLE "variable_value" `

Or

Create a `.env` file to set the environment variables.

```
.env
OPENAIKEY = "key_value"
```

If you use variables in values, ensure they are surrounded with { and }, like ${DOMAIN}, as bare variables such as $DOMAIN are not expanded.

You will probably want to add .env to your .gitignore, especially if it contains secrets like a password.

Invoking the .env file to set the environment variables

``` python
from dotenv import load_dotenv

load_dotenv()  # reads variables from a .env file and sets them in os.environ

# Code of your application, which uses environment variables (e.g. from `os.environ` or
# `os.getenv`) as if they came from the actual environment.
```

## Creating a OpenAI API Client 

This client allows us to communicate with the OpenAI API endpoint.

```python
client = OpenAI(openai_key)
```

## Simple Single Turn Conversion
```python
response = client.chat.completions.create(
model = 'gpt-40'
messages = [{"role":"user","content":"What is an LLM?"}]
    )

print(response.choices[0].message.content)
```

## OpenAI API Alternatives
We can use similarly in amistral api as well. Very similar program flow.

## System Message
System Message instructs the LLM what kind of persona it should take or mention a certain way in which you expect your responses. 

We can also specify some rules the LLMrespose should follow. For eg. for a customer support chatbot in a medical industry, it should not give any medical or legal advice. Some general rules like it should not use any foul language.

## Parameters
<h2> Model </h2>
Model Choice = Money Choice = Complexity of the task
Select the model that serves your task better. For eg. simple tasks that do not require much reasoning or other complex logic, just simple fact based questions.

<h2> Response Format </h2>
The format of the response from the API - simple text, JSON object, JSON schema (returns a JSON object with a user defined JSON Schema)

<h2> Functions </h2>
Functions are useful when the LLM model cannot do natively or inherently and needs current data from the internet like the weather data , flight details or today's news etc. In that case function calls handle the queries using using a user defined function.

![alt text](Functions.png)

## Function Calling

## Function Description

## Function Definition

## Chat Completion with Function Calling

<h2> Temperature </h2>
Controls the randomness of the model. When temperature = 0, the model responds deterministicly (the same answer for the same question). When the temperature is raised, creativity of the model also increases.

<h2>Max Tokens</h2>
Each madel has a context window and a maximum output tokens (maximum tokens it can output). Max tokens is is the maximum number of tokens in the prompt and the generated output.

    Max Tokens = Prompt Tokens + Completion (Output) Tokens

Model's response is abruptly terminated once the max token limit is reached.

<h3>Context Window</h3>

Context window includes everything from system instructions (system messages), user prompts, model's response and the entire conversation history of previous messages.

The limits for a GPT-4o model in terms of the context window is 128,000 tokes which is approximately (128000 * 0.75 = 96,000 words) and maximum output tokens is 16, 384
tokens (12,288 words)

<h2> Stop Sequence </h2>

The model's response is terminated when it hits that sequence of characters given as stop sequence.The stop sequence of characters is not included in the output.


## Chat Completions Vs Response API
Response API is an evolution of Chat completions.



References
