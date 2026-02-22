import requests
from plyer import notification
from cw_clothing_data import clothing_guide
import customtkinter as ctk
from PIL import Image
from datetime import datetime
# import schedule
from tkinter import messagebox
from time import sleep

API_KEY = "a7b57e62860e4b49a18170106250112"
BASE_URL = "http://api.weatherapi.com/v1"

# Ask user for location
# location = input("Where do you live? ")

def get_weather():
    
    user_location = location_entry.get()
    response = requests.get(f"{BASE_URL}/current.json", params={"key": API_KEY, "q": user_location})

    if response.status_code == 200:
        
        data = response.json()
        city = data["location"]["name"]
        temp_c = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]

        # Pick clothing suggestion based on temperature
        if temp_c < -20:
            clths_suggestion = clothing_guide["-30 to -20"]
        elif temp_c < -10:
            clths_suggestion = clothing_guide["-20 to -10"]
        elif temp_c < 0:
            clths_suggestion = clothing_guide["-10 to 0"]
        elif temp_c < 10:
            clths_suggestion = clothing_guide["0 to 10"]
        elif temp_c < 20:
            clths_suggestion = clothing_guide["10 to 20"]
        elif temp_c < 30:
            clths_suggestion = clothing_guide["20 to 30"]
        else:
            clths_suggestion = clothing_guide["30 to 40"]

        
        clothes = ", ".join(clths_suggestion.values())
        result_label.configure(text=f"It's {temp_c}°C, {condition} in {city} \n\n We suggest you wear: {clothes}" )
        result_label.pack(pady=10)
        

# def schedule_notification():
#     user_location = location_entry.get()
#     response = requests.get(f"{BASE_URL}/current.json", params={"key": API_KEY, "q": user_location})
#     messagebox.showinfo(icon="question",title="Confirm Time", message="Are you sure this is the time you will get a notification?")

#     if response.status_code == 200:

#         response = requests.get(f"{BASE_URL}/current.json", params={"key": API_KEY, "q": user_location})

#         user_hour = hour_combo.get()
#         user_min = min_combo.get()

#         data = response.json()
#         city = data["location"]["name"]
#         temp_c = data["current"]["temp_c"]
#         condition = data["current"]["condition"]["text"]

#         # Pick clothing suggestion based on temperature
#         if temp_c < -20:
#             clths_suggestion = clothing_guide["-30 to -20"]
#         elif temp_c < -10:
#             clths_suggestion = clothing_guide["-20 to -10"]
#         elif temp_c < 0:
#             clths_suggestion = clothing_guide["-10 to 0"]
#         elif temp_c < 10:
#             clths_suggestion = clothing_guide["0 to 10"]
#         elif temp_c < 20:
#             clths_suggestion = clothing_guide["10 to 20"]
#         elif temp_c < 30:
#             clths_suggestion = clothing_guide["20 to 30"]
#         else:
#             clths_suggestion = clothing_guide["30 to 40"]

        
#         clothes = ", ".join(clths_suggestion.values())

#         def notify():
#         # Send notification
#             weather_msg = f"It's {temp_c}°C, {condition} in {city}"
#             notification.notify(
#                 title=weather_msg,
#                 message=f"We suggest you wear: {clothes}",
#                 timeout=30
#             )

        

#         # Schedule the task every day at 20:30
#         schedule.every().day.at(f"{user_hour}:{user_min}").do(notify)

#         # Keep the script running
#         while True:
#             schedule.run_pending()
#             sleep(1)
        
#     else:
#         print("Error:", response.status_code, response.text)


# GUI TRANSFORMATION
FONT_NAME = "Verdana"
SKY_BLUE = "#007489"
WHALE_BLUE = "#105764"

now = datetime.now()

app = ctk.CTk()
app.title("ClimaWear")
app.geometry("750x500")
ctk.set_appearance_mode("dark")

#  Main scrollable frame 
main_scroll_frm = ctk.CTkScrollableFrame(app, fg_color="transparent")
main_scroll_frm.pack(fill="both", expand=True)

# Top Frame - Logo + Greeting
logo_frm = ctk.CTkFrame(master=main_scroll_frm, corner_radius=10, fg_color=SKY_BLUE)
logo_frm.pack(fill="x", pady=20, padx=20)

img = ctk.CTkImage(
    dark_image=Image.open("ClimaWear_logo.png"),
    size=(100, 100)
)
image_label = ctk.CTkLabel(logo_frm, image=img, text="")
image_label.pack(side="left", padx=20, pady=10)

greeting_label = ctk.CTkLabel(
    logo_frm,
    text="Welcome to ClimaWear\n➡Schedule when you want to get notified on the weather and suggested clothing",
    text_color="black",
    font=(FONT_NAME, 11, "bold"),
    justify="left"
)
greeting_label.pack(side="left", padx=20)

# Middle Frame 
middle_frm = ctk.CTkFrame(main_scroll_frm, fg_color="transparent")
middle_frm.pack(fill="both", expand=True, pady=10, padx=20)

# Weather frame
weather_frm = ctk.CTkFrame(middle_frm, fg_color=WHALE_BLUE, height=2)
weather_frm.pack( fill="both", padx=10)

location_entry = ctk.CTkEntry(
    weather_frm,
    width=300,
    placeholder_text="Type your city/town here...",
    placeholder_text_color="white"
)
location_entry.pack(pady=8, anchor="center")

location_bttn = ctk.CTkButton(
    weather_frm,
    text="Enter location",
    font=(FONT_NAME, 13),
    width=75,
    command=get_weather
)
location_bttn.pack(anchor="center")

result_label = ctk.CTkLabel(weather_frm, text="",text_color="white", font=(FONT_NAME, 10))

# Combobox frame
result_frm = ctk.CTkFrame(main_scroll_frm, fg_color=WHALE_BLUE, height=200, width=450)
result_frm.pack(side="right", fill="both", expand=True, padx=10, pady=20)

info_label = ctk.CTkLabel(result_frm, text="Schedule when you want to get notified\n\n", text_color="white", font=(FONT_NAME, 15, "italic"))
info_label.pack(pady=5)

hour = [f"{hour:02d}" for hour in range(24)]
hour_combo = ctk.CTkComboBox(result_frm, values=hour)
hour_label = ctk.CTkLabel(result_frm, text="Hour", text_color="white", font=(FONT_NAME, 13))
hour_label.pack()
hour_combo.pack()

minutes = [f"{minute:02d}" for minute in range(60)]
min_combo = ctk.CTkComboBox(result_frm, values=minutes)
min_label = ctk.CTkLabel(result_frm, text="Minute", text_color="white")
min_label.pack(anchor="center")
min_combo.pack(anchor="n")

schedule_bttn = ctk.CTkButton(
    result_frm,
    text="Schedule",
    font=(FONT_NAME, 13),
    width=75,
    # command=schedule_notification
)
schedule_bttn.pack(anchor="s", pady=5)

app.mainloop()