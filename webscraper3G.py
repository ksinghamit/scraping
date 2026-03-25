from urllib.request import urlopen
from bs4 import BeautifulSoup
from urllib.error import HTTPError
import requests
import random

# User agents being used as a random from the list

userAgents =[
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0',
'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 OPR/126.0.0.0 (Edition Campaign 34)',
'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
'Mozilla/5.0 (Macintosh; Intel Mac OS X 14.4; rv:145.0) Gecko/20100101 Firefox/145.0',
'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Safari/605.1.15',
'Mozilla/5.0 (Macintosh; Intel Mac OS X 14_4_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 OPR/126.0.0.0',
'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
'Mozilla/5.0 (X11; Linux i686; rv:124.0) Gecko/20100101 Firefox/145.0',
'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:145.0) Gecko/20100101 Firefox/145.0']


url3='https://httpbin.org'


# get a random useragent
rando_user = random.choice(userAgents)

try:
    #send http GET request
    html = requests.get(url3, headers={'User-Agent': rando_user})
    # print(rando_user)
    
except HTTPError as e:
    print(f"HTTP Server error!!!\n{e}")
    
except URLError as e:
    print("Server was not found!")
    
except AttributeError as e:
    print("Attribute Error!")
    
else:
    # print(html.text)
    # parse page with beautifulsoup
    bs = BeautifulSoup(html.text,'lxml')
    #print title page 
    title = bs.title
    if title:
        print(title)
    else:
        print("No title found!")