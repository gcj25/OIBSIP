# 🌤️ WeatherNow – Real-Time Weather App

> A clean, responsive weather dashboard built with pure HTML, CSS, and JavaScript.  
> Developed as part of the **OIBSIP (Oasis Infobyte Internship Program)** Web Development Internship.

---

## 🖼️ Preview

![WeatherNow Screenshot](screenshot.png)

---

## ✨ Features

| Feature | Details |
|---|---|
| 🔍 City Search | Search any city worldwide |
| 🌡️ Temperature | Current temp + feels-like |
| 💧 Humidity | Real-time humidity % |
| 💨 Wind Speed | Speed in km/h |
| ☁️ Condition | Weather description + icon |
| 🌅 Sunrise / Sunset | Local times for the city |
| 👁️ Visibility | In kilometres |
| 📊 Pressure | Atmospheric pressure in hPa |
| ⏳ Loading Spinner | Shown during API fetch |
| ❌ Error Handling | Invalid city / network error |
| 📱 Responsive | Works on mobile, tablet, desktop |

---

## 📁 Project Structure

```
task1_weather app/
├── index.html        ← App structure and layout
├── style.css         ← Dark dashboard UI styles
├── script.js         ← API logic and DOM updates
├── screenshot.png    ← App preview image
└── README.md         ← Project documentation
```

---

## 🔑 Step 1 – Get Your Free API Key

1. Go to **[https://openweathermap.org](https://openweathermap.org)**
2. Click **Sign Up** (it's free)
3. Verify your email address
4. Go to **My Profile → API Keys**
5. Copy the default API key (activates within ~15 minutes)

---

## 🚀 Step 2 – Run the Project Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/gcj25/OIBSIP.git
   ```

2. Open `script.js` and replace line 4:
   ```javascript
   const API_KEY = "YOUR_API_KEY_HERE"; // paste your key here
   ```

3. Open `index.html` in your browser (or use Live Server in VS Code)

---

## 🌐 Step 3 – Live Demo

🔗 **[https://gcj25.github.io/OIBSIP/task1_weather%20app/](https://gcj25.github.io/OIBSIP/task1_weather%20app/)**

---

## 🛠️ Tech Stack

- **HTML5** – Semantic structure
- **CSS3** – Flexbox, Grid, Animations, CSS Variables
- **JavaScript (ES6+)** – Fetch API, Async/Await, DOM Manipulation
- **OpenWeatherMap API** – Real-time weather data

---

## 📡 API Details

- **Endpoint:** `https://api.openweathermap.org/data/2.5/weather`
- **Free tier:** 60 calls/minute, 1,000,000 calls/month
- **Docs:** [openweathermap.org/current](https://openweathermap.org/current)

---

## 👤 Author

**Grace Catherine J**  
OIBSIP Web Development Intern  
[GitHub](https://github.com/gcj25)

---

## 📄 License

This project is open source under the [MIT License](LICENSE).