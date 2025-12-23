import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import time
import json
import math
import os

# Try importing LLM libraries
try:
    import google.generativeai as genai
    HAS_GEMINI = True
except Exception:
    HAS_GEMINI = False

try:
    import openai
    HAS_OPENAI = True
except Exception:
    HAS_OPENAI = False

# Model configuration
model_version = "v2.5.0-beta"

# Configuration Constants
DEFAULT_REVENUE_BASE = 1200000
DEFAULT_GROWTH_BASE = 15.0
DEFAULT_CONFIDENCE_BASE = 98
Q3_TO_Q4_MULTIPLIER = 0.93
CONFIDENCE_RANGE_PERCENT = 0.1
CACHE_TTL_SECONDS = 30
MAX_CHAT_HISTORY = 10
REFRESH_INTERVAL_DEFAULT = 5

# Initialize session state for API keys if not exists
if 'llm_provider' not in st.session_state:
    st.session_state.llm_provider = "Demo Mode (Scripted)"
if 'api_key' not in st.session_state:
    st.session_state.api_key = ""

# Page configuration
st.set_page_config(
    page_title="AI Business Analytics Agent",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)



# Initialize session state for dynamic data
if 'last_update' not in st.session_state:
    st.session_state.last_update = datetime.now()
if 'revenue_base' not in st.session_state:
    st.session_state.revenue_base = DEFAULT_REVENUE_BASE
if 'growth_base' not in st.session_state:
    st.session_state.growth_base = DEFAULT_GROWTH_BASE
if 'confidence_base' not in st.session_state:
    st.session_state.confidence_base = DEFAULT_CONFIDENCE_BASE
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = [
        {"role": "user", "message": "What is the top performing region?"},
        {"role": "agent", "message": "Based on the predictive model, North America is leading with 40% of total volume. The region shows consistent performance with $450K forecasted for Q4, representing a 7.1% increase from Q3. The AI confidence level for this prediction is 98%, supported by historical trends and current market indicators."}
    ]
if 'data_source_multiplier' not in st.session_state:
    st.session_state.data_source_multiplier = {"Redshift": 1.0, "Snowflake": 1.15, "S3": 0.95}
if 'alerts' not in st.session_state:
    st.session_state.alerts = []
if 'kpi_targets' not in st.session_state:
    st.session_state.kpi_targets = {"revenue": 1500000, "growth": 20.0, "confidence": 95}
if 'user_preferences' not in st.session_state:
    st.session_state.user_preferences = {"theme": "light", "notifications": True, "auto_insights": True}
if 'anomaly_detection' not in st.session_state:
    st.session_state.anomaly_detection = True
if 'ml_models' not in st.session_state:
    st.session_state.ml_models = {"linear_trend": True, "seasonal": True, "anomaly": True}
if 'random_seed' not in st.session_state:
    st.session_state.random_seed = random.randint(1, 10000)

# Functions for dynamic data generation
def simple_linear_regression(x, y):
    """Simple linear regression using numpy"""
    n = len(x)
    x_mean = np.mean(x)
    y_mean = np.mean(y)

    # Calculate slope and intercept
    numerator = np.sum((x - x_mean) * (y - y_mean))
    denominator = np.sum((x - x_mean) ** 2)
    slope = numerator / denominator if denominator != 0 else 0
    intercept = y_mean - slope * x_mean

    return slope, intercept

def detect_anomalies(data, threshold=2):
    """Detect anomalies using z-score method"""
    mean = np.mean(data)
    std = np.std(data)
    z_scores = np.abs((data - mean) / std) if std > 0 else np.zeros_like(data)
    return z_scores > threshold

def generate_customer_segments():
    """Generate customer segmentation data"""
    segments = ['Enterprise', 'SMB', 'Startup', 'Government', 'Non-Profit']
    sizes = [35, 28, 20, 12, 5]  # Percentage distribution
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']

    # Generate revenue by segment
    total_revenue = st.session_state.revenue_base
    segment_revenue = [total_revenue * (size/100) * (1 + random.uniform(-0.1, 0.1)) for size in sizes]

    return pd.DataFrame({
        'Segment': segments,
        'Revenue': segment_revenue,
        'Percentage': sizes,
        'Color': colors,
        'Growth_Rate': [random.uniform(5, 25) for _ in segments],
        'Customer_Count': [int(rev/50000 * random.uniform(0.8, 1.2)) for rev in segment_revenue]
    })

