import requests
import threading
import customtkinter as ctk
from PIL import Image
from io import BytesIO

# Configure the look and feel
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class WeatherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.API_KEY = "9646276c89aab33e26f947eef69106a9"  # 🔴 Put your real API key here
        self.title("SkyCast Pro")
        self.geometry("450x600")

        # Keep reference to image (IMPORTANT FIX)
        self.weather_image = None

        # --- UI Elements ---
        self.title_label = ctk.CTkLabel(self, text="SkyCast Pro", font=("Roboto", 28, "bold"))
        self.title_label.pack(pady=20)

        self.search_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.search_frame.pack(pady=10)

        self.city_entry = ctk.CTkEntry(self.search_frame, placeholder_text="Enter City...", width=250)
        self.city_entry.grid(row=0, column=0, padx=10)

        self.search_btn = ctk.CTkButton(self.search_frame, text="Search", width=80, command=self.start_fetch_thread)
        self.search_btn.grid(row=0, column=1)

        # Main Display Area
        self.info_frame = ctk.CTkFrame(self, corner_radius=15)
        self.info_frame.pack(pady=20, padx=30, fill="both", expand=True)

        self.icon_label = ctk.CTkLabel(self.info_frame, text="")
        self.icon_label.pack(pady=10)

        self.temp_label = ctk.CTkLabel(self.info_frame, text="--°C", font=("Roboto", 50, "bold"))
        self.temp_label.pack()

        self.desc_label = ctk.CTkLabel(self.info_frame, text="Enter a city to begin", font=("Roboto", 16, "italic"))
        self.desc_label.pack()

        # Stats Grid
        self.stats_frame = ctk.CTkFrame(self.info_frame, fg_color="transparent")
        self.stats_frame.pack(pady=20)

        self.humidity_val = ctk.CTkLabel(self.stats_frame, text="Humidity: --%")
        self.humidity_val.grid(row=0, column=0, padx=20)

        self.wind_val = ctk.CTkLabel(self.stats_frame, text="Wind: -- m/s")
        self.wind_val.grid(row=0, column=1, padx=20)

    def start_fetch_thread(self):
        city = self.city_entry.get().strip()
        if not city:
            return

        self.search_btn.configure(state="disabled", text="Loading...")

        thread = threading.Thread(target=self.get_weather, args=(city,), daemon=True)
        thread.start()

    def get_weather(self, city):
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.API_KEY}&units=metric"

        try:
            response = requests.get(url, timeout=10)
            data = response.json()

            if str(data.get("cod")) != "200":
                self.after(0, lambda: self.update_ui_error(data.get("message", "City not found")))
                return

            weather_data = {
                "temp": f"{round(data['main']['temp'])}°C",
                "humidity": f"Humidity: {data['main']['humidity']}%",
                "wind": f"Wind: {data['wind']['speed']} m/s",
                "desc": data['weather'][0]['description'].capitalize(),
                "icon": data['weather'][0]['icon']
            }

            # Fetch icon
            icon_url = f"https://openweathermap.org/img/wn/{weather_data['icon']}@4x.png"
            icon_res = requests.get(icon_url, timeout=10)

            img = Image.open(BytesIO(icon_res.content))

            # FIX: Convert to CTkImage properly
            self.weather_image = ctk.CTkImage(light_image=img, dark_image=img, size=(150, 150))

            self.after(0, lambda: self.update_ui_success(weather_data))

        except Exception:
            self.after(0, lambda: self.update_ui_error("Connection Error"))

        finally:
            self.after(0, lambda: self.search_btn.configure(state="normal", text="Search"))

    def update_ui_success(self, data):
        self.temp_label.configure(text=data["temp"])
        self.desc_label.configure(text=data["desc"])
        self.humidity_val.configure(text=data["humidity"])
        self.wind_val.configure(text=data["wind"])
        self.icon_label.configure(image=self.weather_image)

    def update_ui_error(self, message):
        self.desc_label.configure(text=f"Error: {message.title()}")
        self.temp_label.configure(text="--°C")
        self.humidity_val.configure(text="Humidity: --%")
        self.wind_val.configure(text="Wind: -- m/s")
        self.icon_label.configure(image=None)


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()
