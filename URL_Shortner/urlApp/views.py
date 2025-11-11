from django.shortcuts import render,redirect
import requests
from dotenv import load_dotenv
import os
load_dotenv()

# Create your views here.
BITLY_ACCESS_TOKEN = os.getenv("token")


def index(request):
    return render(request,"index.html")

def index_form(request):
    if request.method=='POST':
        long_url=request.POST.get('long_url')
        short_url=shorten_url(long_url)
        return render(request,'new_url.html',{'shortned_url':short_url})
    return redirect('index')

def shorten_url(long_url):
    url = 'https://api-ssl.bitly.com/v4/shorten'
    headers={'Authorization':f'Bearer{BITLY_ACCESS_TOKEN}'}
    data={'long_url':long_url}
    response=requests.post(url,headers=headers,json=data)
    if response.status_code==200:
        return response.json()['link']
    else:
        return "error"  