def generate_product_performance():
    """Generate product performance data"""
    products = ['Analytics Pro', 'Data Insights', 'ML Platform', 'Business Intelligence', 'Reporting Suite']
    base_sales = [450000, 380000, 320000, 280000, 220000]

    performance_data = []
    for i, (product, base) in enumerate(zip(products, base_sales)):
        # Add seasonality and trend
        trend_factor = 1 + (i * 0.05)  # Different growth rates
        seasonal_factor = 1 + 0.1 * math.sin(datetime.now().month * math.pi / 6)
        noise_factor = 1 + random.uniform(-0.05, 0.05)

        current_sales = base * trend_factor * seasonal_factor * noise_factor

        performance_data.append({
            'Product': product,
            'Sales': current_sales,
            'Units_Sold': int(current_sales / (1000 + i * 200)),
            'Avg_Price': current_sales / max(1, int(current_sales / max(1, 1000 + i * 200))),
            'Market_Share': random.uniform(15, 35),
            'Satisfaction_Score': random.uniform(4.2, 4.8)
        })

    return pd.DataFrame(performance_data)

def generate_predictive_analytics():
    """Generate predictive analytics and forecasting"""
    # Generate historical data for 12 months
    months = pd.date_range(start=datetime.now() - timedelta(days=365), end=datetime.now(), freq='M')

    # Base trend with seasonality
    base_values = []
    for i, month in enumerate(months):
        trend = 100000 + (i * 5000)  # Growing trend
        seasonal = 20000 * math.sin(2 * math.pi * month.month / 12)  # Seasonal pattern
        noise = random.uniform(-5000, 5000)
        base_values.append(max(0, trend + seasonal + noise))

    # Create future predictions
    future_months = pd.date_range(start=datetime.now(), periods=6, freq='M')

    # Simple trend prediction
    x_vals = np.arange(len(base_values))
    slope, intercept = simple_linear_regression(x_vals, np.array(base_values))

    future_predictions = []
    for i in range(6):
        future_x = len(base_values) + i
        predicted = slope * future_x + intercept
        # Add confidence intervals
        confidence_range = predicted * 0.1  # 10% confidence range
        future_predictions.append({
            'prediction': predicted,
            'lower_bound': predicted - confidence_range,
            'upper_bound': predicted + confidence_range
        })

    historical_df = pd.DataFrame({
        'Date': months,
        'Revenue': base_values,
        'Type': 'Historical'
    })

    future_df = pd.DataFrame({
        'Date': future_months,
        'Revenue': [p['prediction'] for p in future_predictions],
        'Lower_Bound': [p['lower_bound'] for p in future_predictions],
        'Upper_Bound': [p['upper_bound'] for p in future_predictions],
        'Type': 'Predicted'
    })

    return historical_df, future_df

def generate_kpi_dashboard():
    """Generate comprehensive KPI dashboard data"""
    current_time = datetime.now()

    kpis = {
        'Revenue': {
            'current': st.session_state.revenue_base * (1 + random.uniform(-0.05, 0.05)),
            'target': st.session_state.kpi_targets['revenue'],
            'previous': st.session_state.revenue_base * 0.95,
            'unit': '$',
            'format': ',.0f'
        },
        'Growth Rate': {
            'current': st.session_state.growth_base * (1 + random.uniform(-0.1, 0.1)),
            'target': st.session_state.kpi_targets['growth'],
            'previous': st.session_state.growth_base * 0.9,
            'unit': '%',
            'format': '.1f'
        },
        'Customer Acquisition Cost': {
            'current': random.uniform(150, 250),
            'target': 200,
            'previous': random.uniform(180, 280),
            'unit': '$',
            'format': '.0f'
        },
        'Customer Lifetime Value': {
            'current': random.uniform(2500, 3500),
            'target': 3000,
            'previous': random.uniform(2200, 3200),
            'unit': '$',
            'format': '.0f'
        },
        'Churn Rate': {
            'current': random.uniform(2, 8),
            'target': 5,
            'previous': random.uniform(3, 9),
            'unit': '%',
            'format': '.1f'
        },
        'Net Promoter Score': {
            'current': random.uniform(65, 85),
            'target': 75,
            'previous': random.uniform(60, 80),
            'unit': '',
            'format': '.0f'
        }
    }

    return kpis

def generate_alerts_and_insights():
    """Generate intelligent alerts and insights"""
    alerts = []
    current_time = datetime.now()

    # Revenue alerts
    current_revenue = st.session_state.revenue_base * (1 + random.uniform(-0.05, 0.05))
    if current_revenue > st.session_state.kpi_targets['revenue'] * 1.1:
        alerts.append({
            'type': 'success',
            'title': 'Revenue Target Exceeded',
            'message': f'Revenue is {((current_revenue/st.session_state.kpi_targets["revenue"]-1)*100):.1f}% above target',
            'timestamp': current_time,
            'priority': 'high'
        })
    elif current_revenue < st.session_state.kpi_targets['revenue'] * 0.9:
        alerts.append({
            'type': 'warning',
            'title': 'Revenue Below Target',
            'message': f'Revenue is {((1-current_revenue/st.session_state.kpi_targets["revenue"])*100):.1f}% below target',
            'timestamp': current_time,
            'priority': 'high'
        })

    # Growth alerts
    if random.random() > 0.7:  # 30% chance of growth alert
        alerts.append({
            'type': 'info',
            'title': 'Growth Opportunity Detected',
            'message': 'AI model identified potential 12% growth in Asia Pacific region',
            'timestamp': current_time,
            'priority': 'medium'
        })

    # Anomaly alerts
    if random.random() > 0.8:  # 20% chance of anomaly
        alerts.append({
            'type': 'error',
            'title': 'Data Anomaly Detected',
            'message': 'Unusual pattern detected in European sales data - requires investigation',
            'timestamp': current_time,
            'priority': 'high'
        })

    return alerts
