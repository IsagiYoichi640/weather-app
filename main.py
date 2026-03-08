from flask import Flask, render_template, request
import requests
app=Flask(__name__)
API_KEY='15ce793bf7b56ac1e44f46927b93c680'
@app.route('/',methods=['GET','POST'])
def index():
    weather=None
    error=None
    if request.method=='POST':
        city=request.form.get('city')
        if not city:
            error='Please enter a city'
        else:
            url='https://api.openweathermap.org/data/2.5/weather'
            params={'q':city,'appid':API_KEY,'units':'metric'}
            response=requests.get(url,params=params)
            data=response.json()
            if response.status_code==200:
                weather={
                    'temp':round(data['main']['temp']),
                    'description':data['weather'][0]['description'].title(),
                    'icon':data['weather'][0]['icon']          }
            else:
                error=data.get('message','Error has occured')
    return render_template('index.html',weather=weather,error=error)
if __name__=='__main__':
    app.run(debug=True)
