# 📘 User Guide

Welcome to the **AI Analytics Agent**! This guide will help you navigate the dashboard and make the most of its features.

## 🧭 Dashboard Layout

The application is designed as a **Single-Page Live Dashboard**. Here is the layout:

```mermaid
graph TD
    Root[Main Window]

    subgraph Sidebar [Left Sidebar]
        Config1[LLM & API Settings]
        Config2[Data Connection]
        Config3[Live Controls & Status]
        Config4[Advanced Filters]
    end

    subgraph Main [Main Content Area]
        Metrics[Key Metrics Row]
        Chart1[Q4 Sales Forecast Chart]
        Chart2[Live Revenue Monitor]
        Feed[Live Event Feed]
        Insights[AI Insights & Recommendations]
        Chat[AI Agent Chat Interface]
    end

    Root --> Sidebar
    Root --> Main
    Main --> Metrics
    Metrics --> Chart1
    Chart1 --> Chart2
    Chart2 --> Feed
    Feed --> Insights
    Insights --> Chat
```

## 🟢 Key Features

### 1. KPI Dashboard
The top section immediately shows you the health of your business:
- **Total Revenue**: Current projected revenue.
- **Growth Rate**: Percentage increase/decrease.
- **Customer Satisfaction (CSAT)**: A score out of 10.

> **Tip**: These numbers update in real-time if "Live Mode" is enabled!

### 2. Interactive Charts
All charts in the application are interactive.
- **Hover**: Move your mouse over data points to see exact values.
- **Zoom**: Click and drag to zoom into a specific time period.
- **Download**: Click the camera icon in the top-right of any chart to save it as an image.

### 3. AI Chat Assistant 🤖
Located at the bottom or side of the dashboard, the AI Assistant is your data analyst.

**What you can ask:**
- *"Why did revenue drop yesterday?"*
- *"Predict sales for next Q4."*
- *"Identify our most valuable customer segment."*

The AI uses the current data context to provide relevant answers.

## ⚙️ Configuration

Use the **Sidebar** to customize your view:

| Setting | Description |
| :--- | :--- |
| **Data Source** | Connect to `Redshift`, `Snowflake`, or `S3` (Simulation). |
| **Live Controls** | Enable `Auto-Stream Data` and set refresh rate (1s - 30s). |
| **Advanced Filters** | Filter by `Region` or set minimum `AI Confidence %`. |

## ❓ Frequently Asked Questions

**Q: Can I connect my real Data Warehouse?**
A: Yes! Select "Redshift" or "Snowflake" in the sidebar. (Note: This demo version uses simulated data for these connections).

**Q: Is the data real?**
A: By default, the app runs in "Simulation Mode" to demonstrate features. Integration with real databases requires custom setup.

**Q: How accurate are the predictions?**
A: The predictions use statistical linear regression and are estimates based on historical trends.