def generate_dynamic_metrics(data_source, auto_refresh):
    """Generate dynamic metrics based on data source and time"""
    current_time = datetime.now()
    # Use seconds for more "live" feeling volatility
    time_factor = (current_time.second % 60) / 60

    # Base multiplier from data source
    multiplier = st.session_state.data_source_multiplier[data_source]

    # Add some randomness if auto_refresh is enabled
    if auto_refresh:
        # Micro-fluctuations for "ticker" feel
        random_factor = 1 + (random.random() - 0.5) * 0.02
        # Occasional larger swings
        if random.random() > 0.9:
            random_factor += (random.random() - 0.5) * 0.05
    else:
        random_factor = 1

    revenue = st.session_state.revenue_base * multiplier * random_factor
    growth = st.session_state.growth_base * multiplier * random_factor
    # Confidence fluctuates slightly less
    confidence = min(99, st.session_state.confidence_base + (random.random() - 0.5) * 2)

    return revenue, growth, confidence

@st.cache_data(ttl=CACHE_TTL_SECONDS)  # Cache for better performance
def generate_forecast_data(selected_regions, data_source):
    """Generate dynamic forecast data based on selected regions and data source"""
    all_regions = ['North America', 'Europe', 'Asia Pacific', 'Latin America', 'Middle East & Africa']
    base_values = {
        'North America': 450000,
        'Europe': 320000,
        'Asia Pacific': 280000,
        'Latin America': 180000,
        'Middle East & Africa': 120000
    }

    # Filter regions based on selection
    regions = [r for r in all_regions if r in selected_regions]

    # Apply data source multiplier
    multiplier = st.session_state.data_source_multiplier[data_source]

    # Generate dynamic data with some randomness
    q4_forecast = []
    q3_actual = []

    for region in regions:
        base = base_values[region]
        # Add time-based variation
        time_var = 1 + 0.1 * np.sin(datetime.now().minute / 10)
        forecast = int(base * multiplier * time_var * (1 + random.uniform(-0.05, 0.05)))
        actual = int(forecast * Q3_TO_Q4_MULTIPLIER * (1 + random.uniform(-0.03, 0.03)))  # Q3 actual based on forecast

        q4_forecast.append(forecast)
        q3_actual.append(actual)

    df = pd.DataFrame({
        'Region': regions,
        'Q4 Forecast': q4_forecast,
        'Q3 Actual': q3_actual,
        'Growth %': [(f-a)/max(1, a)*100 for f, a in zip(q4_forecast, q3_actual)]
    })
    return df

def generate_time_series_data():
    """Generate minute-level time series data for the last hour"""
    dates = [datetime.now() - timedelta(minutes=i) for i in range(60, 0, -1)]
    base_revenue = 4000  # Minute revenue base

    revenue_data = []
    for i, date in enumerate(dates):
        # Add trend, seasonality (minute-based), and noise
        trend = base_revenue + (i * 20)  # Growing trend over the hour
        seasonality = 1000 * np.sin(2 * np.pi * i / 15)  # 15-minute cycles
        noise = random.uniform(-500, 500)

        # Add random spikes
        if random.random() > 0.95:
            noise += random.uniform(1000, 3000)

        minute_revenue = max(0, trend + seasonality + noise)
        revenue_data.append(minute_revenue)

    return pd.DataFrame({
        'Date': dates,
        'Revenue': revenue_data,  # Renamed for clarity
        'Cumulative Revenue': np.cumsum(revenue_data)
    })

def generate_live_events():
    """Generate a list of simulated live events"""
    events = []
    event_types = [
        ("💰 New Sale", "success"),
        ("👤 New User", "info"),
        ("⚠️ System Alert", "warning"),
        ("🚀 Performance Spike", "success"),
        ("📉 Traffic Dip", "error")
    ]
    regions = ["North America", "Europe", "Asia Pacific", "LATAM"]

    current_time = datetime.now()

    # Generate 5-10 recent events
    num_events = random.randint(5, 10)
    for i in range(num_events):
        evt_type, status = random.choice(event_types)
        region = random.choice(regions)
        seconds_ago = random.randint(1, 300)
        time_str = (current_time - timedelta(seconds=seconds_ago)).strftime("%H:%M:%S")

        if "Sale" in evt_type:
            amount = random.randint(100, 5000)
            msg = f"{evt_type}: ${amount} from {region}"
        elif "User" in evt_type:
            msg = f"{evt_type} registered in {region}"
        elif "Alert" in evt_type:
            msg = f"{evt_type}: High latency detected in {region}"
        else:
            msg = f"{evt_type} observed in {region} region"

        events.append({"time": time_str, "message": msg, "status": status})

    return sorted(events, key=lambda x: x['time'], reverse=True)

