import urllib.request
import json

# Search for fixie
url = 'https://api.github.com/search/repositories?q=fixie+ai+agents'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
items = json.loads(urllib.request.urlopen(req).read())['items']
for i in items[:5]:
    print(f"{i['full_name']}: {i['stargazers_count']}")

print("---")

# Search for relevance ai
url = 'https://api.github.com/search/repositories?q=relevance+ai'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
items = json.loads(urllib.request.urlopen(req).read())['items']
for i in items[:5]:
    print(f"{i['full_name']}: {i['stargazers_count']}")

print("---")

# Search for stack ai
url = 'https://api.github.com/search/repositories?q=stack+ai+agents'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
items = json.loads(urllib.request.urlopen(req).read())['items']
for i in items[:5]:
    print(f"{i['full_name']}: {i['stargazers_count']}")