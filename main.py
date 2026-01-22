
from openai import OpenAI
from dotenv import load_dotenv
import os
from mistralai import Mistral

load_dotenv()

openai = False
mistral = True

if openai:
    ##OpenAI API Demo
    OPENAI_KEY = os.getenv('OPENAI_API_KEY')

    client = OpenAI(api_key= OPENAI_KEY)


    #Sending a Query through OpenAI API Chat completions
    response = client.chat.completions.create(
        model = 'gpt-4o',
        messages=[{"role": "user",
                    "content": "Hi, Can you tell me a good thought?"}]

    )
    #Getting the resposnses
    print(response.choices[0].message.content)

if mistral:
    ## Mistral API Demo
    Mistral_API_Key = os.getenv('Mistral_API_KEY')

    mistral = Mistral(api_key=Mistral_API_Key)

    response = mistral.chat.complete(
        model = 'mistral-small-latest',
        messages=[{"role":"user","content":"Hi, Can you tell me a good thought?"}],
        stream=False
    )

    print(response.choices[0].message.content)

    
    # Asking a question with a context using a prompt template
    prompt_template = '''
'''