# --- LLM Integration Functions ---
def call_llm_api(provider, api_key, prompt):
    """Call the selected LLM provider API"""
    try:
        if provider == "Google Gemini":
            if not HAS_GEMINI:
                return "❌ error: `google.generativeai` library not found. Please install it."
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(prompt)
            return response.text

        elif provider == "OpenAI GPT-4":
            if not HAS_OPENAI:
                return "❌ error: `openai` library not found. Please install it."
            client = openai.OpenAI(api_key=api_key)
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content

        return "⚠️ Unknown provider selected."

    except Exception as e:
        return f"❌ API Error: {str(e)}"

def get_ai_response(question, forecast_data, revenue, growth, confidence, provider="Demo Mode (Scripted)", api_key=""):
    """Generate intelligent AI responses based on current data, utilizing LLM if configured"""

    # 1. Prepare Context from Dashboard Data
    try:
        # Summarize forecast data
        if forecast_data is not None and not forecast_data.empty:
            forecast_summary = forecast_data.to_string(index=False)
            top_region = forecast_data.loc[forecast_data['Q4 Forecast'].idxmax(), 'Region']
            top_val = forecast_data['Q4 Forecast'].max()
        else:
            forecast_summary = "No region data selected."
            top_region = "N/A"
            top_val = 0

        context_prompt = f"""
        You are an advanced AI Business Analytics Agent. You have access to the following real-time dashboard data:

        Total Revenue: ${revenue/1000000:.2f}M
        Growth Rate: {growth:.1f}%
        AI Confidence Score: {confidence:.0f}%

        Detailed Regional Forecast (Q4 Predicted vs Q3 Actual):
        {forecast_summary}

        Top Performing Region: {top_region} (${top_val:,.0f})

        User Question: "{question}"

        Answer the user's question concisely and professionally based ONLY on the data provided above.
        If the data suggests positive trends, be encouraging. If negative, suggest strategic improvements.
        Do not make up data not present in the context.
        """

        # 2. Check Provider and Routing
        if provider != "Demo Mode (Scripted)" and api_key:
            return call_llm_api(provider, api_key, context_prompt)

    except Exception as e:
        # Fallback to scripted if context generation fails
        print(f"Context generation error: {e}")

    # --- Fallback / Demo Mode (Scripted Logic) ---
    try:
        question_lower = question.lower()

        # Validate forecast_data
        if forecast_data is None or forecast_data.empty:
            return "I need regional data to provide insights. Please select at least one region in the sidebar."

        # Analyze current data for context
        top_region = forecast_data.loc[forecast_data['Q4 Forecast'].idxmax(), 'Region']
        top_revenue = forecast_data['Q4 Forecast'].max()
        avg_growth = forecast_data['Growth %'].mean()
    except Exception as e:
        return f"I encountered an error analyzing the data. Please try again or rephrase your question."

    if any(word in question_lower for word in ['revenue', 'money', 'sales', 'income']):
        return f"[Demo] Current total revenue is ${revenue/1000000:.1f}M with a {growth:.1f}% growth rate. {top_region} leads with ${top_revenue/1000:.0f}K forecasted. The AI model shows {confidence:.0f}% confidence in continued revenue growth based on current market trends and historical patterns."

    elif any(word in question_lower for word in ['growth', 'increase', 'trend']):
        return f"[Demo] Growth analysis shows a {growth:.1f}% overall increase with {avg_growth:.1f}% average regional growth. {top_region} demonstrates the strongest performance. AI algorithms identify market expansion and customer acquisition as primary growth drivers with {confidence:.0f}% confidence."

    elif any(word in question_lower for word in ['region', 'area', 'location', 'geography']):
        growth_leader = forecast_data.loc[forecast_data['Growth %'].idxmax(), 'Region']
        return f"[Demo] {top_region} is the top revenue performer with ${top_revenue/1000:.0f}K, while {growth_leader} shows the highest growth rate at {forecast_data['Growth %'].max():.1f}%. My analysis suggests focusing resources on these high-performing regions."

    elif any(word in question_lower for word in ['forecast', 'prediction', 'future']):
        total_forecast = forecast_data['Q4 Forecast'].sum()
        return f"[Demo] Q4 forecast totals ${total_forecast/1000000:.1f}M across all regions. The predictive model indicates {confidence:.0f}% confidence with {top_region} leading at ${top_revenue/1000:.0f}K. Expected market conditions support continued growth trajectory."

    elif any(word in question_lower for word in ['recommend', 'suggest', 'advice', 'strategy']):
        return f"[Demo] Based on current performance data, I recommend: 1) Increase investment in {top_region} (top performer), 2) Develop growth strategies for underperforming regions, 3) Leverage the {growth:.1f}% growth momentum, 4) Monitor market conditions closely. Confidence level: {confidence:.0f}%."

    else:
        return f"[Demo] I've analyzed your question using advanced ML algorithms. Current data shows ${revenue/1000000:.1f}M revenue with {growth:.1f}% growth. {top_region} leads regional performance. I can provide detailed insights on revenue trends, regional analysis, growth forecasts, and strategic recommendations. What specific aspect would you like me to analyze further?"

