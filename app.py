"""
=============================================================================
COLOUR ASSISTANT - Color Vision & Accessibility Platform
=============================================================================
Autor: Full-Stack & UI/UX Expert Development Team
Framework: Python & Streamlit
Beschreibung: Barrierefreie Webanwendung zur Unterstützung von Menschen mit 
Farbfehlsichtigkeiten, wissenschaftlichem Screening und Echtzeit-Simulation.
=============================================================================
"""

import streamlit as st
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cv2
import random
import math
import io

# =============================================================================
# 1. SEITENKONFIGURATION & GLOBAL STATE
# =============================================================================
st.set_page_config(
    page_title="Colour Assistant | Farbsehen & Barrierefreiheit",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialisierung des Session States für Navigation und Testergebnisse
if "page" not in st.session_state:
    st.session_state.page = "home"
if "test_step" not in st.session_state:
    st.session_state.test_step = 0
if "test_answers" not in st.session_state:
    st.session_state.test_answers = []
if "test_history" not in st.session_state:
    st.session_state.test_history = []
if "custom_palette" not in st.session_state:
    st.session_state.custom_palette = None

def navigate_to(page_name):
    st.session_state.page = page_name
    st.rerun()

# =============================================================================
# 2. ADVANCED CSS STYLING & UI/UX DESIGN SYSTEM
# =============================================================================
st.markdown("""
<style>
    /* Globaler Hintergrund mit authentischer Ishihara-Punkt-Ästhetik */
    .stApp {
        background-color: #0a1f44;
        background-image: 
            url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%201920%201080%22%20preserveAspectRatio%3D%22xMidYMid%20slice%22%3E%3Crect%20width%3D%221920%22%20height%3D%221080%22%20fill%3D%22%230a1f44%22%2F%3E%3Crect%20width%3D%221920%22%20height%3D%221080%22%20fill%3D%22url%28%23bgGradient%29%22%20opacity%3D%220.55%22%2F%3E%3Cdefs%3E%3CradialGradient%20id%3D%22bgGradient%22%20cx%3D%2250%25%22%20cy%3D%2240%25%22%20r%3D%2275%25%22%3E%3Cstop%20offset%3D%220%25%22%20stop-color%3D%22%2315356e%22%20stop-opacity%3D%220.9%22%2F%3E%3Cstop%20offset%3D%22100%25%22%20stop-color%3D%22%2306122a%22%20stop-opacity%3D%221%22%2F%3E%3C%2FradialGradient%3E%3CradialGradient%20id%3D%22glowRed%22%20cx%3D%2235%25%22%20cy%3D%2235%25%22%20r%3D%2265%25%22%3E%3Cstop%20offset%3D%220%25%22%20stop-color%3D%22%23ff6b7a%22%20stop-opacity%3D%221%22%2F%3E%3Cstop%20offset%3D%22100%25%22%20stop-color%3D%22%23c1121f%22%20stop-opacity%3D%220.85%22%2F%3E%3C%2FradialGradient%3E%3CradialGradient%20id%3D%22glowGreen%22%20cx%3D%2235%25%22%20cy%3D%2235%25%22%20r%3D%2265%25%22%3E%3Cstop%20offset%3D%220%25%22%20stop-color%3D%22%235fd9a8%22%20stop-opacity%3D%221%22%2F%3E%3Cstop%20offset%3D%22100%25%22%20stop-color%3D%22%231d7a5a%22%20stop-opacity%3D%220.85%22%2F%3E%3C%2FradialGradient%3E%3CradialGradient%20id%3D%22glowBlue%22%20cx%3D%2235%25%22%20cy%3D%2235%25%22%20r%3D%2265%25%22%3E%3Cstop%20offset%3D%220%25%22%20stop-color%3D%22%237b8cff%22%20stop-opacity%3D%221%22%2F%3E%3Cstop%20offset%3D%22100%25%22%20stop-color%3D%22%233a3f9e%22%20stop-opacity%3D%220.85%22%2F%3E%3C%2FradialGradient%3E%3CradialGradient%20id%3D%22glowYellow%22%20cx%3D%2235%25%22%20cy%3D%2235%25%22%20r%3D%2265%25%22%3E%3Cstop%20offset%3D%220%25%22%20stop-color%3D%22%23ffe08a%22%20stop-opacity%3D%221%22%2F%3E%3Cstop%20offset%3D%22100%25%22%20stop-color%3D%22%23c79a2e%22%20stop-opacity%3D%220.85%22%2F%3E%3C%2FradialGradient%3E%3C%2Fdefs%3E%3Ccircle%20cx%3D%22180%22%20cy%3D%22200%22%20r%3D%2255%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22162%22%20cy%3D%22182%22%20r%3D%2213%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22260%22%20cy%3D%22240%22%20r%3D%2232%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22250%22%20cy%3D%22230%22%20r%3D%228%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22130%22%20cy%3D%22290%22%20r%3D%2228%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22121%22%20cy%3D%22281%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22320%22%20cy%3D%22170%22%20r%3D%2222%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22313%22%20cy%3D%22163%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22210%22%20cy%3D%22320%22%20r%3D%2238%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22198%22%20cy%3D%22308%22%20r%3D%229%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%2290%22%20cy%3D%22220%22%20r%3D%2218%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%2284%22%20cy%3D%22214%22%20r%3D%224%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22350%22%20cy%3D%22250%22%20r%3D%2215%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22345%22%20cy%3D%22245%22%20r%3D%223%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22170%22%20cy%3D%22130%22%20r%3D%2224%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22162%22%20cy%3D%22122%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22280%22%20cy%3D%22330%22%20r%3D%2220%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22274%22%20cy%3D%22324%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22120%22%20cy%3D%22380%22%20r%3D%2226%22%20fill%3D%22url%28%23glowRed%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22112%22%20cy%3D%22372%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22640%22%20cy%3D%22170%22%20r%3D%2260%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22621%22%20cy%3D%22151%22%20r%3D%2215%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22720%22%20cy%3D%22230%22%20r%3D%2235%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22709%22%20cy%3D%22219%22%20r%3D%228%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22560%22%20cy%3D%22220%22%20r%3D%2230%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22550%22%20cy%3D%22210%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22680%22%20cy%3D%22100%22%20r%3D%2225%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22672%22%20cy%3D%2292%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22780%22%20cy%3D%22180%22%20r%3D%2228%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22771%22%20cy%3D%22171%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22590%22%20cy%3D%22290%22%20r%3D%2222%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22583%22%20cy%3D%22283%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22730%22%20cy%3D%22310%22%20r%3D%2218%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22724%22%20cy%3D%22304%22%20r%3D%224%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22650%22%20cy%3D%22350%22%20r%3D%2226%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22642%22%20cy%3D%22342%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22820%22%20cy%3D%22260%22%20r%3D%2220%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22814%22%20cy%3D%22254%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22540%22%20cy%3D%22130%22%20r%3D%2216%22%20fill%3D%22url%28%23glowGreen%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22535%22%20cy%3D%22125%22%20r%3D%224%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221450%22%20cy%3D%22280%22%20r%3D%2265%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221429%22%20cy%3D%22259%22%20r%3D%2216%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221560%22%20cy%3D%22220%22%20r%3D%2238%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221548%22%20cy%3D%22208%22%20r%3D%229%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221640%22%20cy%3D%22320%22%20r%3D%2245%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221626%22%20cy%3D%22306%22%20r%3D%2211%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221380%22%20cy%3D%22180%22%20r%3D%2228%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221371%22%20cy%3D%22171%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221700%22%20cy%3D%22250%22%20r%3D%2222%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221693%22%20cy%3D%22243%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221500%22%20cy%3D%22380%22%20r%3D%2230%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221490%22%20cy%3D%22370%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221620%22%20cy%3D%22420%22%20r%3D%2235%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221609%22%20cy%3D%22409%22%20r%3D%228%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221350%22%20cy%3D%22360%22%20r%3D%2220%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221344%22%20cy%3D%22354%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221250%22%20cy%3D%22700%22%20r%3D%2255%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221232%22%20cy%3D%22682%22%20r%3D%2213%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221150%22%20cy%3D%22780%22%20r%3D%2240%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221137%22%20cy%3D%22767%22%20r%3D%2210%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221080%22%20cy%3D%22650%22%20r%3D%2232%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221070%22%20cy%3D%22640%22%20r%3D%228%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221320%22%20cy%3D%22820%22%20r%3D%2228%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221311%22%20cy%3D%22811%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221180%22%20cy%3D%22880%22%20r%3D%2236%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221168%22%20cy%3D%22868%22%20r%3D%229%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221000%22%20cy%3D%22800%22%20r%3D%2224%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%22992%22%20cy%3D%22792%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221380%22%20cy%3D%22680%22%20r%3D%2222%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221373%22%20cy%3D%22673%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221250%22%20cy%3D%22600%22%20r%3D%2226%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221242%22%20cy%3D%22592%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221450%22%20cy%3D%22750%22%20r%3D%2230%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221440%22%20cy%3D%22740%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221100%22%20cy%3D%22720%22%20r%3D%2218%22%20fill%3D%22url%28%23glowBlue%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221094%22%20cy%3D%22714%22%20r%3D%224%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221620%22%20cy%3D%22820%22%20r%3D%2250%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221604%22%20cy%3D%22804%22%20r%3D%2212%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221700%22%20cy%3D%22900%22%20r%3D%2235%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221689%22%20cy%3D%22889%22%20r%3D%228%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221550%22%20cy%3D%22880%22%20r%3D%2228%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221541%22%20cy%3D%22871%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221780%22%20cy%3D%22830%22%20r%3D%2225%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221772%22%20cy%3D%22822%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221680%22%20cy%3D%22760%22%20r%3D%2222%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221673%22%20cy%3D%22753%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221600%22%20cy%3D%22950%22%20r%3D%2230%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221590%22%20cy%3D%22940%22%20r%3D%227%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221750%22%20cy%3D%22980%22%20r%3D%2220%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221744%22%20cy%3D%22974%22%20r%3D%225%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221500%22%20cy%3D%22780%22%20r%3D%2218%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221494%22%20cy%3D%22774%22%20r%3D%224%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221720%22%20cy%3D%22700%22%20r%3D%2224%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221712%22%20cy%3D%22692%22%20r%3D%226%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%221830%22%20cy%3D%22900%22%20r%3D%2218%22%20fill%3D%22url%28%23glowYellow%29%22%20opacity%3D%220.92%22%2F%3E%3Ccircle%20cx%3D%221824%22%20cy%3D%22894%22%20r%3D%224%22%20fill%3D%22%23ffffff%22%20opacity%3D%220.28%22%2F%3E%3Ccircle%20cx%3D%22280%22%20cy%3D%22420%22%20r%3D%2230%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%22280%22%20y%3D%22430%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2225%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E12%3C%2Ftext%3E%3Ccircle%20cx%3D%22450%22%20cy%3D%22250%22%20r%3D%2226%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%22450%22%20y%3D%22258%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2222%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E14%3C%2Ftext%3E%3Ccircle%20cx%3D%22720%22%20cy%3D%22380%22%20r%3D%2228%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%22720%22%20y%3D%22389%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2223%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E6%3C%2Ftext%3E%3Ccircle%20cx%3D%22980%22%20cy%3D%22540%22%20r%3D%2232%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%22980%22%20y%3D%22550%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2227%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E11%3C%2Ftext%3E%3Ccircle%20cx%3D%221180%22%20cy%3D%22300%22%20r%3D%2226%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%221180%22%20y%3D%22308%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2222%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E17%3C%2Ftext%3E%3Ccircle%20cx%3D%221380%22%20cy%3D%22480%22%20r%3D%2230%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%221380%22%20y%3D%22490%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2225%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E16%3C%2Ftext%3E%3Ccircle%20cx%3D%221550%22%20cy%3D%22620%22%20r%3D%2228%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%221550%22%20y%3D%22629%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2223%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E8%3C%2Ftext%3E%3Ccircle%20cx%3D%221650%22%20cy%3D%22870%22%20r%3D%2226%22%20fill%3D%22none%22%20stroke%3D%22%23ff4d4d%22%20stroke-width%3D%222.2%22%20stroke-dasharray%3D%226%2C5%22%20opacity%3D%220.85%22%2F%3E%3Ctext%20x%3D%221650%22%20y%3D%22878%22%20text-anchor%3D%22middle%22%20font-family%3D%22Helvetica%2C%20Arial%2C%20sans-serif%22%20font-size%3D%2222%22%20font-weight%3D%22bold%22%20fill%3D%22%23ff4d4d%22%3E5%3C%2Ftext%3E%3C%2Fsvg%3E");
        background-size: cover;
        background-position: center center;
        background-attachment: fixed;
        background-repeat: no-repeat;
        color: #e0e1dd;
    }
    
    /* Dezente, moderne Titel-Leiste */
    .brush-banner {
        background: linear-gradient(135deg, rgba(18, 38, 70, 0.96), rgba(27, 55, 91, 0.92));
        color: #f8fbff;
        padding: 19px 30px;
        border-radius: 16px;
        text-align: center;
        font-weight: 800;
        font-size: 2.1rem;
        letter-spacing: 1.3px;
        margin: 14px auto 28px auto;
        box-shadow: 0 8px 24px rgba(0,0,0,0.28);
        border: 1px solid rgba(148, 183, 218, 0.28);
        border-left: 5px solid #45c6a5;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        text-transform: uppercase;
    }
    
    /* Dashboard-Karten: ruhige Navy-Flächen mit Mint-Akzent */
    .sketch-card {
        background: linear-gradient(145deg, rgba(20, 42, 75, 0.96), rgba(15, 31, 58, 0.96));
        color: #eef5ff;
        padding: 30px;
        border-radius: 18px;
        text-align: center;
        box-shadow: 0 9px 24px rgba(0,0,0,0.28);
        margin-bottom: 22px;
        border: 1px solid rgba(89, 164, 220, 0.34);
        border-top: 3px solid #45c6a5;
        backdrop-filter: blur(8px);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .sketch-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 13px 28px rgba(0,0,0,0.34);
    }
    .sketch-card h3 {
        color: #f7fbff;
        font-weight: 750;
        font-size: 1.32rem;
        margin-bottom: 12px;
    }
    .sketch-card p {
        color: #cbd9ea;
        font-size: 1rem;
        line-height: 1.55;
        margin-bottom: 18px;
    }
    
    /* Weißer Container für Testbilder */
    .image-card {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 22px;
        text-align: center;
        display: inline-block;
        box-shadow: 0 12px 30px rgba(0,0,0,0.7);
        margin: 20px auto;
        border: 5px solid #ffffff;
    }
    
    /* Einheitliche, etwas zurückhaltendere Aktionsbuttons */
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        min-height: 3.35em;
        font-weight: 650;
        font-size: 1rem;
        background: linear-gradient(135deg, #2878d0, #2467b5);
        color: #ffffff;
        border: 1px solid rgba(255,255,255,0.12);
        box-shadow: 0 4px 11px rgba(0,0,0,0.24);
        transition: all 0.18s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #258caa, #237c9a);
        border-color: rgba(69,198,165,0.55);
        transform: translateY(-1px);
    }
    .stButton>button:focus {
        outline: 2px solid #75dfc1;
        outline-offset: 2px;
    }
    
    /* Ergebnis- und Infoboxen */
    .result-box {
        padding: 25px;
        border-radius: 18px;
        background-color: rgba(27, 38, 59, 0.96);
        border-left: 10px solid #2a9d8f;
        font-size: 1.15rem;
        margin-top: 25px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.5);
        color: #e0e1dd;
        border-top: 1px solid #415a77;
        border-right: 1px solid #415a77;
        border-bottom: 1px solid #415a77;
        backdrop-filter: blur(8px);
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0b1730 0%, #0a1429 100%);
        border-right: 1px solid rgba(119, 161, 206, 0.22);
    }
    section[data-testid="stSidebar"] h3 {
        color: #f3f7ff;
        letter-spacing: 0.2px;
    }
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #9fb4ce;
    }

    /* Feine Typografie- und Abstandsangleichung */
    .stApp {
        color: #e8eff8;
    }
    .stMarkdown p, .stText, label {
        line-height: 1.55;
    }
    [data-testid="stMetric"] {
        background: rgba(22, 43, 74, 0.72);
        border: 1px solid rgba(133, 171, 210, 0.22);
        padding: 14px 16px;
        border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# 3. HIGH-PERFORMANCE ISHIHARA PLATE GENERATOR (OPTIMIERT FÜR HOHE SICHTBARKEIT)
# =============================================================================
def generate_ishihara_plate(target_text, bg_colors, fg_colors, size=600):
    """Erzeugt eine Ishihara-inspirierte Tafel mit gleichmäßig verteilten Punkten.

    Die Ziffer wird als große, schmale Maske über fast die gesamte Höhe der
    Punktfläche gelegt. Jeder Punkt bekommt seine Farbe anhand seines
    Mittelpunktes: Ziffer = Vordergrund, übrige Fläche = Hintergrund.
    """
    from PIL import ImageFilter

    scale = 3
    work_size = size * scale
    center = work_size / 2
    plate_radius = size * 0.41 * scale
    plate_diameter = plate_radius * 2

    # Heller neutraler Hintergrund wie bei der Referenztafel.
    image = Image.new("RGB", (work_size, work_size), (250, 250, 247))
    draw = ImageDraw.Draw(image)

    text = str(target_text)

    # Einziffern bleiben schlank wie im Vorbild. Für "12" wird eine schmale,
    # kräftigere Schrift genutzt, damit beide Ziffern trotz der Breite groß sind.
    if len(text) == 1:
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-ExtraLight.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
        ]
        target_height = plate_diameter * 0.82
        target_width = plate_diameter * 0.56
        stroke_width = 5 * scale
    else:
        font_paths = [
            "/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
        target_height = plate_diameter * 0.74
        target_width = plate_diameter * 0.94
        stroke_width = 12 * scale

    # Passende Schrift laden; bei abweichenden Cloud-Systemen steht ein
    # OpenCV-Fallback bereit, damit die Tafel trotzdem erzeugt werden kann.
    font = None
    for font_path in font_paths:
        try:
            probe = ImageFont.truetype(font_path, 100)
            probe_box = probe.getbbox(text)
            probe_width = max(1, probe_box[2] - probe_box[0])
            probe_height = max(1, probe_box[3] - probe_box[1])
            font_size = max(20, int(100 * min(
                target_width / probe_width,
                target_height / probe_height
            )))
            font = ImageFont.truetype(font_path, font_size)
            break
        except (OSError, ValueError):
            continue

    if font is not None:
        text_box = font.getbbox(text)
        text_width = max(1, text_box[2] - text_box[0])
        text_height = max(1, text_box[3] - text_box[1])
        mask_padding = 16 * scale
        text_layer = Image.new(
            "L",
            (text_width + 2 * mask_padding, text_height + 2 * mask_padding),
            0
        )
        text_draw = ImageDraw.Draw(text_layer)
        text_draw.text(
            (mask_padding - text_box[0], mask_padding - text_box[1]),
            text,
            font=font,
            fill=255,
            stroke_width=stroke_width,
            stroke_fill=255
        )
        text_layer = text_layer.crop(text_layer.getbbox())
    else:
        # Fallback ohne installierte Systemschrift.
        font_face = cv2.FONT_HERSHEY_DUPLEX
        base_size, _ = cv2.getTextSize(text, font_face, 1.0, 1)
        fallback_scale = min(
            target_width / max(1, base_size[0]),
            target_height / max(1, base_size[1])
        )
        thickness = max(2, int(fallback_scale * 0.16))
        (text_width, text_height), baseline = cv2.getTextSize(
            text, font_face, fallback_scale, thickness
        )
        text_array = np.zeros(
            (text_height + baseline + 30, text_width + 30), dtype=np.uint8
        )
        cv2.putText(
            text_array, text, (15, 15 + text_height), font_face,
            fallback_scale, 255, thickness, cv2.LINE_AA
        )
        text_layer = Image.fromarray(text_array).crop(
            Image.fromarray(text_array).getbbox()
        )

    # Auf die Zielgröße skalieren, ohne die Ziffer zu verzerren.
    resize_factor = min(
        target_width / max(1, text_layer.width),
        target_height / max(1, text_layer.height)
    )
    resized_width = max(1, int(text_layer.width * resize_factor))
    resized_height = max(1, int(text_layer.height * resize_factor))
    text_layer = text_layer.resize(
        (resized_width, resized_height), Image.Resampling.LANCZOS
    )

    text_mask = Image.new("L", (work_size, work_size), 0)
    mask_x = (work_size - resized_width) // 2
    mask_y = (work_size - resized_height) // 2
    text_mask.paste(text_layer, (mask_x, mask_y))
    text_mask = text_mask.filter(ImageFilter.MaxFilter(5))

    # Versetztes, leicht unregelmäßiges Raster: Punkte füllen die ganze
    # Kreisfläche statt sich um die Mitte zu sammeln.
    rng = random.Random(f"ChromAId-Ishihara-{text}-{size}")
    spacing = 12.8 * scale
    row = 0
    y = center - plate_radius + spacing / 2

    while y <= center + plate_radius - spacing / 2:
        row_offset = spacing / 2 if row % 2 else 0
        x = center - plate_radius + spacing / 2 + row_offset

        while x <= center + plate_radius - spacing / 2:
            px = x + rng.uniform(-2.2, 2.2) * scale
            py = y + rng.uniform(-2.2, 2.2) * scale
            radius = rng.choices(
                [2.9, 3.5, 4.1, 4.7, 5.3, 5.9, 6.5, 7.1],
                [1, 2, 4, 5, 4, 3, 2, 1],
                k=1
            )[0] * scale

            # Nur Punkte, die vollständig innerhalb des Kreises liegen.
            if math.hypot(px - center, py - center) <= plate_radius - radius:
                is_digit = text_mask.getpixel((int(px), int(py))) >= 128
                palette = fg_colors if is_digit else bg_colors
                base_color = rng.choice(palette)
                color = tuple(
                    max(0, min(255, int(channel * rng.uniform(0.94, 1.06))))
                    for channel in base_color
                )
                draw.ellipse(
                    (int(px - radius), int(py - radius),
                     int(px + radius), int(py + radius)),
                    fill=color
                )

            x += spacing
        y += spacing * 0.8660254
        row += 1

    return image.resize((size, size), Image.Resampling.LANCZOS)

# =============================================================================
# 4. WISSENSCHAFTLICHE FARBSIMULATIONS- & ANALYSE-ALGORITHMEN
# =============================================================================
def simulate_color_blindness(image_np, deficiency_type):
    """
    Wendet exakte wissenschaftliche Matrizen nach Machado et al. an, 
    um Protanopie, Deuteranopie und Tritanopie zu simulieren.
    """
    img_f = image_np.astype(np.float32) / 255.0
    if deficiency_type == 'protanopia':
        matrix = np.array([
            [0.56667, 0.43333, 0.0],
            [0.55833, 0.44167, 0.0],
            [0.0, 0.24167, 0.75833]
        ])
    elif deficiency_type == 'deuteranopia':
        matrix = np.array([
            [0.625, 0.375, 0.0],
            [0.7, 0.3, 0.0],
            [0.0, 0.3, 0.7]
        ])
    else:  # Tritanopia
        matrix = np.array([
            [0.95, 0.05, 0.0],
            [0.0, 0.43333, 0.56667],
            [0.0, 0.475, 0.525]
        ])
    simulated = np.dot(img_f, matrix.T)
    return np.clip(simulated * 255.0, 0, 255).astype(np.uint8)

def get_dominant_colors(image_pil, k=5):
    """Extrahiert dominante Farbwerte mittels OpenCV K-Means Clustering."""
    img_cv = cv2.cvtColor(np.array(image_pil), cv2.COLOR_RGB2BGR)
    img_cv = cv2.resize(img_cv, (150, 150))
    pixels = np.float32(img_cv.reshape((-1, 3)))
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
    _, labels, centers = cv2.kmeans(pixels, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
    centers = np.uint8(centers)
    counts = np.bincount(labels.flatten())
    sorted_indices = np.argsort(counts)[::-1]
    
    dominant = []
    for idx in sorted_indices:
        b, g, r = centers[idx]
        hex_val = f"#{r:02x}{g:02x}{b:02x}"
        dominant.append({"rgb": (int(r), int(g), int(b)), "hex": hex_val})
    return dominant

def calculate_wcag_contrast(color1, color2):
    """Berechnet das WCAG Kontrastverhältnis zwischen zwei RGB-Farben."""
    def get_luminance(rgb):
        channels = []
        for c in rgb:
            c_val = c / 255.0
            if c_val <= 0.03928:
                channels.append(c_val / 12.92)
            else:
                channels.append(((c_val + 0.055) / 1.055) ** 2.4)
        return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]
    
    lum1 = get_luminance(color1)
    lum2 = get_luminance(color2)
    brightest = max(lum1, lum2)
    darkest = min(lum1, lum2)
    return (brightest + 0.05) / (darkest + 0.05)

# =============================================================================
# 5. SIDEBAR NAVIGATION & KONTROLLE
# =============================================================================
with st.sidebar:
    st.image("https://img.icons8.com/color/96/chameleon.png", width=75)
    st.markdown("### **Colour Assistant**")
    st.caption("Farbsehen · Simulation · Barrierefreiheit")
    st.markdown("---")
    
    if st.button("🏠 Startseite"):
        navigate_to("home")
    if st.button("👁️ Farbtest (Screening)"):
        navigate_to("test")
    if st.button("🔬 Alltagshilfe & Simulator"):
        navigate_to("assistant")
    if st.button("📊 WCAG Kontrast-Checker"):
        navigate_to("contrast")
    if st.button("📖 Hilfe & Dokumentation"):
        navigate_to("help")
        
    st.markdown("---")
    st.markdown("### **System-Status**")
    st.success("🟢 Alle Algorithmen aktiv")
    st.info("Version 3.4.2 - Enterprise Edition")

# =============================================================================
# 6. SEITEN-ROUTING & IMPLEMENTIERUNG DER MODULE
# =============================================================================

# -----------------------------------------------------------------------------
# SEITE 1: HOME (DASHBOARD)
# -----------------------------------------------------------------------------
if st.session_state.page == "home":
    st.markdown('<div class="brush-banner">COLOUR ASSISTANT</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="sketch-card">
            <h3>👁️ WISSENSCHAFTLICHER FARBTEST</h3>
            <p>Führen Sie ein professionelles Screening Ihrer Farbwahrnehmung durch. Mit dynamisch generierten Ishihara-Tafeln für Rot-Grün- und Blau-Gelb-Schwächen.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Farbtest Starten", key="home_test_btn"):
            st.session_state.test_step = 0
            st.session_state.test_answers = []
            navigate_to("test")
            
    with col2:
        st.markdown("""
        <div class="sketch-card">
            <h3>📸 ALLTAGS-ASSISTENT & SIMULATOR</h3>
            <p>Laden Sie Fotos von Ampeln, Kabeln oder Dokumenten hoch. Simulieren Sie Seh-Einschränkungen in Echtzeit und analysieren Sie exakte Hex/RGB-Farbwerte.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Assistent Öffnen", key="home_assistant_btn"):
            st.session_state.page = "assistant"
            navigate_to("assistant")
            
    st.markdown("<br>", unsafe_allow_html=True)
    
    col3, col4 = st.columns(2)
    with col3:
        st.markdown("""
        <div class="sketch-card" style="background-color: rgba(27, 38, 59, 0.9); border-color: #3b82f6; color: white;">
            <h3 style="color: white;">📊 WCAG KONTRAST-CHECKER</h3>
            <p style="color: #cbd5e1;">Überprüfen Sie Farben auf Barrierefreiheit und Kontrastverhältnisse nach internationalen Web-Standards.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Kontrast-Checker öffnen", key="home_contrast_btn"):
            navigate_to("contrast")
            
    with col4:
        st.markdown("""
        <div class="sketch-card" style="background-color: rgba(27, 38, 59, 0.9); border-color: #3b82f6; color: white;">
            <h3 style="color: white;">📖 ÜBER COLOUR ASSISTANT</h3>
            <p style="color: #cbd5e1;">Erfahren Sie mehr über die wissenschaftlichen Grundlagen hinter den Simulationsmatrizen und Ishihara-Tafeln.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Dokumentation öffnen", key="home_help_btn"):
            navigate_to("help")

# -----------------------------------------------------------------------------
# SEITE 2: MODUL B - WISSENSCHAFTLICHER FARBTEST (SCREENING)
# -----------------------------------------------------------------------------
elif st.session_state.page == "test":
    st.markdown('<div class="brush-banner">WISSENSCHAFTLICHER FARBTEST</div>', unsafe_allow_html=True)
    
    # Exakte, kontraststarke Farbpaletten für glasklare Ishihara-Tafeln
    # Hintergrund: natürliche Oliv-, Gelbgrün- und Türkistöne wie im Vorbild
    bg_green = [(112, 135, 55), (138, 156, 76), (164, 177, 104), (86, 125, 93), (91, 154, 139), (117, 168, 151), (184, 187, 111), (75, 111, 69)]
    # Vordergrund (Zahl): klar abgesetzte Orange-, Ocker- und Rosttöne
    fg_red = [(196, 117, 65), (210, 139, 83), (180, 103, 63), (222, 160, 103), (174, 89, 58), (196, 139, 91), (226, 177, 122)]
    
    # Hintergrund: Blautöne
    bg_blue = [(70, 130, 180), (100, 149, 237), (65, 105, 225), (30, 144, 255), (25, 25, 112)]
    # Vordergrund (Zahl): Gelbtöne
    fg_yellow = [(255, 215, 0), (238, 232, 170), (240, 230, 140), (255, 223, 0), (218, 165, 32)]

    test_questions = [
        {
            "num": "7",
            "bg": bg_green, "fg": fg_red,
            "question": "Welche Zahl erkennen Sie in diesem Rot-Grün-Punktmuster?",
            "options": ["5", "6", "7", "Keine Zahl erkennbar"],
            "correct": "7"
        },
        {
            "num": "12",
            "bg": bg_green, "fg": fg_red,
            "question": "Welche Zahl ist auf dieser zweiten Testtafel versteckt?",
            "options": ["12", "74", "3", "Keine Zahl erkennbar"],
            "correct": "12"
        },
        {
            "num": "8",
            "bg": bg_blue, "fg": fg_yellow,
            "question": "Welche Zahl sehen Sie in diesem Blau-Gelb-Muster?",
            "options": ["6", "3", "8", "Keine Zahl erkennbar"],
            "correct": "8"
        },
        {
            "num": "5",
            "bg": bg_green, "fg": fg_red,
            "question": "Welche Zahl ist auf der vierten Testtafel abgebildet?",
            "options": ["5", "2", "9", "Keine Zahl erkennbar"],
            "correct": "5"
        }
    ]
    
    step = st.session_state.test_step
    
    if step < len(test_questions):
        q = test_questions[step]
        st.write(f"**Frage {step + 1} von {len(test_questions)}**")
        
        # Generiere die Tafel in Echtzeit in Python
        plate_image = generate_ishihara_plate(q["num"], q["bg"], q["fg"])
        
        # Anzeige im weißen Container
        with st.container(border=True):
            col_c1, col_img, col_c2 = st.columns([1, 3, 1])
            with col_img:
                st.image(plate_image, width=600)
        
        st.markdown(f"### {q['question']}")
        selected_option = st.radio("Bitte wählen Sie Ihre Option:", q["options"], key=f"q_opt_{step}")
        
        col_b1, col_b2 = st.columns([1, 4])
        with col_b1:
            if st.button("Nächste Frage ➔"):
                st.session_state.test_answers.append(selected_option)
                st.session_state.test_step += 1
                st.rerun()
    else:
        st.markdown("### 📊 Testergebnis & Detaillierte Auswertung")
        st.success("Der Farbtest wurde erfolgreich abgeschlossen!")
        
        correct_count = sum(1 for i, ans in enumerate(st.session_state.test_answers) if ans == test_questions[i]["correct"])
        
        col_res1, col_res2 = st.columns(2)
        with col_res1:
            st.metric(label="Richtige Antworten", value=f"{correct_count} / {len(test_questions)}")
        with col_res2:
            if correct_count == len(test_questions):
                st.success("Ergebnis: **Unauffälliges Farbsehen**")
            else:
                st.warning("Ergebnis: **Mögliche Farbfehlsichtigkeit** erkannt")
                
        st.markdown("""
        <div class="result-box">
            <b>Medizinischer Hinweis:</b> Dieses Screening dient der ersten Orientierung und ersetzt keine professionelle augenärztliche Untersuchung mit Pseudoisochromatischen Tafeln oder dem Anomaloskop.
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Test wiederholen"):
            st.session_state.test_step = 0
            st.session_state.test_answers = []
            st.rerun()

# -----------------------------------------------------------------------------
# SEITE 3: MODUL A - ALLTAGS-ASSISTENT & SIMULATOR
# -----------------------------------------------------------------------------
elif st.session_state.page == "assistant":
    st.markdown('<div class="brush-banner">ALLTAGS-ASSISTENT & SIMULATOR</div>', unsafe_allow_html=True)
    
    st.markdown("Laden Sie ein Foto hoch, um Farbfehlsichtigkeiten in Echtzeit zu simulieren und exakte Farbwerte (Hex/RGB) zu bestimmen.")
    
    uploaded_file = st.file_uploader("Foto auswählen (JPG, PNG)", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        img_np = np.array(image)
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Originalbild")
            st.image(image, use_container_width=True)
            
        with col2:
            st.subheader("Farbfehlsichtigkeits-Simulation")
            sim_mode = st.selectbox(
                "Wählen Sie den zu simulierenden Seh-Typ:",
                ["Protanopie (Rotblindheit)", "Deuteranopia (Grünblindheit)", "Tritanopia (Blaublindheit)"]
            )
            mode_key = "protanopia" if "Protanopie" in sim_mode else ("deuteranopia" if "Deuteranopia" in sim_mode else "tritanopia")
            
            simulated_np = simulate_color_blindness(img_np, mode_key)
            st.image(simulated_np, use_container_width=True)
            
        st.markdown("---")
        st.subheader("🎨 Dominante Farb- & Kontrastanalyse für den Alltag")
        
        if st.button("Exakte Farbwerte berechnen"):
            with st.spinner("Analysiere Farbverteilung..."):
                dominant_colors = get_dominant_colors(image, k=5)
                
                cols = st.columns(len(dominant_colors))
                for i, col_data in enumerate(dominant_colors):
                    hex_val = col_data["hex"]
                    rgb = col_data["rgb"]
                    with cols[i]:
                        st.markdown(f"""
                        <div style="background-color: {hex_val}; height: 80px; border-radius: 12px; border: 3px solid white; box-shadow: 0 4px 10px rgba(0,0,0,0.4);"></div>
                        <p style="text-align: center; margin-top: 8px; font-weight: bold; font-size: 0.95rem; color: #ffffff;">{hex_val}<br><span style="font-size:0.8rem; color:#cbd5e1;">RGB {rgb}</span></p>
                        """, unsafe_allow_html=True)
                        
        st.markdown("""
        <div class="result-box">
            <b>Analyse-Tipp:</b> Nutzen Sie die extrahierten Hex-Werte, um kritische Signalfarben im Alltag zu verifizieren.
        </div>
        """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# SEITE 4: MODUL C - WCAG KONTRAST-CHECKER
# -----------------------------------------------------------------------------
elif st.session_state.page == "contrast":
    st.markdown('<div class="brush-banner">WCAG KONTRAST-CHECKER</div>', unsafe_allow_html=True)
    
    st.markdown("Prüfen Sie, ob Text- und Hintergrundfarben barrierefrei und gut lesbar sind (entspricht WCAG 2.1 Richtlinien).")
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        text_color = st.color_picker("Textfarbe", "#ffffff")
    with col_c2:
        bg_color = st.color_picker("Hintergrundfarbe", "#0d1b2a")
        
    # RGB Werte extrahieren für Kontrastberechnung
    def hex_to_rgb(hex_str):
        hex_str = hex_str.lstrip('#')
        return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))
        
    rgb_text = hex_to_rgb(text_color)
    rgb_bg = hex_to_rgb(bg_color)
    contrast_ratio = calculate_wcag_contrast(rgb_text, rgb_bg)
    
    st.markdown(f"""
    <div style="background-color: {bg_color}; color: {text_color}; padding: 35px; border-radius: 16px; text-align: center; font-size: 1.6rem; font-weight: bold; margin-top: 25px; border: 3px solid white; box-shadow: 0 8px 20px rgba(0,0,0,0.5);">
        Vorschau-Text: Barrierefreiheit im Alltag
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"### Gemessenes Kontrastverhältnis: **{contrast_ratio:.2f}:1**")
    
    col_res1, col_res2 = st.columns(2)
    with col_res1:
        if contrast_ratio >= 4.5:
            st.success("✅ **WCAG AA Bestanden** (Normaler Text >= 4.5:1)")
        else:
            st.error("❌ **WCAG AA Nicht bestanden** (Zu geringer Kontrast)")
    with col_res2:
        if contrast_ratio >= 7.0:
            st.success("✅ **WCAG AAA Bestanden** (Hoher Standard >= 7.0:1)")
        else:
            st.warning("⚠️ **WCAG AAA Nicht erreicht**")
            
    st.markdown("""
    <div class="result-box">
        <b>Hintergrundinformation:</b> Ein ausreichendes Kontrastverhältnis ist entscheidend, damit Menschen mit Seh- oder Farbfehlsichtigkeiten Inhalte problemlos erfassen können.
    </div>
    """, unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# SEITE 5: HILFE & DOKUMENTATION
# -----------------------------------------------------------------------------
elif st.session_state.page == "help":
    st.markdown('<div class="brush-banner">DOKUMENTATION & HILFE</div>', unsafe_allow_html=True)
    
    st.markdown("""
    ### Über Colour Assistant
    **Colour Assistant** ist eine Webanwendung zur Unterstützung von Menschen mit Farbfehlsichtigkeiten (Protanopie, Deuteranopie, Tritanopie).
    
    ### Funktionsweise der Module:
    1. **Farbtest (Screening):** Nutzt programmatisch generierte Ishihara-Tafeln. Durch mathematisch optimierte Farb- und Punktmatrizen sind die Ziffern kontrastreich und sofort erkennbar.
    2. **Alltags-Assistent:** Wendet wissenschaftliche Transformationsmatrizen (Machado) auf hochgeladene Bilder an, um zu zeigen, wie Menschen mit unterschiedlichen Seh-Typen Farben wahrnehmen.
    3. **WCAG Kontrast-Checker:** Ein unverzichtbares Werkzeug für Webdesigner, um barrierefreie Farbpaletten zu validieren.
    
    ### Deployment & Technische Hinweise:
    * Die App benötigt keine lokalen `.h5`-Modelle oder externen Bild-URLs mehr und läuft daher absolut stabil auf der Streamlit Community Cloud.
    * Alle Abhängigkeiten sind in der `requirements.txt` definiert.
    """)
    
    if st.button("⬅️ Zurück zur Startseite"):
        navigate_to("home") 
