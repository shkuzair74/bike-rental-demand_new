# Bike Rental Demand - Streamlit app (premium design)
# Run with:  streamlit run app.py

from datetime import date

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Bike Rental Demand', page_icon='🚲', layout='centered')

# ---------------------------------------------------------------
# Design (CSS)
# ---------------------------------------------------------------
STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');
:root, .stApp { color-scheme: dark; }
.stApp {
    background:
        radial-gradient(1100px 600px at 8% -10%, rgba(212,175,55,0.13), transparent 60%),
        radial-gradient(900px 520px at 100% 0%, rgba(99,102,241,0.15), transparent 55%),
        linear-gradient(180deg, #070a13 0%, #0b0f1a 100%);
    font-family: 'Inter', sans-serif;
    color: #e8ecf4;
}
header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 960px; padding-top: 2.2rem; padding-bottom: 3rem; }

.hero { text-align: center; padding: 1.8rem 1rem 0.4rem; }
.eyebrow { display: inline-block; font-size: 0.72rem; letter-spacing: 0.32em; font-weight: 600; color: #d4af37;
    border: 1px solid rgba(212,175,55,0.4); padding: 0.45rem 1.1rem; border-radius: 999px; background: rgba(212,175,55,0.06); }
.title { font-family: 'Playfair Display', serif; font-size: 3.3rem; font-weight: 800; line-height: 1.1;
    margin: 1.3rem 0 0.7rem; color: #ffffff; letter-spacing: -0.01em; }
.title span { background: linear-gradient(90deg, #f5d77a, #d4af37 55%, #b8860b); -webkit-background-clip: text;
    background-clip: text; color: transparent; -webkit-text-fill-color: transparent; }
.subtitle { color: #8b95ab; font-size: 1.02rem; max-width: 560px; margin: 0 auto; line-height: 1.7; font-weight: 300; }
.divider { height: 1px; max-width: 520px; margin: 1.6rem auto 1.8rem;
    background: linear-gradient(90deg, transparent, rgba(212,175,55,0.55), transparent); }

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(255,255,255,0.065), rgba(255,255,255,0.02));
    border: 1px solid rgba(255,255,255,0.09) !important; border-radius: 22px !important;
    padding: 1.3rem 1.4rem 0.7rem; backdrop-filter: blur(14px);
    box-shadow: 0 24px 60px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.06);
}
.section-label { display: flex; align-items: center; gap: 0.8rem; font-size: 0.7rem; letter-spacing: 0.28em;
    text-transform: uppercase; color: #d4af37; font-weight: 600; margin: 0.5rem 0 0.7rem; }
.section-label::after { content: ''; flex: 1; height: 1px; background: linear-gradient(90deg, rgba(212,175,55,0.35), transparent); }

[data-testid="stWidgetLabel"] p { color: #9aa4b8 !important; font-size: 0.76rem !important; letter-spacing: 0.08em;
    text-transform: uppercase; font-weight: 500; }
[data-baseweb="select"] > div, div[data-baseweb="input"], div[data-baseweb="base-input"] {
    background: rgba(255,255,255,0.05) !important; border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px !important; }
[data-baseweb="select"] *, div[data-baseweb="input"] input { color: #e8ecf4 !important; }
[data-testid="stSlider"] [role="slider"] { background: #d4af37 !important; box-shadow: 0 0 0 6px rgba(212,175,55,0.18); }
[data-testid="stSliderThumbValue"] { color: #f5d77a !important; }

.stButton > button { width: 100%; border: none; border-radius: 14px; padding: 0.95rem 1rem; margin-top: 0.8rem;
    font-weight: 700; letter-spacing: 0.2em; text-transform: uppercase; font-size: 0.9rem; color: #1a1405;
    background: linear-gradient(135deg, #f5d77a 0%, #d4af37 50%, #b8860b 100%);
    box-shadow: 0 10px 30px rgba(212,175,55,0.28); transition: all 0.25s ease; }
.stButton > button p { color: #1a1405 !important; font-weight: 700; }
.stButton > button:hover { transform: translateY(-2px); box-shadow: 0 16px 42px rgba(212,175,55,0.45); color: #1a1405; border: none; }
.stButton > button:active { transform: translateY(0); }

.grid { display: grid; grid-template-columns: 1.4fr 1fr 1fr; gap: 16px; margin: 1.8rem 0 1rem; }
.card { position: relative; background: linear-gradient(145deg, rgba(255,255,255,0.07), rgba(255,255,255,0.02));
    border: 1px solid rgba(255,255,255,0.09); border-radius: 20px; padding: 1.4rem 1.5rem; box-shadow: 0 20px 50px rgba(0,0,0,0.4); }
.card.main { border-color: rgba(212,175,55,0.4); background: linear-gradient(145deg, rgba(212,175,55,0.16), rgba(255,255,255,0.02)); }
.label { font-size: 0.68rem; letter-spacing: 0.26em; text-transform: uppercase; color: #8b95ab; font-weight: 600; }
.value { font-family: 'Playfair Display', serif; font-size: 2.7rem; font-weight: 800; line-height: 1.1; margin: 0.6rem 0 0.25rem; color: #ffffff; }
.card.main .value { font-size: 4.2rem; background: linear-gradient(90deg, #f5d77a, #d4af37); -webkit-background-clip: text;
    background-clip: text; color: transparent; -webkit-text-fill-color: transparent; }
.unit { color: #8b95ab; font-size: 0.85rem; }
.badge { display: inline-block; margin-top: 0.9rem; font-size: 0.7rem; letter-spacing: 0.16em; text-transform: uppercase;
    font-weight: 600; padding: 0.35rem 0.8rem; border-radius: 999px; }

.chart-card { background: linear-gradient(145deg, rgba(255,255,255,0.065), rgba(255,255,255,0.02));
    border: 1px solid rgba(255,255,255,0.09); border-radius: 22px; padding: 1.6rem 1.6rem 1.3rem;
    box-shadow: 0 24px 60px rgba(0,0,0,0.45); }
.chart-title { font-family: 'Playfair Display', serif; font-size: 1.45rem; font-weight: 700; color: #ffffff; }
.chart-sub { color: #8b95ab; font-size: 0.85rem; margin-top: 0.2rem; }
.chart { display: flex; align-items: flex-end; gap: 5px; height: 210px; margin-top: 1.5rem; }
.col { flex: 1; height: 100%; display: flex; align-items: flex-end; }
.bar { width: 100%; min-height: 4px; border-radius: 7px 7px 3px 3px; transition: all 0.2s ease;
    background: linear-gradient(180deg, rgba(110,124,170,0.8), rgba(60,72,110,0.35)); }
.col:hover .bar { filter: brightness(1.45); }
.bar.peak { background: linear-gradient(180deg, #5eead4, #0d9488); box-shadow: 0 0 18px rgba(45,212,191,0.35); }
.bar.sel { background: linear-gradient(180deg, #f5d77a, #b8860b); box-shadow: 0 0 22px rgba(212,175,55,0.45); }
.ticks { display: flex; gap: 5px; margin-top: 0.55rem; }
.ticks span { flex: 1; text-align: center; font-size: 0.68rem; color: #6b768c; }
.legend { display: flex; gap: 1.4rem; flex-wrap: wrap; margin-top: 1.1rem; font-size: 0.75rem; color: #8b95ab; }
.dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 0.45rem; }
.footer { text-align: center; color: #5d6780; font-size: 0.75rem; letter-spacing: 0.08em; margin-top: 2.4rem; }

@media (max-width: 720px) {
    .grid { grid-template-columns: 1fr; }
    .title { font-size: 2.2rem; }
    .card.main .value { font-size: 3.4rem; }
}
</style>
"""


def show(html):
    # joins the lines, so that Streamlit does not treat the html as code
    html = ' '.join(line.strip() for line in html.splitlines())
    st.markdown(html, unsafe_allow_html=True)


show(STYLE)

# ---------------------------------------------------------------
# Model
# ---------------------------------------------------------------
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


def demand_level(count):
    # levels are based on the quartiles of the rental count in the dataset
    if count < 40:
        return 'Low demand', '#7dd3fc', 'rgba(125,211,252,0.12)'
    if count < 142:
        return 'Moderate demand', '#a5b4fc', 'rgba(165,180,252,0.12)'
    if count < 281:
        return 'High demand', '#f5d77a', 'rgba(245,215,122,0.12)'
    return 'Peak demand', '#5eead4', 'rgba(94,234,212,0.12)'


# ---------------------------------------------------------------
# Page
# ---------------------------------------------------------------
show("""
<div class="hero">
    <div class="eyebrow">AI-POWERED DEMAND FORECASTING</div>
    <div class="title">Bike Rental <span>Demand Predictor</span></div>
    <p class="subtitle">Select the day and the weather conditions. The model forecasts how many bikes
    will be rented in the hour, and shows the demand for the whole day.</p>
</div>
<div class="divider"></div>
""")

with st.container(border=True):
    show('<div class="section-label">Date &amp; Time</div>')
    col1, col2 = st.columns(2)
    day = col1.date_input('Date', date(2012, 6, 15))
    hour = col2.selectbox('Hour', list(range(24)), index=8, format_func=lambda h: f'{h:02d}:00')

    show('<div class="section-label">Conditions</div>')
    col3, col4, col5 = st.columns(3)
    season = col3.selectbox('Season', ['spring', 'summer', 'fall', 'winter'], index=1)
    weather = col4.selectbox('Weather', ['Clear', 'Mist', 'Light Snow', 'Heavy Rain'])
    holiday = col5.selectbox('Holiday', ['No', 'Yes'])

    show('<div class="section-label">Climate</div>')
    col6, col7 = st.columns(2)
    temp = col6.slider('Temperature (°C)', -8, 39, 25)
    feels = col7.slider('Feels like (°C)', -16, 50, 27)
    col8, col9 = st.columns(2)
    humidity = col8.slider('Humidity (%)', 0, 100, 60)
    wind = col9.slider('Wind speed (km/h)', 0, 30, 10)

    clicked = st.button('Predict Demand', type='primary')

if clicked:
    one_row = make_row(day, hour, season, weather, holiday, temp, feels, humidity, wind)
    prediction = predict([one_row])[0]

    # prediction for all 24 hours of that day
    all_rows = [make_row(day, h, season, weather, holiday, temp, feels, humidity, wind)
                for h in range(24)]
    hourly = predict(all_rows)
    peak = max(hourly)
    peak_hour = hourly.index(peak)

    level, color, background = demand_level(prediction)

    show(f"""
    <div class="grid">
        <div class="card main">
            <div class="label">Expected rentals at {hour:02d}:00</div>
            <div class="value">{prediction}</div>
            <div class="unit">bikes in this hour</div>
            <span class="badge" style="color:{color}; background:{background}; border:1px solid {color}55;">{level}</span>
        </div>
        <div class="card">
            <div class="label">Busiest hour</div>
            <div class="value">{peak_hour:02d}:00</div>
            <div class="unit">about {peak} bikes</div>
        </div>
        <div class="card">
            <div class="label">Whole day</div>
            <div class="value">{sum(hourly):,}</div>
            <div class="unit">estimated rentals</div>
        </div>
    </div>
    """)

    bars = ''
    ticks = ''
    for h in range(24):
        if h == hour:
            style = 'sel'
        elif h == peak_hour:
            style = 'peak'
        else:
            style = ''
        height = max(3, round(hourly[h] / peak * 100)) if peak > 0 else 3
        bars += f'<div class="col" title="{h:02d}:00 - {hourly[h]} bikes"><div class="bar {style}" style="height:{height}%"></div></div>'
        ticks += f'<span>{h:02d}</span>' if h % 3 == 0 else '<span></span>'

    show(f"""
    <div class="chart-card">
        <div class="chart-title">Demand throughout the day</div>
        <div class="chart-sub">Predicted bikes for each hour of {day.strftime('%d %B %Y')}</div>
        <div class="chart">{bars}</div>
        <div class="ticks">{ticks}</div>
        <div class="legend">
            <span><i class="dot" style="background:#d4af37"></i>Selected hour</span>
            <span><i class="dot" style="background:#2dd4bf"></i>Busiest hour</span>
            <span><i class="dot" style="background:#6e7caa"></i>Other hours</span>
        </div>
    </div>
    """)

show('<div class="footer">RANDOM FOREST MODEL &nbsp;•&nbsp; TRAINED ON 2011 - 2012 BIKE-SHARING DATA &nbsp;•&nbsp; PREDICTIONS ARE ESTIMATES</div>')
