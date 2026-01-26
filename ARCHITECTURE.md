# 🏗️ Architecture Documentation

This document provides a detailed technical overview of the **AI Analytics Agent**. It describes the system's design, component interactions, and data flow.

## 📐 System Design Guidelines

The application follows a **Modular Monolithic** pattern suitable for Streamlit applications. The core logic is separated into functional blocks that are orchestrated by the main Streamlit execution loop.

### Design Principles

- **Reactive UI**: The interface updates instantly based on user interactions and session state changes.
- **State Management**: `st.session_state` is used as the single source of truth for dynamic data (e.g., chat history, random seeds).
- **Component modularity**: Plotly charts and data generation are encapsulated in distinct functions.

## 🧩 Component Diagram

The following diagram details the internal structure of the `app.py` module:

```mermaid
classDiagram
    direction TB

    class StreamlitApp {
        +main_loop()
        +render_sidebar()
        +manage_state()
    }

    class DataGenerator {
        +generate_kpis()
        +generate_time_series()
        +generate_segments()
        +detect_anomalies()
    }

    class VisualizationLayer {
        +plot_revenue_chart()
        +plot_segmentation_scatter()
        +render_metrics()
    }

    class AI_Service {
        +process_query(prompt)
        +get_dummy_response()
        +call_external_llm()
    }

    StreamlitApp --> DataGenerator : Request Data
    DataGenerator --o StreamlitApp : Returns DataFrames
    StreamlitApp --> VisualizationLayer : Pass Data
    VisualizationLayer --o StreamlitApp : Returns Plotly Figures
    StreamlitApp --> AI_Service : User Questions
```

## 🔄 Data Flow

Understanding how data moves through the system is crucial for debugging and extending the application.

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit UI
    participant S as Session State
    participant D as Data Generator
    participant AI as AI Service

    Note over U, UI: Initial Load
    UI->>S: Check initialization
    S-->>UI: Return default state
    UI->>D: Request KPI Data
    D-->>UI: Return DataFrames

    Note over U, UI: User Interaction
    U->>UI: Selects "Sales Forecast"
    UI->>D: generate_forecast_data()
    D-->>UI: Return Forecast DF
    UI->>UI: Render Graph

    Note over U, UI: AI Chat
    U->>UI: Asks "Why is revenue down?"
    UI->>AI: get_ai_response(Query + Context)
    AI-->>UI: Returns Analysis
    UI->>S: Append to Chat History
    UI->>UI: Rerender Chat Window
```

## 💾 State Management

The application relies heavily on `st.session_state` to persist data between re-runs (a standard behavior of Streamlit).

| State Variable | Purpose | Type |
| :--- | :--- | :--- |
| `last_update` | Tracks the last refresh time | `datetime` |
| `chat_history` | Stores conversation messages | `list[dict]` |
| `revenue_base` | Base value for revenue simulation | `float` |
| `growth_base` | Base value for growth simulation | `float` |
| `anomaly_detection` | Toggle for anomaly checks | `bool` |

## 🔌 External Integrations

- **LLM APIs**: The system is designed to plug into OpenAI or other LLM providers. Currently, it supports a "Scripted Mode" for demonstration and structure for real API integration.
- **Plotly**: Used for all charting capabilities, allowing for interactive zooming and hovering.

## 🔮 Future Scalability

To scale this application, we recommend:
1. Moving data generation to a separate backend API (FastAPI/Flask).
2. Implementing a real database (PostgreSQL) instead of in-memory generation.
3. Caching expensive computations using `st.cache_data`.
