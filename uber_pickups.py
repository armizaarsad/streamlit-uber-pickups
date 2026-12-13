import streamlit as st
import pandas as pd
import numpy as np

# STEP 1: Create application title
st.title('Uber pickups in NYC')

# STEP 2: Define dataset
DATE_COLUMN = 'date/time'

DATA_URL = ('https://s3-us-west-2.amazonaws.com/'
            'streamlit-demo-data/uber-raw-data-sep14.csv.gz')

# STEP 3: Cache and load dataset
@st.cache_data
def load_data(nrows):
    data = pd.read_csv(DATA_URL, nrows=nrows)
    data.columns = data.columns.str.lower()
    data[DATE_COLUMN] = pd.to_datetime(data[DATE_COLUMN])
    return data

# Load 10,000 records
data_load_state = st.text('Loading data...')

data = load_data(10000)

data_load_state.text('Loading data...done!')

# STEP 4: Display raw data
if st.checkbox('Show raw data'):
    st.subheader('Raw data')
    st.write(data)

# STEP 5: Draw histogram
st.subheader('Number of pickups by hour')

hist_values = np.histogram(
    data[DATE_COLUMN].dt.hour,
    bins=24,
    range=(0, 24)
)[0]

st.bar_chart(hist_values)

# STEP 7 & 8: Interactive slider and filtering
hour_to_filter = st.slider(
    'Select hour of pickup',
    0, 23, 17
)

filtered_data = data[
    data[DATE_COLUMN].dt.hour == hour_to_filter
]

# STEP 6: Plot geographical map
st.subheader(
    f'Map of all pickups at {hour_to_filter}:00'
)

st.map(filtered_data)