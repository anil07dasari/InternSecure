
import streamlit as st
import requests
import os


API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/api").rstrip("/")
API_TIMEOUT = 15

st.set_page_config(
    page_title="VerifIntern | Student Trust Shield",
    page_icon="🛡️",
    layout="wide"
)


# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
    color: #f8fafc;
}

div[data-testid="stForm"], div[data-testid="stVerticalBlock"] > div > div > div > div[data-testid="stVerticalBlock"] {
    background: rgba(255, 255, 255, 0.03) !important;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    padding: 1.5rem;
}

.stTextInput input, .stTextArea textarea, .stSelectbox select {
    background: rgba(15, 23, 42, 0.6) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    color: white !important;
    border-radius: 8px !important;
}

.stButton > button, .stFormSubmitButton > button {
    background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.5rem 1.5rem !important;
    font-weight: 600 !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover, .stFormSubmitButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 15px rgba(139, 92, 246, 0.4) !important;
}

h1, h2, h3 {
    color: #e2e8f0 !important;
    font-weight: 700 !important;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 2rem;
    justify-content: center;
}

.stTabs [data-baseweb="tab"] {
    color: #94a3b8 !important;
}

.stTabs [aria-selected="true"] {
    color: #3b82f6 !important;
    border-bottom-color: #3b82f6 !important;
}

[data-testid="stMetricValue"] {
    font-size: 2.5rem !important;
    font-weight: 700 !important;
    background: -webkit-linear-gradient(#60a5fa, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
</style>
""", unsafe_allow_html=True)


# Main UI
st.markdown(
    "<h1 style='text-align: center; margin-bottom: 0;'>🛡️ VerifIntern</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align: center; color: #94a3b8; font-size: 1.2rem; margin-bottom: 2rem;'>Automated Recruiter & Internship Trust Shield</p>",
    unsafe_allow_html=True
)


tab1, tab2 = st.tabs(["🔍 Analyze Company", "📢 Report Scam"])


# Company Analysis
with tab1:

    st.markdown(
        "<h3 style='text-align: center;'>🔎 Company Trust Profile Verification</h3>",
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        search_query = st.text_input(
            "Enter company or recruiter domain name:",
            placeholder="e.g. Sketchy Tech Solutions"
        )

        analyze_btn = st.button(
            "Analyze Trust Profile",
            use_container_width=True
        )

    if analyze_btn:

        search_query = search_query.strip()

        if search_query:

            with st.spinner("Executing OSINT verification engines..."):

                try:
                    response = requests.get(
                        f"{API_URL}/search",
                        params={"name": search_query},
                        timeout=API_TIMEOUT
                    )

                    response.raise_for_status()

                    result = response.json()

                    if not isinstance(result, dict):
                        st.error("Invalid response received from backend.")
                    else:
                        st.divider()

                        # Status Indicator
                        status = result.get(
                            'verification_status',
                            'UNKNOWN'
                        )

                        if "SAFE" in status:
                            st.success(f"**Verification Status:** {status}")

                        elif "CAUTION" in status:
                            st.warning(f"**Verification Status:** {status}")

                        else:
                            st.error(f"**Verification Status:** {status}")

                        st.markdown("<br>", unsafe_allow_html=True)

                        # Metrics Grid
                        m1, m2, m3 = st.columns(3)

                        with m1:
                            st.metric(
                                "Trust Score",
                                f"{result.get('trust_score', 0)} / 100"
                            )

                        with m2:
                            st.metric(
                                "Domain Age",
                                f"{result.get('domain_age_months', 0)} months"
                            )

                        with m3:
                            st.metric(
                                "Total Incident Flags",
                                result.get('total_scam_reports', 0)
                            )

                        st.markdown("<br>", unsafe_allow_html=True)

                        # Detailed Intelligence
                        st.markdown("#### Detailed Intelligence")

                        details_col1, details_col2 = st.columns(2)

                        with details_col1:
                            st.info(
                                f"**Target Domain:** {result.get('domain', 'N/A')}"
                            )

                        with details_col2:

                            money_reports = result.get(
                                'money_demanded_reports',
                                0
                            )

                            if money_reports > 0:
                                st.error(
                                    f"**Financial Demands Flagged:** {money_reports}"
                                )
                            else:
                                st.info("**Financial Demands Flagged:** 0")

                except requests.exceptions.Timeout:
                    st.error(
                        "Backend request timed out. Please try again."
                    )

                except requests.exceptions.ConnectionError:
                    st.error(
                        "Could not connect to backend. Ensure main.py is running."
                    )

                except requests.exceptions.HTTPError as e:
                    st.error(
                        f"Backend returned an HTTP error: {e}"
                    )

                except (ValueError, requests.exceptions.JSONDecodeError):
                    st.error(
                        "Invalid JSON response received from backend."
                    )

                except requests.exceptions.RequestException as e:
                    st.error(
                        f"API request failed: {e}"
                    )

                except (TypeError, AttributeError) as e:
                    st.error(
                        f"Unexpected backend response format: {e}"
                    )

        else:
            st.info("Please enter a company or recruiter name.")


# Scam Reporting
with tab2:

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.markdown(
            "<h3 style='text-align: center;'>🚨 Submit Incident Report</h3>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<p style='text-align: center; color: #94a3b8;'>Help protect fellow students by crowdsourcing risk signals.</p>",
            unsafe_allow_html=True
        )

        with st.form("report_form", clear_on_submit=True):

            fcol1, fcol2 = st.columns(2)

            with fcol1:
                c_name = st.text_input("Company Name*")

            with fcol2:
                channel = st.selectbox(
                    "Communication Channel*",
                    ["WhatsApp", "Telegram", "Gmail", "LinkedIn DM", "Other"]
                )

            demanded_cash = st.checkbox(
                "Did they ask you for money upfront? (Registration, security deposit, training fees)"
            )

            desc = st.text_area(
                "Incident Description*",
                placeholder="Provide a brief description of what happened..."
            )

            st.markdown("<br>", unsafe_allow_html=True)

            submitted = st.form_submit_button(
                "Submit Incident Record",
                use_container_width=True
            )

            if submitted:

                c_name = c_name.strip()
                desc = desc.strip()

                if c_name and desc:

                    payload = {
                        "company_name": c_name,
                        "communication_channel": channel,
                        "asked_for_money": demanded_cash,
                        "scam_description": desc
                    }

                    try:
                        res = requests.post(
                            f"{API_URL}/report",
                            json=payload,
                            timeout=API_TIMEOUT
                        )

                        res.raise_for_status()

                        st.success(
                            "✅ Report successfully submitted. Thank you for protecting the community!"
                        )

                    except requests.exceptions.Timeout:
                        st.error(
                            "Request timed out. Please check your connection and try again."
                        )

                    except requests.exceptions.ConnectionError:
                        st.error(
                            "Could not connect to backend. Ensure main.py is running."
                        )

                    except requests.exceptions.HTTPError as e:
                        st.error(
                            f"Backend rejected the report: {e}"
                        )

                    except requests.exceptions.RequestException as e:
                        st.error(
                            f"Error submitting report: {e}"
                        )

                else:
                    st.warning(
                        "Please fill in all required fields marked with *."
                    )