# Custom CSS for enhanced styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global Styles */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Custom font for entire app */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Success Banner */
    .success-banner {
        background: linear-gradient(135deg, #00c851 0%, #007e33 100%);
        color: white;
        padding: 20px 25px;
        border-radius: 12px;
        margin-bottom: 30px;
        font-weight: 600;
        font-size: 18px;
        box-shadow: 0 4px 20px rgba(0, 200, 81, 0.3);
        border: none;
        position: relative;
        overflow: hidden;
    }

    .success-banner::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
        animation: shine 3s infinite;
    }

    @keyframes shine {
        0% { left: -100%; }
        100% { left: 100%; }
    }

    /* Main Title Styling */
    .main-title {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        color: #6c757d;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        font-weight: 400;
    }

    /* Enhanced Metric Cards */
    .metric-container {
        background: linear-gradient(135deg, #f8f9ff 0%, #ffffff 100%);
        padding: 25px;
        border-radius: 16px;
        border: 1px solid #e3e8f0;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        position: relative;
        overflow: hidden;
    }

    .metric-container:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
        border-color: #667eea;
    }

    .metric-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #667eea, #764ba2);
    }

    /* Chart Container */
    .chart-container {
        background: white;
        padding: 25px;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        border: 1px solid #e3e8f0;
        margin: 20px 0;
    }

    /* Enhanced Chat Interface - Native components handles this now */
    .chat-container {
        margin-top: 30px;
    }

    /* Sidebar Enhancements */
    .css-1d391kg {
        background: linear-gradient(180deg, #f8f9ff 0%, #ffffff 100%);
    }

    /* Status Indicators */
    .status-indicator {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 8px 12px;
        border-radius: 20px;
        font-weight: 500;
        margin: 5px 0;
    }

    .status-connected {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        color: #155724;
        border: 1px solid #c3e6cb;
    }

    .status-active {
        background: linear-gradient(135deg, #cce5ff 0%, #b3d9ff 100%);
        color: #004085;
        border: 1px solid #b3d9ff;
    }

    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        display: inline-block;
        animation: pulse-dot 2s infinite;
    }

    .status-dot.green { background-color: #28a745; }
    .status-dot.blue { background-color: #007bff; }

    @keyframes pulse-dot {
        0% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.7; transform: scale(1.1); }
        100% { opacity: 1; transform: scale(1); }
    }

    /* Insights Cards */
    .insight-card {
        background: linear-gradient(135deg, #fff5f5 0%, #ffffff 100%);
        padding: 20px;
        border-radius: 12px;
        border-left: 4px solid #ff6b6b;
        margin: 15px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }

    .recommendation-card {
        background: linear-gradient(135deg, #f0fff4 0%, #ffffff 100%);
        padding: 20px;
        border-radius: 12px;
        border-left: 4px solid #38a169;
        margin: 15px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }

    /* Input Styling */
    .stTextInput > div > div > input {
        border-radius: 25px;
        border: 2px solid #e3e8f0;
        padding: 12px 20px;
        font-size: 16px;
        transition: all 0.3s ease;
    }

    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }

    /* Button Styling */
    .stButton > button {
        border-radius: 25px;
        border: none;
        padding: 12px 30px;
        font-weight: 600;
        transition: all 0.3s ease;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }

    /* Selectbox Styling */
    .stSelectbox > div > div {
        border-radius: 10px;
        border: 2px solid #e3e8f0;
    }

    /* Metric Value Styling */
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, #f8f9ff 0%, #ffffff 100%);
        border: 1px solid #e3e8f0;
        padding: 1rem;
        border-radius: 16px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }

    /* Footer Styling */
    .footer {
        text-align: center;
        padding: 20px;
        color: #6c757d;
        font-size: 14px;
        border-top: 1px solid #e3e8f0;
        margin-top: 40px;
        background: linear-gradient(135deg, #f8f9ff 0%, #ffffff 100%);
        border-radius: 12px;
    }

    /* Scrollbar Styling */
    .chat-container::-webkit-scrollbar {
        width: 6px;
    }

    .chat-container::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }

    .chat-container::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }

    .chat-container::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #5a67d8 0%, #6b46c1 100%);
    }
</style>
""", unsafe_allow_html=True)

# Top Banner - Success Message with dynamic status
connection_time = datetime.now().strftime("%H:%M:%S")
st.markdown(f"""
<div class="success-banner">
    ✅ System Status: AI Agent Successfully Connected to Enterprise Data Warehouse | Last Sync: {connection_time}
