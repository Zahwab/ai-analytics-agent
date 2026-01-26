# 📘 User Guide

Welcome to the **AI Analytics Agent**! This guide will help you navigate the dashboard and make the most of its features.

## 🧭 Dashboard Layout

The application is divided into several key areas. Here is a visual map of the interface:

```mermaid
graph TD
    Root[Main Window]

    subgraph Sidebar [Left Sidebar]
        Control1[Settings & Configuration]
        Control2[Data Source Selection]
        Control3[Simulate Events]
    end

    subgraph Main [Main Content Area]
        Header[Key Metrics (KPIs)]
        Tab1[Overview Tab]
        Tab2[Predictions Tab]
        Tab3[Segments Tab]
        Chat[AI Assistant Panel]
    end

    Root --> Sidebar
    Root --> Main
    Main --> Header
    Header --> Tab1
    Tab1 --> Chart1[Revenue & Growth Charts]
    Tab2 --> Chart2[Forecast Models]
    Tab3 --> Chart3[Customer Clusters]
    Main --> Chat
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
| **Data Source** | switch between `Demo Data` (simulated) or `Upload CSV` (your data). |
| **Model Sensitivity** | Adjust how reactive the anomaly detection is (Low/Medium/High). |
| **Refresh Rate** | Set how often the dashboard updates (in seconds). |

## ❓ Frequently Asked Questions

**Q: Can I upload my own data?**
A: Yes! Select "Upload CSV" in the sidebar. Ensure your CSV has columns for `Date`, `Revenue`, and `Customers`.

**Q: Is the data real?**
A: By default, the app runs in "Simulation Mode" to demonstrate features. Integration with real databases requires custom setup.

**Q: How accurate are the predictions?**
A: The predictions use statistical linear regression and are estimates based on historical trends.
