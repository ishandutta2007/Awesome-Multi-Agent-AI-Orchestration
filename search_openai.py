import urllib.request
import json

url = 'https://api.github.com/search/repositories?q=agents+sdk+openai'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
items = json.loads(urllib.request.urlopen(req).read())['items']
for i in items[:5]:
    print(f"{i['full_name']}: {i['stargazers_count']}")