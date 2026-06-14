// WeatherNow – script.js | OIBSIP Internship

// ── Config ──────────────────────────────────────────
const API_KEY  = "b11aeb2d7870a2619d3cbd9530edc115"; // Replace with your key from openweathermap.org
const BASE_URL = "https://api.openweathermap.org/data/2.5/weather";

// ── DOM Elements ────────────────────────────────────
const cityInput     = document.getElementById("cityInput");
const searchBtn     = document.getElementById("searchBtn");
const errorMsg      = document.getElementById("errorMsg");
const loader        = document.getElementById("loader");
const weatherCard   = document.getElementById("weatherCard");
const placeholder   = document.getElementById("placeholder");

// ── Helper: Convert Unix time to HH:MM AM/PM ────────
function formatTime(unix, offset) {
  const d = new Date((unix + offset) * 1000);
  let h = d.getUTCHours(), m = d.getUTCMinutes().toString().padStart(2, "0");
  return `${h % 12 || 12}:${m} ${h >= 12 ? "PM" : "AM"}`;
}

// ── Helper: Today's date as readable string ──────────
function getDate() {
  return new Date().toLocaleDateString("en-US", { weekday:"long", year:"numeric", month:"long", day:"numeric" });
}

// ── UI: Show/hide sections ───────────────────────────
function show(el)  { el.classList.remove("hidden"); }
function hide(el)  { el.classList.add("hidden"); }

function resetUI() {
  [weatherCard, loader, errorMsg, placeholder].forEach(hide);
}

// ── Main: Fetch weather from API ─────────────────────
async function fetchWeather(city) {
  if (!city.trim()) return;
  resetUI();
  show(loader);

  try {
    const res  = await fetch(`${BASE_URL}?q=${city}&appid=${API_KEY}&units=metric`);
    if (!res.ok) { resetUI(); show(errorMsg); show(placeholder); return; }

    const d = await res.json();

    // Fill in all card values
    document.getElementById("cityName").textContent         = `${d.name}, ${d.sys.country}`;
    document.getElementById("currentDate").textContent      = getDate();
    document.getElementById("weatherIcon").src             = `https://openweathermap.org/img/wn/${d.weather[0].icon}@2x.png`;
    document.getElementById("temperature").textContent      = `${Math.round(d.main.temp)}°C`;
    document.getElementById("feelsLike").textContent        = `Feels like ${Math.round(d.main.feels_like)}°C`;
    document.getElementById("weatherCondition").textContent = d.weather[0].description;
    document.getElementById("humidity").textContent         = `${d.main.humidity}%`;
    document.getElementById("windSpeed").textContent        = `${(d.wind.speed * 3.6).toFixed(1)} km/h`;
    document.getElementById("visibility").textContent       = `${(d.visibility / 1000).toFixed(1)} km`;
    document.getElementById("sunrise").textContent          = formatTime(d.sys.sunrise, d.timezone);
    document.getElementById("sunset").textContent           = formatTime(d.sys.sunset,  d.timezone);
    document.getElementById("pressure").textContent         = `${d.main.pressure} hPa`;

    resetUI();
    show(weatherCard);

  } catch (err) {
    // Runs if there is no internet or network failure
    resetUI();
    show(errorMsg);
    show(placeholder);
  }
}

// ── Events ───────────────────────────────────────────
searchBtn.addEventListener("click",  () => fetchWeather(cityInput.value));
cityInput.addEventListener("keydown", e => { if (e.key === "Enter") fetchWeather(cityInput.value); });

// Show placeholder on page load
show(placeholder);