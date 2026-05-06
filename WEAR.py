import requests 
import pandas as pd

openAPIKey = '383f81194758bb1d60d1d877c5429957'
base_url = 'http://api.openweathermap.org/data/2.5/weather?'

def get_weather_info(city):
    
    weather_url = f'{base_url}q={city}&appid={openAPIKey}&units=metric'

    response = requests.get(weather_url)

    if response.status_code == 200:
        weather_data = response.json()

        main_weather_conditions = {'Sky Condition' : weather_data['weather'][0]['main'],
                          'Temperature': weather_data['main']['temp'],
                          'Feels Like' : weather_data['main']['feels_like'],
                          'Humidity' : weather_data['main']['humidity'],
                         'Wind Speed': weather_data['wind']['speed']}
        mwc_df = pd.DataFrame(main_weather_conditions, index =[0])
        return mwc_df

    else:
        print('Failed to retrieve data')
        return None
        
        

def wear(wdf):

    #High Temperature
    if wdf.loc[0,'Temperature'] >= 28:
        if wdf.loc[0,'Humidity'] > 60:
            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('A loose-fitting moisture-wicking mesh tee, lightweight synthetic shorts, and breathable mesh running shoes. Add a sweat-wicking headband.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A loose-fitting moisture-wicking mesh tee, lightweight synthetic shorts, and waterproof sports sandals. Carry a vented umbrella, avvoid raincoats Use a thin clear PEVA PONCHO if walking.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print('High-visibility performance tank top and shorts. The damp air will make you feel sticky, so minimize fabric-to-skin contact.')

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print('Technical tee + lightweight surgical mask. High humidity makes particulates "heavy," so a breathable mask is better than a thick cloth one.')

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print('Technical joggers (tapered at the ankle to avoid tripping) and lace-up sneakers. Secure any loose items like hats or glasses.')

        elif  36 < wdf.loc[0,'Humidity'] <= 60:
            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('A classic cotton polo or quality T-shirt, linen-blend shorts, and canvas sneakers.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A light nylon windbreaker and quick-dry shorts. A standard umbrella works perfectly here.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print("A lightweight hoodie (if it's on the lower end of Hot) or just a T-shirt. The moisture won't feel oppressive.")

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print("A lightweight cotton-poly blend T-shirt (to stay cool) paired with a breathable N95 or KN95 mask. Since the humidity isn't extreme, a mask won't feel as 'suffocating' as it would at 90% humidity. Add clear lens glasses or sunglasses to keep grit out of your eyes.")

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print("Lightweight technical joggers (tucked into socks or cinched at the ankle) and sturdy, lace-up sneakers. Wear a fitted, short-sleeve 'compression-style' shirt or a snug T-shirt you want zero loose fabric that could catch on debris or be whipped around by high-velocity winds.")


        
        elif  wdf.loc[0,'Humidity'] <= 36:

            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('A heavyweight cotton tee with a flannel shirt (worn open), denim jeans, and suede boots.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A classic denim jacket over a tee. Denim is naturally somewhat wind-resistant and handles light, dry-climate rain well.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print('A cotton-canvas field jacket or "shacket." The dry air makes these conditions feel colder than they are.')

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print("Buff or neck gaiter and a baseball cap.")

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print("A trucker jacket (stiff fabric) and work boots. The weight of the fabric helps in high-wind gusts.")

    #Medium Temperature

    if  15 <= wdf.loc[0,'Temperature'] < 28:
        if wdf.loc[0,'Humidity'] > 60:
            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('A poly-cotton polo shirt, light denim jeans, and leather sneakers.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A hip-length breathable raincoat (with armpit vents), water-resistant trousers, and waterproof Chelsea boots.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print('A lightweight DWR (water-repellent) windbreaker over a tee. The shell keeps the dampness off without causing you to overheat.')

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print('Standard outfit + cloth face mask. High humidity can make the air feel "thick" with smoke.')

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print('A fitted track jacket (zipped up) and sturdy leather boots. Avoid scarves or loose jewelry.')

        elif  36 < wdf.loc[0,'Humidity'] <= 60:
            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('A long-sleeve Jersey tee or a light sweatshirt with denim jeans and sneakers.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A classic trench coat or a mid-weight rain shell and water-resistant leather boots.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print("An Anorak or Harrington jacket. This humidity level is perfect for light 'lifestyle' outerwear.")

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print('An Anorak or Harrington jacket. This humidity level is perfect for light "lifestyle" outerwear, add a light scarf and a baseball cap')

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print("A zip-up hoodie tucked into a denim jacket for a snug, protected fit.")


        
        elif  wdf.loc[0,'Humidity'] <= 36:
            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('A windproof parka with a faux-fur ruff (to protect the face from windburn), insulated mittens, and a full-face balaclava.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A classic denim jacket over a tee. Denim is naturally somewhat wind-resistant and handles light, dry-climate rain well.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print("A cotton-canvas field jacket or 'shacket.' The dry air makes these conditions feel colder than they are.")

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print("Buff or neck gaiter and a baseball cap, along with thin full sleeve tshirts, and joggers")

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print("A trucker jacket (stiff fabric) and work boots. The weight of the fabric helps in high-wind gusts.")

    #Low Temperature


    if wdf.loc[0,'Temperature'] < 15:
        if wdf.loc[0,'Humidity'] > 60:
            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('Merino wool sweater, thermal leggings under trousers, and an insulated synthetic vest.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A full-length waterproof parka with synthetic fill. Waterproof hiking boots with wool socks are mandatory to prevent "wet cold" feet.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print('Hardshell jacket over a synthetic mid-layer. Use waterproof gaiters if walking in deep, wet snow.')

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print('N95 mask (damp cold air traps pollution at head-level) and a high-visibility waterproof shell.')

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print('Insulated coveralls or fitted winter gear. Ensure no loose straps. Heavy-duty waterproof boots.')

        elif  36 < wdf.loc[0,'Humidity'] <= 60:
            if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('A fleece-lined flannel or a wool overcoat over a sweater. Standard chinos or jeans.')

            elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A quilted wax-jacket (like a Barbour style) or a standard parka. Leather boots with cotton-wool socks.')

            elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print("A standard Down jacket. At this humidity, the snow is likely to be 'average', not too dry, not too slushy.")

            elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print('A knit scarf pulled over the nose and a warm beanie, and any cozy clothes')

            elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print('A heavy wool pea coat or a wind-resistant parka. Ensure you have leather gloves to protect your hands from cold wind.')

        
        elif  wdf.loc[0,'Humidity'] <= 36:
           if wdf.loc[0,'Sky Condition'] == 'Clear' or wdf.loc[0,'Sky Condition'] == 'Clouds':
                print('Down "puffer" jacket, thermal base layer, and corduroy pants. Polarized sunglasses and SPF lip balm.')

           elif wdf.loc[0,'Sky Condition'] == 'Thunderstorm' or wdf.loc[0,'Sky Condition'] == 'Rain':
                print('A heavy wool pea coat or a wind-resistant parka. Ensure you have leather gloves to protect your hands from cold wind, add a fleece-lined beanie')

           elif wdf.loc[0,'Sky Condition'] == 'Drizzle' or wdf.loc[0,'Sky Condition'] == 'Mist' or wdf.loc[0,'Sky Condition'] == 'Fog':
                print("A breathable softshell jacket over a down mid-layer. The snow is dry and won't soak you immediately.")

           elif wdf.loc[0,'Sky Condition'] == 'Smoke' or wdf.loc[0,'Sky Condition'] == 'Haze' or wdf.loc[0,'Sky Condition'] == 'Dust':
                print('A fleece neck gaiter pulled over the face and a knit hat.')

           elif wdf.loc[0,'Sky Condition'] == 'Tornado':
                print('A windproof parka with a faux-fur ruff (to protect the face from windburn), insulated mittens, and a full-face balaclava.')


weather_info = None
while weather_info is None:
    city_name = str(input('Please enter the name of your city: '))
    weather_info = get_weather_info(city_name)
    if weather_info is None:
        print("Unfortunately, that's not a city")


print('\n',weather_info)
print('\nWe reccomend you to wear, \n')
wear(weather_info)
print('\n')

i = 1

while i == 1:
    another_city = str(input('\nDo you want to check the weather of another city: '))
    if another_city.lower() in ('y' , 'yes' , 'yea' , 'ok' , 'sure','agree'):
        weather_info = None
        while weather_info is None:
            city_name = str(input('Please enter the name of your city: '))
            weather_info = get_weather_info(city_name)
            if weather_info is None:
                print("Unfortunately, that's not a city")
        print('\n',weather_info)
        print('\nWe reccomend you to wear, \n')
        wear(weather_info)
        print('\n')
    elif another_city.lower() in ('n','no','nah','nope','no need','disagree'):
        i = 0
    else:
        print('\nPlease give a valid response (agreement or disagreement): ')


        
