from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "618c9c2976b8e56f18a4662ae596deba"  # Your API key

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/weather', methods=['POST'])
def weather():
    city = request.form['city']
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city},IN&appid={API_KEY}&units=metric"
    res = requests.get(url).json()

    if res.get('cod') != '200':
        return jsonify({'error': 'City not found!'})

    data = {
        'city': res['city']['name'],
        'country': res['city']['country'],
        'current': {
            'temp': res['list'][0]['main']['temp'],
            'desc': res['list'][0]['weather'][0]['description'].title(),
            'feels_like': res['list'][0]['main']['feels_like'],
            'humidity': res['list'][0]['main']['humidity'],
            'wind': res['list'][0]['wind']['speed'],
            'icon': res['list'][0]['weather'][0]['icon']
        },
        'hourly': [
            {
                'time': item['dt_txt'][11:16],
                'temp': item['main']['temp'],
                'icon': item['weather'][0]['icon']
            } for item in res['list'][:8]
        ],
        'coords': res['city']['coord']
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
