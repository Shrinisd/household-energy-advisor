# ⚡ Household Energy Advisor

An AI-powered household electricity monitoring and recommendation system built using Python, Streamlit, Pandas and Groq AI.

The application analyzes household electricity consumption, identifies usage patterns, estimates electricity bills and provides personalized energy-saving recommendations.

## ✨ Features

- **Energy Consumption Analysis:** Analyze daily, weekly and monthly electricity usage.
- **Interactive Dashboard:** View total consumption, average usage and peak consumption.
- **Peak Usage Detection:** Identify days with unusually high electricity consumption.
- **AI-Powered Recommendations:** Generate practical energy-saving suggestions using Groq AI.
- **Electricity Bill Estimation:** Estimate bills using configurable progressive tariff slabs.
- **Savings Simulator:** Explore potential savings by reducing electricity consumption.
- **CSV Upload:** Upload household electricity datasets for analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| Groq API | AI-powered recommendations |
| Matplotlib / Streamlit Charts | Data visualization |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
household-energy-advisor/
│
├── app.py
├── analysis.py
├── billing.py
├── ai_advisor.py
├── generate_data.py
│
├── data/
│   └── energy_usage.csv
│
├── prompts/
│   └── usage_analysis.txt
│
├── test_ai.py
├── test_analysis.py
├── test_billing.py
│
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shrinisd/household-energy-advisor.git
cd household-energy-advisor
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install streamlit pandas python-dotenv groq
```

### 5. Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get an API key from [Groq Console](https://console.groq.com/).

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📊 Dataset Format

The application expects a CSV dataset containing:

| Column | Description |
|---|---|
| date | Electricity usage date |
| house_id | Household identifier |
| kwh_used | Electricity consumed in kWh |
| ac_hours | Daily AC usage in hours |
| occupants | Number of household occupants |
| avg_temp_c | Average temperature in Celsius |

## 🤖 AI Recommendation Engine

The AI module analyzes consumption summaries, peak usage days and recent electricity usage.

It generates:
- Overall consumption patterns.
- Important observations.
- Possible reasons for high consumption.
- Five practical electricity-saving recommendations.
- An overall recommendation.

## 💰 Electricity Bill Estimation

The billing module uses configurable progressive tariff slabs.

**Note:** The default tariff rates are illustrative and are not official electricity tariffs.

## 🔮 Future Enhancements

- Appliance-level electricity consumption analysis.
- Electricity demand forecasting using Machine Learning.
- Real-time smart meter integration.
- Household comparison and benchmarking.
- Cloud deployment and user authentication.

## 👨‍💻 Author

**Shrinivas H**

Electronics and Communication Engineering Student

[GitHub Profile](https://github.com/Shrinisd)

---

*Built to make household electricity consumption easier to understand and manage.*