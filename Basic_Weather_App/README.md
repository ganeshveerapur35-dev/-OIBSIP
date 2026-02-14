# 🌤️ SkyCast Pro – Weather App (Python)

> Developed during my internship at Oasis Infobyte

SkyCast Pro is a modern graphical weather application built using Python and CustomTkinter.  
It fetches real-time weather data for any city using the OpenWeatherMap API and displays it in a clean and responsive interface.

This project demonstrates API integration, GUI design, multithreading, and image handling in Python.

---

## 📖 About The Project
SkyCast Pro allows users to search for any city and instantly view live weather conditions.

The application:
1. Sends a request to the weather API
2. Receives JSON weather data
3. Extracts temperature, humidity, wind speed, and condition
4. Displays weather information along with an icon
5. Uses threading so the UI never freezes

---

## ✨ Features
- 🌍 Search weather by city name
- 🌡️ Real-time temperature display
- 💧 Humidity information
- 🌬️ Wind speed details
- ☁️ Weather condition description
- 🖼️ Dynamic weather icons
- ⚡ Fast and responsive (multithreading)
- 🎨 Modern dark UI using CustomTkinter
- ❌ Error handling for invalid cities & network issues

---

## 🛠️ Technologies Used
- Python 3.x
- CustomTkinter (Modern GUI)
- Requests (API calls)
- Pillow (Image processing)
- Threading (Background processing)
- OpenWeatherMap API
