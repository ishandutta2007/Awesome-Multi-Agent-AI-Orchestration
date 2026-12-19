import urllib.request
import json

# Search for additional repos
additional_repos = [
    'open-multi-agent/open-multi-agent',
    'strands-agents/sdk',
    'agent-ops/agent-orchestrator',
    'paradev/paradev',
    'rocketride/rocketride',
    'meirwah/awesome-workflow-engines',
    'durable-workflow/ai'
]

for r in additional_repos:
    try:
        url = f'https://api.github.com/repos/{r}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        data = json.loads(urllib.request.urlopen(req).read())
        print(f'{r}: {data["stargazers_count"]}')
    except Exception as e:
        print(f'{r}: ERROR - {e}')