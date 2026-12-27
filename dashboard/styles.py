
import streamlit as st


def apply_styles():

    st.markdown("""
    <style>

    /* Main dashboard */

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
        max-width: 1600px;
    }

    [data-testid="stAppViewContainer"] {
        background: #101010;
    }

    [data-testid="stHeader"] {
        background: rgba(16, 16, 16, 0.92);
        backdrop-filter: blur(8px);
    }

    /* Sidebar */

    [data-testid="stSidebar"] {
        background: #090909;
        border-right: 1px solid #292929;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        letter-spacing: 1px;
    }

    /* KPI cards */

    [data-testid="stMetric"] {
        background: linear-gradient(
            145deg,
            #242424,
            #191919
        );
        border: 1px solid #353535;
        border-top: 3px solid #E50914;
        border-radius: 14px;
        padding: 20px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.15);
        transition: border-color 0.2s ease,
                    transform 0.2s ease;
    }

    [data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        border-color: #E50914;
    }

    [data-testid="stMetricValue"] {
        font-size: 30px;
        font-weight: 750;
        color: #FFFFFF;
    }

    [data-testid="stMetricLabel"] {
        color: #B3B3B3;
        font-weight: 500;
    }

    /* Typography */

    h1 {
        font-size: 2.4rem;
        font-weight: 800;
        letter-spacing: -1px;
    }

    h2, h3 {
        font-weight: 650;
        letter-spacing: -0.3px;
    }

    /* Buttons */

    .stButton > button,
    .stDownloadButton > button {
        background-color: #E50914;
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        transition: background-color 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #B81D24;
        color: white;
    }

    /* Plotly chart containers */

    [data-testid="stPlotlyChart"] {
        background-color: #191919;
        border: 1px solid #303030;
        border-radius: 14px;
        padding: 8px;
        overflow: hidden;
    }

    /* Bordered content containers */

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 12px;
    }

    /* Text inputs and select menus */

    [data-baseweb="input"],
    [data-baseweb="select"] {
        border-radius: 8px;
    }

    /* Section separators */

    hr {
        border-color: #2C2C2C;
    }

    /* Respect reduced-motion preferences */

    @media (prefers-reduced-motion: reduce) {
        [data-testid="stMetric"],
        .stButton > button,
        .stDownloadButton > button {
            transition: none;
            transform: none;
        }
    }

    </style>
    """, unsafe_allow_html=True)
