import urllib.request
import json

repos = [
    'crewAIInc/crewAI',
    'microsoft/autogen',
    'langchain-ai/langgraph',
    'temporalio/temporal',
    'inngest/inngest',
    'langgenius/dify',
    'stack-ai/stack',
    'relevance-ai/relevance-ai',
    'fixie-ai/fixie',
    'conductor-oss/conductor',
    'dapr/dapr',
    'google/adk-python',
    'openai/agents-sdk',
    'microsoft/semantic-kernel',
    'mastra-ai/mastra',
    'phidatahq/phidata',
    'pydantic/pydantic-ai',
    'simstudioai/sim',
    'ruflolabs/ruflo',
    'n8n-io/n8n',
    'eigent-ai/eigent'
]

for r in repos:
    try:
        url = f'https://api.github.com/repos/{r}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        data = json.loads(urllib.request.urlopen(req).read())
        print(f'{r}: {data["stargazers_count"]}')
    except Exception as e:
        print(f'{r}: ERROR - {e}')