import pandas as pd
from datetime import datetime
import graph

df = pd.read_csv("./sample/dindigul_weather_may_june_2025.csv")

def ShowMenu():
    print("\n")
    print("1. Display Data.")
    print("2. Calculate Average.")
    print("3. Find Max/Min Values.")
    print("4. Plot Graph.")
    print("5. Search By Date.")
    print("6. Generate Report Overall.")
    print("7. Exit.")


def Display_Data():
    print(df.to_string())

def Display_Avg():
    print(f"The Average of temprature Overall is : {df['Temperature_C'].mean():.2f}")
    print(f"The Average Humidity Overall is : {df['Humidity_%'].mean():.2f}")
    print(f"The Average WindSpeed Overall is : {df['WindSpeed_km_h'].mean():.2f}")

def Display_Min_Max():
    print(f"The Min Temprature is {df['Temperature_C'].min()}")
    print(f"The Max Temprature is {df['Temperature_C'].max()}")

def Display_Search_result(date):
    try:
        result = datetime.strptime(date , "%Y-%m-%d")
        if result:
            r = df[df['Date']==date]
            return {"ok":True , "result":r}
    except Exception as e:
        
        return {"ok":False , "result":"Invalid date Format"}



ShowMenu()

while True:
    try:
        print("\n")
        selected = int(input("Select: "))

        if(selected<0 or selected>7):
            print("Invaild Choice")
            continue

        if(selected==7):
            break

        if(selected==1):
            Display_Data()

        elif(selected==2):
            Display_Avg()
        
        elif(selected==3):
            Display_Min_Max()
        
        elif(selected==4):
            print("1. Temperature Trend Line Chart.")
            print("2. Rainfall Bar Chart.")
            print("3. Weather Condition Distribution.")
            print("4. Max vs Min Temperature.")
            print("5. Exit From this.")

            while True:
                inp = int(input("Select Graphs : "))
                if(inp<1 or inp>5):
                    print("Invalid Choice Pls Select Range between 1 to 5.")
                    continue
                if(inp==5):
                    print("Exit..")
                    break
                if(inp==1):
                    graph.Temprature_Line_Chart(df)
                elif(inp==2):
                    graph.Rainfall_Bar_Chart(df)
                elif(inp==3):
                    graph.Weather_Condition_Ditribution(df)
                elif(inp==4):
                    graph.Max_Vs_Min_Temprature(df)

                    
                

        elif(selected==5):
            date = input("Enter Date in the Format of YYYY-MM-DD : ")
            res = Display_Search_result(date)
            print(res['result'])
    except:
        print("An Error Ocuured.")
        continue


