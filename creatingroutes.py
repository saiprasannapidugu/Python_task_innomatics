from fastapi import FastAPI
from fastapi.responses import HTMLResponse

#in fastapi to define the routes we need fastapi object
#define routes
#every route will have a function

app=FastAPI()

#get,post,put,patch,delete
#if you want to create a route that handles a get request you try to call get method from app object

#FastAPI().get(path)
@app.get('/')
def home():
    return 'This is home page'
# @app.get('/perfume')
# def charminar():
#     return 'welcome to charminar'

# @app.get('/response')
# def handleresponse():
#     return HTMLResponse("""<h1>Welcome to html response</h1>
#     <a href='http://www.amazon.in' target='_blank'>Amazon</a>""")

@app.get('/TajMahal')
def tajmahal():
    return "I like it because of its beautiful architecture and symbol of love"

@app.get('/Goa')
def goa():
    return 'I like it because of its beautiful beaches and fun atmosphere'

@app.get('/Manali')
def manali():
    return 'I like it because of its snow-covered mountains and pleasant weather'

@app.get('/Kerala')
def kerala():
    return 'I like it because of its greenery, backwaters and peaceful nature'

@app.get('/Jaipur')
def jaipur():
    return 'I like it because of its royal palaces and colourful culture'

@app.get('/Mysore')
def mysore():
    return 'I like it because of its beautiful palace and rich heritage'

@app.get('/Ooty')
def ooty():
    return 'I like it because of its cool climate and tea gardens.'

@app.get('/Varanasi')
def varanasi():
    return 'I like it because of its spiritual atmosphere and ancient temples'

@app.get('/Darjeeling')
def darjeeling():
    return 'I like it because of its tea plantations and mountain views'

@app.get('/Andaman')
def andaman():
    return HTMLResponse('<h1>I like them because of their crystal-clear water and beautiful beaches</h1>')


