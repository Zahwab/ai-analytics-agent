# 🤖 AI Analytics Agent

![Project Status](https://img.shields.io/badge/status-active-success.svg)
![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-ff4b4b.svg)

## 📖 Overview

**AI Analytics Agent** is a powerful, interactive dashboard built with Streamlit that leverages AI to provide deep insights into business data. It combines traditional analytics (KPIs, forecasting, segmentation) with Generative AI (LLMs) to allow users to ask questions about their data in natural language.

The application features a modern, responsive UI with real-time data simulation, anomaly detection, and predictive modeling.

## ✨ Key Features

- **📊 Comprehensive KPI Dashboard**: Real-time tracking of Revenue, Growth, and Customer Satisfaction.
- **🤖 AI-Powered Insights**: Integrated Chatbot to answer questions about data trends and forecasts.
- **📈 Predictive Analytics**: Time-series forecasting and trend analysis using machine learning.
- **👥 Customer Segmentation**: Clustering analysis to identify key customer groups.
- **🚨 Anomaly Detection**: Automated detection of unusual patterns in data.
- **📱 Responsive Design**: A sleek, glassmorphism-inspired UI that works on all devices.

## 🏗️ System Architecture

The following diagram illustrates the high-level architecture of the AI Analytics Agent:

```mermaid
graph TD
    User([👤 End User])

    subgraph Frontend [🖥️ Streamlit Frontend]
        UI[User Interface]
        Sidebar[Sidebar Controls]
        Charts[Plotly Charts]
        Chat[Chat Interface]
    end

    subgraph Core [⚙️ Application Logic]
        DataGen[Data Generators]
        MLModels[ML & Forecasting]
        Anomaly[Anomaly Detection]
        State[Session State Mgmt]
    end

    subgraph AI [🧠 AI Layer]
        LLMHub[LLM Integration]
        PromptEng[Prompt Engineering]
    end

    User -->|Interacts| UI
    UI -->|Triggers| DataGen
    UI -->|Displays| Charts
    User -->|Asks Questions| Chat
    Chat -->|Queries| LLMHub
    DataGen -->|Feeds| MLModels
    MLModels -->|Results| Charts
    DataGen -->|Checks| Anomaly
    Anomaly -->|Alerts| UI
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/ai-analytics-agent.git
   cd ai-analytics-agent
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: If `requirements.txt` is missing, you can install the main packages directly: `pip install streamlit plotly pandas numpy`)*

### Running the Application

To start the dashboard, run the following command in your terminal:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## 📂 Project Structure

```mermaid
classDiagram
    class App {
        +run()
        +setup_page()
    }
    class DataEngine {
        +generate_kpis()
        +generate_forecast()
    }
    class Views {
        +render_dashboard()
        +render_sidebar()
    }

    App --> Views : Renders
    App --> DataEngine : Uses
```

## 🛠️ Built With

- **[Streamlit](https://streamlit.io/)** - The core framework for the web app.
- **[Plotly](https://plotly.com/)** - For interactive and beautiful visualizations.
- **[Pandas](https://pandas.pydata.org/)** & **[NumPy](https://numpy.org/)** - For data manipulation and analysis.
