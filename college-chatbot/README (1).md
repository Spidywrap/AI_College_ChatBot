# AI College Enquiry Chatbot

A rule-based chatbot built to automate student enquiries for college-related information. Students can ask questions about admissions, courses, fees, hostel, placements, and facilities — and get instant responses.

---

## Features

- Instant answers to common college enquiry questions
- Keyword-based matching engine built in Python
- Structured FAQ dataset in JSON format
- Simple and clean web interface (HTML, CSS, JavaScript)

---

## Project Structure

```
college-chatbot/
│
├── dataset/
│   └── faq_data.json        # FAQ question-answer pairs
│
├── src/
│   └── chatbot.py           # Core Python chatbot logic
│
└── web/
    ├── index.html           # Frontend interface
    ├── style.css            # Styling
    └── script.js            # Frontend interaction logic
```

---

## How It Works

1. User types a query in the web interface
2. The Python engine loads the FAQ dataset
3. Keywords in the query are matched against stored questions
4. The best matching answer is returned to the user

---

## Technologies Used

| Layer      | Technology              |
|------------|-------------------------|
| Language   | Python                  |
| Data       | JSON                    |
| Frontend   | HTML, CSS, JavaScript   |

---

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/Spidywrap/AI_College_ChatBot.git
   ```

2. Navigate to the project folder:
   ```bash
   cd AI_College_ChatBot/college-chatbot/src
   ```

3. Run the chatbot:
   ```bash
   python chatbot.py
   ```

4. Or open `web/index.html` directly in your browser for the frontend interface.

---

## Sample Questions You Can Ask

- What courses are offered?
- When do admissions start?
- What is the fee structure?
- Is hostel available?
- What are the placement opportunities?

---

## Future Improvements

- Connect frontend to Python backend using Flask
- Add more FAQ entries to the dataset
- Implement NLP-based intent recognition for smarter responses
- Deploy as a web application

---

## Author

**Mandapalli Rahul**  
B.Tech – CSE (AI & ML), Sreenidhi University  
[LinkedIn](https://in.linkedin.com/in/rahul-mandapalli-347912333) | [GitHub](https://github.com/Spidywrap)
