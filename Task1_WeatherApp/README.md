# 🌤️ WeatherNow – Real-Time Weather App

> A clean, responsive weather dashboard built with pure HTML, CSS, and JavaScript.  
> Developed as part of the **OIBSIP (Oasis Infobyte Internship Program)** Web Development Internship.

---

## 🖼️ Preview

![WeatherNow Screenshot](task1_weather%20app/screenshot.png)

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
Task1_Weather-app/
│
├── index.html      ← App structure and layout
├── style.css       ← Dark dashboard UI styles
├── script.js       ← API logic and DOM updates
└── README.md       ← Project documentation
```

---

## 🔑 Step 1 – Get Your Free API Key

1. Go to **[https://openweathermap.org](https://openweathermap.org)**
2. Click **Sign Up** (it's free)
3. Verify your email address
4. Go to **My Profile → API Keys**
5. Copy the default API key (it activates within ~15 minutes)

---

## 🚀 Step 2 – Run the Project Locally

1. **Download or clone** this repository:
   ```bash
   git clone https://github.com/gcj25/OIBSIP.git
   cd Task1_Weather-app
   ```

2. Open `script.js` and replace the placeholder on **line 13**:
   ```javascript
   // BEFORE
   const API_KEY = "YOUR_API_KEY_HERE";

   // AFTER
   const API_KEY = "a1b2c3d4e5f6...your-actual-key";
   ```

3. Open `index.html` in your browser:
   - Double-click `index.html`, **OR**
   - Use the **Live Server** extension in VS Code (recommended)

---

## 🌐 Step 3 – Deploy on GitHub Pages

1. Push the project to a GitHub repository:
   ```bash
   git init
   git add .
   git commit -m "Initial commit – WeatherNow App"
   git branch -M main
   git remote add origin https://github.com/gcj25/OIBSIP.git
   git push -u origin main
   ```

2. Go to your repo on GitHub → **Settings → Pages**

3. Under **Source**, select:
   - Branch: `main`
   - Folder: `/ (root)`
   - Click **Save**

4. Your live URL will appear:  
   `https://gcj25.github.io/OIBSIP/Task1_Weather-app`

---

## 🛠️ Tech Stack

- **HTML5** – Semantic markup
- **CSS3** – Custom Properties, Flexbox, Grid, Animations
- **JavaScript (ES6+)** – Fetch API, Async/Await, DOM Manipulation
- **OpenWeatherMap API** – Real-time weather data

---

## 📡 API Used

**OpenWeatherMap – Current Weather Data**
- Endpoint: `https://api.openweathermap.org/data/2.5/weather`
- Free tier: 60 calls/minute, 1,000,000 calls/month
- Docs: [https://openweathermap.org/current](https://openweathermap.org/current)

**Sample API Response Fields Used:**
```json
{
  "name": "Mumbai",
  "sys": { "country": "IN", "sunrise": 1234567890, "sunset": 1234567890 },
  "main": { "temp": 30, "feels_like": 34, "humidity": 80, "pressure": 1012 },
  "weather": [{ "description": "scattered clouds", "icon": "03d" }],
  "wind": { "speed": 4.5 },
  "visibility": 6000,
  "timezone": 19800
}
```

---

## 👤 Author

**Grace Catherine J**  
OIBSIP Web Development Intern  
[GitHub](https://github.com/gcj25) 
---

## 📄 License

This project is open source under the [MIT License](LICENSE).