import streamlit as st
import pandas as pd
import folium
import numpy as np
from streamlit_folium import st_folium
from math import radians, cos, sin, asin, sqrt


path = './Projekti/Data/Location.csv'
df = pd.read_csv(path)

#Lasketaan nopeus ja matka (vaikka ne olisi jo valmiina datassa)

def haversine(lon1, lat1, lon2, lat2):
    """
    Calculate the great circle distance in kilometers between two points
    on the earth
    """
    # convert decimal degrees to radians
    lon1, lat1, lon2, lat2 = map(radians, [lon1,lat1,lon2,lat2])

    #Haversine formula
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    r = 6371 # Radius of earth in kilometers
    return c*r 

#Alustetaan tyhjät sarakkeet dataframeen
df['dist'] = np.zeros(len(df)) #Etäisyys pisteiden välillä
df['time_diff'] = np.zeros(len(df)) #Aika pisteiden välillä

for i in range(len(df)-1):
    #Tämä on kahden peräkkäisen pisteen välimatka
    df.loc[i, 'dist'] = haversine(df['Longitude (°)'][i], df['Latitude (°)'][i], df['Longitude (°)'][i+1], df['Latitude (°)'][i+1])*1000
    #Lasketaan myös peräkkäisten pisteiden välinen aika
    df.loc[i, 'time_diff'] = df['Time (s)'][i+1] - df['Time (s)'][i]
    df['velocity'] = df['dist']/df['time_diff']
    df['tot_dist'] = np.cumsum(df['dist'])

st.title('My journey to S-Market')

#Print values
st.write("Keskinopeus on :", df['Velocity (m/s)'].mean(), 'm/s')
st.write("Kokonaismatka on :", df['tot_dist'].mean(), 'm')

#draw line plot
st.line_chart(df, x = 'Time (s)', y = 'tot_dist', y_label = 'Distance', x_label = 'Time')

#Create a map where the center is at start_lat start_lon and zoom level is defined
start_lat = df['Latitude (°)'].mean()
start_lon = df['Longitude (°)'].mean()
map = folium.Map(location = [start_lat,start_lon], zoom_start = 14)

#Draw map
folium.PolyLine(df[['Latitude (°)', 'Longitude (°)']], color = 'red', weight = 2.5, opacity = 1).add_to(map)
#Define map dimensions and show the map
st_map = st_folium(map, width=900, height=650)