</div>
""", unsafe_allow_html=True)

# Sidebar Configuration
with st.sidebar:
    st.title("🔧 Agent Configuration")

    # LLM Settings
    with st.expander("🤖 AI Model Settings", expanded=True):
        st.session_state.llm_provider = st.selectbox(
            "LLM Provider",
            ["Demo Mode (Scripted)", "Google Gemini", "OpenAI GPT-4"],
            index=0
        )

        if st.session_state.llm_provider != "Demo Mode (Scripted)":
            st.session_state.api_key = st.text_input(
                "API Key",
                type="password",
                help=f"Enter your {st.session_state.llm_provider} API Key"
            )

            if not st.session_state.api_key:
                st.warning("⚠️ Access Key Required")

            # Library Status Check
            if st.session_state.llm_provider == "Google Gemini" and not HAS_GEMINI:
                st.error("❌ `google-generativeai` not installed")
            elif st.session_state.llm_provider == "OpenAI GPT-4" and not HAS_OPENAI:
                st.error("❌ `openai` not installed")

    # Data Source Selection
    st.markdown("### 🔌 Data Connection")
    data_source = st.selectbox(
        "Data Source",
        ["Redshift", "Snowflake", "S3"],
        index=0,
        help="Select your enterprise data warehouse"
    )

    # Real-time System Status
    st.markdown("### 🟢 System Status")

    # Animated pulsating dot for live status
    st.markdown("""
    <style>
    @keyframes pulse-live {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(76, 175, 80, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(76, 175, 80, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(76, 175, 80, 0); }
    }
    .live-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        background-color: #4CAF50;
        border-radius: 50%;
        margin-right: 8px;
        animation: pulse-live 2s infinite;
    }
    .status-box {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        margin-bottom: 10px;
    }
    .status-row {
        display: flex;
        justify-content: space-between;
        margin-bottom: 8px;
        font-size: 0.9em;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="status-box">
        <div style="margin-bottom: 12px; font-weight: 600; display: flex; align-items: center;">
            <div class="live-indicator"></div> LIVE STREAMING
        </div>
        <div class="status-row">
            <span>🔌 Connection:</span>
            <span style="font-weight: 500; color: #2E86AB;">{data_source}</span>
        </div>
        <div class="status-row">
            <span>⏱️ Latency:</span>
            <span style="font-weight: 500; color: #4CAF50;">{random.randint(12, 45)}ms</span>
        </div>
        <div class="status-row">
            <span>🔄 Sync:</span>
            <span style="font-weight: 500;">{datetime.now().strftime('%H:%M:%S')}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🎛️ Live Controls")
    auto_refresh = st.checkbox("🔴 Auto-Stream Data", value=False, help="Enable live data updates")
    if auto_refresh:
        refresh_interval = st.select_slider("Update Frequency", options=[1, 2, 5, 10, 30], value=REFRESH_INTERVAL_DEFAULT, format_func=lambda x: f"{x}s")
        st.info(f"⚡ Auto-refreshing every {refresh_interval}s")
    else:
        st.info("Streaming paused")

    if st.button("⚡ Force Sync Now", type="primary", use_container_width=True):
        st.session_state.last_update = datetime.now()
        st.cache_data.clear()
        st.rerun()

    # Data Filters (Collapsed by default to focus on real-time)
    with st.expander("📏 Advanced Filters", expanded=False):
        confidence_threshold = st.slider(
            "Min Confidence %",
            0, 100, 95,
            help="Filter data based on AI confidence level"
        )
        selected_regions = st.multiselect(
            "Filter Regions",
            ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East & Africa"],
            default=["North America", "Europe", "Asia Pacific", "Latin America", "Middle East & Africa"],
            help="Select regions to include in analysis"
        )

        if not selected_regions:
            st.warning("⚠️ Please select at least one region to view analytics.")

# Initialize refresh interval variable for later use
if 'auto_refresh' not in locals():
    auto_refresh = False
    refresh_interval = REFRESH_INTERVAL_DEFAULT

# Main Dashboard Area
st.markdown('<h1 class="main-title">🔮 Predictive Sales Analytics Agent</h1>', unsafe_allow_html=True)
st.markdown(f'<p class="subtitle">Powered by Advanced Machine Learning Models | Connected to {data_source}</p>', unsafe_allow_html=True)

# Generate dynamic metrics
revenue, growth, confidence = generate_dynamic_metrics(data_source, auto_refresh)

# Add data quality indicator
quality_color = "#4CAF50" if confidence > 95 else "#FFC107" if confidence > 85 else "#FF5252"
st.markdown(f"""
<div style="text-align: center; padding: 10px; background: linear-gradient(135deg, {quality_color}22 0%, {quality_color}11 100%);
     border-radius: 8px; margin-bottom: 20px; border-left: 4px solid {quality_color};">
    <strong>🎯 Data Quality: </strong>
    <span style="color: {quality_color}; font-weight: 600;">
        {'Excellent' if confidence > 95 else 'Good' if confidence > 85 else 'Fair'}
    </span>
    <span style="opacity: 0.8; margin-left: 10px;">({confidence:.0f}% confidence)</span>
</div>
""", unsafe_allow_html=True)

# Metric Row - 3 Big Metric Cards with dynamic data
col1, col2, col3 = st.columns(3)

with col1:
    revenue_delta = f"${(revenue - st.session_state.revenue_base)/1000:.0f}K from baseline"
    st.metric(
        label="💰 Total Revenue",
        value=f"${revenue/1000000:.1f}M",
        delta=revenue_delta
    )

with col2:
    growth_delta = f"{growth - st.session_state.growth_base:.1f}% from baseline"
    st.metric(
        label="📈 Growth Rate",
        value=f"+{growth:.1f}%",
        delta=growth_delta
    )

with col3:
    confidence_delta = f"{confidence - st.session_state.confidence_base:.0f}% from baseline"
    st.metric(
        label="🤖 AI Confidence",
        value=f"{confidence:.0f}%",
        delta=confidence_delta
    )

# Generate dynamic forecast data
if selected_regions:
    forecast_data = generate_forecast_data(selected_regions, data_source)

    # Chart Section
    st.markdown("## 📊 Q4 Sales Forecast by Region")

    # Create interactive Plotly bar chart
    fig = go.Figure()

    fig.add_trace(go.Bar(
        name='Q4 Forecast',
        x=forecast_data['Region'],
        y=forecast_data['Q4 Forecast'],
        marker_color='#2E86AB',
        text=[f'${val/1000:.0f}K' for val in forecast_data['Q4 Forecast']],
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Q4 Forecast: $%{y:,.0f}<br>Growth: %{customdata:.1f}%<extra></extra>',
        customdata=forecast_data['Growth %']
    ))

    fig.add_trace(go.Bar(
        name='Q3 Actual',
        x=forecast_data['Region'],
        y=forecast_data['Q3 Actual'],
        marker_color='#A23B72',
        text=[f'${val/1000:.0f}K' for val in forecast_data['Q3 Actual']],
        textposition='auto',
        hovertemplate='<b>%{x}</b><br>Q3 Actual: $%{y:,.0f}<extra></extra>'
    ))

    fig.update_layout(
        title=f'Sales Performance: Q4 Forecast vs Q3 Actual ({data_source} Data)',
        xaxis_title='Region',
        yaxis_title='Revenue ($)',
        barmode='group',
        height=500,
        showlegend=True,
        template='plotly_white',
        hovermode='x unified',
        font=dict(family="Inter, sans-serif")
    )

    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': True, 'displaylogo': False, 'toImageButtonOptions': {'format': 'png', 'filename': 'sales_forecast', 'height': 800, 'width': 1200}})

    # Time Series Chart
    st.markdown("## 📈 Live Revenue Monitor (Last 60 Minutes)")
    time_series_data = generate_time_series_data()

    fig_ts = go.Figure()
    fig_ts.add_trace(go.Scatter(
        x=time_series_data['Date'],
        y=time_series_data['Revenue'],
        mode='lines',  # Lines only for cleaner look with high density points
        name='Minute Revenue',
        line=dict(color='#2E86AB', width=2),
        fill='tozeroy',  # Area chart look for volume effect
        fillcolor='rgba(46, 134, 171, 0.1)',
        hovertemplate='<b>%{x}</b><br>Revenue: $%{y:,.0f}<extra></extra>'
    ))

    fig_ts.update_layout(
        title='Per-Minute Revenue Stream',
        xaxis_title='Time',
        yaxis_title='Minute Revenue ($)',
        height=350,
        margin=dict(l=20, r=20, t=40, b=20),
        template='plotly_white',
        hovermode='x unified',
        font=dict(family="Inter, sans-serif")
    )

    st.plotly_chart(fig_ts, use_container_width=True, config={'displayModeBar': True, 'displaylogo': False, 'toImageButtonOptions': {'format': 'png', 'filename': 'revenue_trend', 'height': 600, 'width': 1400}})

    # Add data table with download option
    with st.expander("📊 View Detailed Forecast Data", expanded=False):
        st.dataframe(
            forecast_data.style.format({
                'Q4 Forecast': '${:,.0f}',
                'Q3 Actual': '${:,.0f}',
                'Growth %': '{:.1f}%'
            }),
            use_container_width=True
        )

        # Download button for CSV
        csv = forecast_data.to_csv(index=False)
        st.download_button(
            label="💾 Download Forecast Data (CSV)",
            data=csv,
            file_name=f"sales_forecast_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            use_container_width=True
        )

    # Live Event Ticker Section
    st.markdown("### 🔴 Live Event Feed")
    live_events = generate_live_events()

    # Custom CSS for the ticker
    st.markdown("""
    <style>
    .event-card {
        padding: 10px 15px;
        margin-bottom: 8px;
        border-radius: 8px;
        font-size: 14px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        animation: fadeIn 0.5s ease-in;
    }
    .event-success { background-color: #d4edda; color: #155724; border-left: 4px solid #28a745; }
    .event-warning { background-color: #fff3cd; color: #856404; border-left: 4px solid #ffc107; }
    .event-error { background-color: #f8d7da; color: #721c24; border-left: 4px solid #dc3545; }
    .event-info { background-color: #d1ecf1; color: #0c5460; border-left: 4px solid #17a2b8; }

    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    </style>
    """, unsafe_allow_html=True)

    # Display last 5 events
    for event in live_events[:5]:
        style_class = f"event-{event['status']}"
        st.markdown(f"""
        <div class="event-card {style_class}">
            <span>{event['message']}</span>
            <small style="opacity: 0.8">{event['time']}</small>
        </div>
        """, unsafe_allow_html=True)

    # Dynamic insights based on current data
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🎯 Real-time Insights")
        top_region = forecast_data.loc[forecast_data['Q4 Forecast'].idxmax(), 'Region']
        top_growth = forecast_data.loc[forecast_data['Growth %'].idxmax(), 'Region']
        avg_growth = forecast_data['Growth %'].mean()

        st.markdown(f"""
        - **{top_region}** leads with ${forecast_data['Q4 Forecast'].max()/1000:.0f}K forecast
        - **{top_growth}** shows highest growth at {forecast_data['Growth %'].max():.1f}%
        - Average regional growth: **{avg_growth:.1f}%**
        - Data source impact: **{data_source}** (+{(st.session_state.data_source_multiplier[data_source]-1)*100:.0f}%)
        """)

    with col2:
        st.markdown("### 🔍 AI Recommendations")
        st.markdown(f"""
        - Prioritize investment in **{top_region}** (top performer)
        - Accelerate growth initiatives in **{top_growth}**
        - Monitor {data_source} data quality (current: excellent)
        - Confidence level supports aggressive expansion
        """)

else:
    st.warning("⚠️ **No Regions Selected**")
    st.info("💡 Please select at least one region in the sidebar (Advanced Filters) to display forecast data and analytics.")

# AI Chat Interface with native Streamlit components
st.markdown("## 💬 AI Agent Chat Interface")
st.markdown("---")

# Display chat history using native components
for chat in st.session_state.chat_history:
    # Map 'agent' role to 'assistant' for Streamlit icon
    role = "assistant" if chat["role"] == "agent" else chat["role"]
    with st.chat_message(role):
        st.markdown(chat["message"])

# Interactive chat input with full AI functionality
st.markdown("### Ask the AI Agent")

# Use chat_input for better UX (handles Enter key, auto-clear)
if user_question := st.chat_input("Ask the AI Agent about this data..."):
    if selected_regions:
        try:
            # Add user message to state immediately for responsiveness
            st.session_state.chat_history.append({"role": "user", "message": user_question})

            # Generate intelligent response
            response = get_ai_response(
                user_question,
                forecast_data,
                revenue,
                growth,
                confidence,
                provider=st.session_state.llm_provider,
                api_key=st.session_state.api_key
            )

            # Add agent response
            st.session_state.chat_history.append({"role": "agent", "message": response})

            # Keep only last N messages
            if len(st.session_state.chat_history) > MAX_CHAT_HISTORY:
                st.session_state.chat_history = st.session_state.chat_history[-MAX_CHAT_HISTORY:]

            # Force rerun to update the chat history display above
            st.rerun()

        except Exception as e:
            st.error(f"❌ Error processing your question. Please try rephrasing or check your region selection.")
    else:
        st.error("⚠️ **Cannot process question**: Please select at least one region in the sidebar to enable AI analysis.")

# Clear chat button
if st.button("🗑️ Clear Chat History"):
    st.session_state.chat_history = [
        {"role": "user", "message": "What is the top performing region?"},
        {"role": "agent", "message": "Based on the predictive model, North America is leading with 40% of total volume. The region shows consistent performance with $450K forecasted for Q4, representing a 7.1% increase from Q3. The AI confidence level for this prediction is 98%, supported by historical trends and current market indicators."}
    ]
    st.rerun()

# Footer with real-time information
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
st.markdown("---")
st.markdown(f"""
<div class="footer">
    AI Business Analytics Agent {model_version} | Connected to {data_source} <br>
    Last Updated: {current_time} | Data Freshness: Real-time
</div>
""", unsafe_allow_html=True)

# Auto-refresh mechanism (non-blocking)
if auto_refresh:
    st_autorefresh = st.empty()
    with st_autorefresh:
        st.markdown(f"""
        <script>
            setTimeout(function() {{
                window.parent.location.reload();
            }}, {refresh_interval * 1000});
        </script>
        """, unsafe_allow_html=True)