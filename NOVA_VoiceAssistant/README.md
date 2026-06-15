# NOVA — Voice Assistant

An intelligent voice assistant built with Python that can understand voice commands, provide information, search the web, and perform useful day-to-day tasks through speech interaction.

---

## Features

* Voice recognition using microphone input
* Offline text-to-speech responses
* Greets the user interactively
* Tells current time and date
* Wikipedia search for instant information
* Real-time weather updates for any city
* Google and YouTube search integration
* Opens popular websites directly in browser
* Tells programming jokes
* Secure API key management using `.env`
* Simple voice commands for exiting the assistant

---

## Supported Commands

| Command                       | Action                             |
| ----------------------------- | ---------------------------------- |
| "Hello" / "Hi"                | Greets the user                    |
| "What time is it?"            | Speaks the current time            |
| "What is the date?"           | Speaks today's date                |
| "Who is..." / "What is..."    | Fetches Wikipedia summary          |
| "Weather"                     | Provides weather details of a city |
| "Search..." / "Google..."     | Searches Google                    |
| "YouTube..."                  | Searches YouTube                   |
| "Open Google" / "Open GitHub" | Opens websites in browser          |
| "Tell me a joke"              | Tells a programming joke           |
| "Bye" / "Exit" / "Quit"       | Closes the assistant               |

---

## How to Run

### Step 1 — Clone the repository

```bash
git clone https://github.com/gcj25/OIBSIP.git
cd OIBSIP/NOVA_Voice_Assistant
```

### Step 2 — Create and activate a virtual environment

```bash
python -m venv venv
```

Activate it:

* **Windows:**

```bash
venv\Scripts\activate
```

* **Mac/Linux:**

```bash
source venv/bin/activate
```

You should see `(venv)` appear at the beginning of your terminal.

### Step 3 — Install dependencies

```bash
pip install speechrecognition pyttsx3 requests wikipedia pyaudio python-dotenv
```

> **Note:** Installing `PyAudio` may require additional setup on some systems.

For Windows, if `PyAudio` installation fails:

```bash
pip install pipwin
pipwin install pyaudio
```

### Step 4 — Configure Weather API

Create a `.env` file in the project directory:

```env
API_KEY=your_openweathermap_api_key
```

Replace `your_openweathermap_api_key` with your actual API key obtained from OpenWeatherMap.

> **Important:** Never upload your `.env` file to GitHub.

Create a `.gitignore` file and add:

```gitignore
.env
venv/
__pycache__/
```

### Step 5 — Run the Voice Assistant

```bash
python assistant.py
```

Once started, the assistant displays **"Listening..."** and waits for your voice commands.

---

## File Structure

```text
NOVA_Voice_Assistant/
├── assistant.py      # Main voice assistant implementation
├── .env             # Stores API keys (not uploaded to GitHub)
├── .gitignore       # Prevents sensitive files from being tracked
└── README.md        # Project documentation
```

---

## How It Works

| Feature            | Implementation                                                     |
| ------------------ | ------------------------------------------------------------------ |
| Voice Recognition  | `SpeechRecognition` converts speech to text using microphone input |
| Text-to-Speech     | `pyttsx3` generates spoken responses offline                       |
| Weather Service    | `requests` fetches data from OpenWeatherMap API                    |
| Secure API Storage | `python-dotenv` loads API keys from `.env`                         |
| Knowledge Search   | `wikipedia` retrieves article summaries                            |
| Web Automation     | `webbrowser` opens websites and search results                     |
| Date & Time        | `datetime` provides current system date and time                   |

---

## Tech Stack

* **Python 3.x**
* **SpeechRecognition**
* **pyttsx3**
* **Wikipedia API**
* **Requests**
* **OpenWeatherMap API**
* **python-dotenv**
* **Standard Python Libraries** (`webbrowser`, `datetime`, `os`)

---

## Security Considerations

* API keys are securely stored using environment variables
* Sensitive files are excluded using `.gitignore`
* No personal data is stored permanently
* Text-to-speech functionality works offline

---

## Future Enhancements

* Add voice authentication
* Integrate AI chatbot capabilities
* Support email and reminder management
* Add desktop application launcher
* Integrate smart home controls

---

## Author

**Grace Catherine J**
GitHub: https://github.com/gcj25

---

## License

This project is open source under the MIT License.
