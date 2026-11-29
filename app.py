# Bike Rental Demand - Streamlit app
# Run with:  streamlit run app.py

from datetime import date

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Bike Rental Demand')


# load the model and scaler saved in the notebook (only once)
@st.cache_resource
def load_files():
    model = joblib.load('bike_rental_model.pkl')
    scaler = joblib.load('bike_rental_scaler.pkl')
    return model, scaler


model, scaler = load_files()

# column names in the same order that was used for training
columns = list(scaler.feature_names_in_)


def make_row(day, hour, season, weather, holiday, temp, feels, humidity, wind):
    """Converts the inputs into one row with the 23 training columns."""
    weekday = (day.weekday() + 1) % 7          # dataset: 0 = Sunday ... 6 = Saturday

    if weekday in [1, 2, 3, 4, 5] and holiday == 'No':
        workingday = 'Working Day'
    else:
        workingday = 'No work'

    row = dict.fromkeys(columns, 0)            # every column starts with 0

    row['year'] = day.year
    row['month'] = day.month
    row['hour'] = hour
    row['weekday'] = weekday
    row['day'] = day.day
    row['dayofyear'] = day.timetuple().tm_yday
    row['is_weekend'] = 1 if weekday in [0, 6] else 0

    # the dataset has normalized values, so we convert them the same way
    row['temp'] = (temp + 8) / 47
    row['atemp'] = (feels + 16) / 66
    row['humidity'] = humidity / 100
    row['windspeed'] = wind / 67

    # one-hot columns
    row['season_' + season] = 1
    row['weathersit_' + weather] = 1
    row['holiday_' + holiday] = 1
    row['workingday_' + workingday] = 1

    return row


def predict(rows):
    data = pd.DataFrame(rows)[columns]
    scaled = pd.DataFrame(scaler.transform(data), columns=columns)
    result = model.predict(scaled)
    return [max(0, round(r)) for r in result]


st.title('Bike Rental Demand Prediction')
st.write('Enter the day and weather details to predict the number of bikes rented in an hour.')

col1, col2 = st.columns(2)
day = col1.date_input('Date', date(2012, 6, 15))
hour = col2.selectbox('Hour', list(range(24)), index=8)

col3, col4, col5 = st.columns(3)
season = col3.selectbox('Season', ['spring', 'summer', 'fall', 'winter'], index=1)
weather = col4.selectbox('Weather', ['Clear', 'Mist', 'Light Snow', 'Heavy Rain'])
holiday = col5.selectbox('Holiday', ['No', 'Yes'])

temp = st.slider('Temperature (°C)', -8, 39, 25)
feels = st.slider('Feels like (°C)', -16, 50, 27)
humidity = st.slider('Humidity (%)', 0, 100, 60)
wind = st.slider('Wind speed (km/h)', 0, 30, 10)

if st.button('Predict'):
    one_row = make_row(day, hour, season, weather, holiday, temp, feels, humidity, wind)
    prediction = predict([one_row])[0]
    st.success(f'Expected rentals at {hour}:00 : {prediction} bikes')

    # prediction for all 24 hours of that day
    all_rows = [make_row(day, h, season, weather, holiday, temp, feels, humidity, wind)
                for h in range(24)]
    hourly = predict(all_rows)
    peak_hour = hourly.index(max(hourly))

    st.subheader('Demand during the day')
    st.write(f'Busiest hour: {peak_hour}:00 (about {max(hourly)} bikes)')
    st.bar_chart(pd.DataFrame({'Bikes': hourly}, index=range(24)))
