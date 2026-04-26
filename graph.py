import matplotlib.pyplot as plt


def Temprature_Line_Chart(df):
    
    plt.figure()
    plt.plot(df["Date"], df["Temperature_C"], marker='o')
    plt.title("Temperature Trend - Dindigul")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("graphs/temperature.png")
    plt.show()
    plt.close()
    print("Temprature Line Chart Successfully Displayed.")

def Rainfall_Bar_Chart(df):
    plt.figure()
    plt.bar(df["Date"], df["Precipitation_mm"])
    plt.title("Daily Rainfall")
    plt.xlabel("Date")
    plt.ylabel("Precipitation (mm)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("graphs/rainfall.png")
    plt.show()
    plt.close()
    print("RainFall Analysis Bar Chart Successfully Displayed.")



def Weather_Condition_Ditribution(df):
    df["Condition"].value_counts().plot(kind="bar")
    plt.title("Weather Condition Distribution")
    plt.xlabel("Condition")
    plt.ylabel("Number of Days")
    plt.savefig("graphs/weather.png")
    plt.show()
    plt.close()
    print("Weather Condition Ditribution Bar Chart Successfully Displayed.")



def Max_Vs_Min_Temprature(df):
    x = df['Temperature_C'].max()
    y = df['Temperature_C'].min()
    plt.title("Max Vs Min Value of Temperatures")
    plt.bar(x,y)
    plt.savefig("graphs/maxvsmin.png")
    plt.show()
    plt.close()
    print("Min vs Max Temprature Overall Analysis Bar Chart Successfully Displayed.")
    