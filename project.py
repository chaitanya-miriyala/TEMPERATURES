import pandas as pd
import matplotlib.pyplot as plt

def fetch_weather_data(station_id, start_date, end_date):
    url = f"https://www.ncei.noaa.gov/access/services/data/v1?dataset=daily-summaries&stations={station_id}&startDate={start_date}&endDate={end_date}&dataTypes=TMIN,TAVG,TMAX&units=metric&format=json"
    data = pd.read_json(url)
    data.set_index("DATE", inplace=True)
    data = data.fillna(method="ffill")
    return data

def plot_weather(data):
    plt.plot(data.index, data["TMIN"], label="TMIN (°C)", color="blue")
    plt.plot(data.index, data["TAVG"], label="TAVG (°C)", color="green")
    plt.plot(data.index, data["TMAX"], label="TMAX (°C)", color="red")
    
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.title("Daily Temperature Trends")
    plt.legend()
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.show()

station_id = input("weather_station_id: ")
year = input("year: ")
start_date = year + "-01-01"
end_date = year + "-12-31"

data = fetch_weather_data(station_id, start_date, end_date)
plot_weather(data)