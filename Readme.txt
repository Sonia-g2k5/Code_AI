 CodeAI - YouTube Learning Bot
Instantly find relevant video tutorials for Data Structures and Algorithms (DSA) topics, powered by the YouTube Data API.

The CodeAI YouTube Bot is a quick, single-page web application designed for students and developers. It uses a clean, dark-themed Gradio interface with a dynamic particle background.

 Features
DSA Video Search: Quickly search for high-quality instructional videos on any Data Structure or Algorithm topic (e.g., "Merge Sort," "Dijkstra's Algorithm").

Embedded Player: Videos are automatically embedded directly into the application output for instant viewing.

Gradio Interface: Built on Gradio for rapid deployment and easy sharing.

Custom Dark Theme: Features a unique, space-like dark theme with animated background particles defined purely via CSS.

Robust Error Handling: Alerts the user if the YouTube API Key is invalid or if no video is found for the query.

 Installation
To run this application locally, follow these simple steps:

Prerequisites
You need Python 3.8+ installed on your system.

1. Clone the repository (or save the file)
If you have cloned the project, navigate to the directory. If you just have the single file, ensure it is named youtube_bot.py.

2. Install Dependencies
The application relies on gradio for the front-end and requests for the API calls.

pip install gradio requests

 Usage
1. API Key Setup (Crucial)
 WARNING: The API key in the code (youtube_bot.py) is a placeholder and will likely not work.

You must obtain a valid YouTube Data API v3 key from the Google Cloud Console and replace the placeholder in youtube_bot.py:

# youtube_bot.py (Find this line and replace the string)
YOUTUBE_API_KEY = "YOUR_NEW_API_KEY_GOES_HERE"

2. Run the Application
Execute the Python script from your terminal:

python youtube_bot.py

The application will launch a web server and provide you with a local URL (usually http://127.0.0.1:7860). Open this link in your web browser.

 Tech Stack
Core Framework: Python

Web Interface: Gradio

API Client: requests

Data Source: YouTube Data API v3

 Demo
(Replace this section with a screenshot or GIF of your running application)

Screenshot Placeholder



