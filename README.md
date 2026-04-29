# 🚀 CrewAI Research-to-Report Pipeline

This project builds a **multi-agent AI system using CrewAI** that performs:

* 🔍 Research (Senior Researcher)
* 📊 Data Analysis (Data Analyst)
* ✍️ Report Writing (Content Writer)

Each agent works sequentially to generate a **final structured report**.

---

## 📁 Project Structure

```
crewai-research-report/
│── main.py
│── agents.py
│── tasks.py
│── tools.py
│── requirements.txt
│── .env
│── README.md
```

---

## ⚙️ Installation

### 1. Clone the repo

```
git clone https://github.com/YOUR_USERNAME/crewai-research-report.git
cd crewai-research-report
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in root:

```
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
```

---

## ▶️ Run the Project

```
python main.py
```

---

## 🧠 How It Works

1. **Research Agent**

   * Uses web search tool
   * Collects detailed information

2. **Data Analyst**

   * Processes data
   * Generates insights & charts

3. **Writer**

   * Converts analysis into final report

---

## 📄 Output

* Console output (final result)
* `report.md` file generated automatically

---

## 💡 Example Use Case

Change topic in `main.py`:

```
topic = "AI in Healthcare"
```

Output:

* Research summary
* Data insights
* Final markdown report

---

## 📦 Requirements

```
crewai
crewai-tools
openai
python-dotenv
```

---

## 🔗 Future Improvements

* Add Streamlit UI
* Deploy as API
* Add more agents (Editor, Reviewer)

---

## 👩‍💻 Author

GitHub: https://github.com/summykumari567

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
