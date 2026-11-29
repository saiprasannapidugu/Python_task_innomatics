
#Task on post method
from fastapi import FastAPI
from fastapi.requests import Request
app=FastAPI()

fav_places = {
    'hyderabad': 'Biryani - Delicious',
    'bangalore': 'Traffic - Crowded',
    'kerala': 'Boat House - Peaceful',
    'goa': 'Beach - Beautiful',
    'agra': 'Taj Mahal - Love',
    'mumbai': 'Gateway of India - Historical',
    'delhi': 'India Gate - Patriotic',
    'jaipur': 'Hawa Mahal - Royal',
    'chennai': 'Marina Beach - Relaxing',
    'mysore': 'Mysore Palace - Magnificent'
}

@app.get('/')
def home():
    return 'this is home page'

@app.post('/place')
async def places(req:Request):
    form_data=await req.form()
    place=form_data.get('place')
    place=place.lower()
    print(place)
    return fav_places.get(place)

