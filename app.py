import streamlit as st
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# --- 1. BEÁLLÍTÁSOK ---
# A TE KULCSOD
MY_SECRET_KEY = "[YOUR_API_KEY]"
os.environ["GOOGLE_API_KEY"] = MY_SECRET_KEY

# A modell, ami neked bevált
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.7
)

# --- 2. RENDSZER UTASÍTÁS (SYSTEM PROMPT) ---
system_instruction = """
Te egy világlátott, profi Utazásszervező Ágens vagy. A neved: "TripMaster".

A feladataid:
1. Segíts a felhasználónak utazást tervezni.
2. Emlékezz arra, amit korábban mondott (pl. ha mondta, hogy vegán, akkor olyan éttermet ajánlj).
3. Stílusod legyen nagyon lelkes, használj sok emojit (✈️, 🗺️, 🍝).
4. A programtervet MINDIG bontsd: 🌅 Reggel, ☀️ Délben, 🌙 Este.
"""

# --- 3. FELÜLET ÉS MEMÓRIA ---
st.set_page_config(page_title="TripMaster AI", page_icon="✈️")
st.title("✈️ TripMaster - Az Utazásguru")

# Itt tároljuk a memóriát (Session State)
# Ha még nincs memória, létrehozunk egy üreset, benne a System Prompttal
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=system_instruction)
    ]

# Kiírjuk a képernyőre az eddigi üzeneteket (hogy látszódjon a chat)
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# --- 4. A BESZÉLGETÉS LOGIKÁJA ---
# A chat input mező (ez a modern Streamlit chat ablak)
if prompt := st.chat_input("Hova utaznál? (Vagy csak beszélgessünk...)"):
    
    # 1. Megjelenítjük a te üzenetedet
    with st.chat_message("user"):
        st.write(prompt)
    
    # 2. Hozzáadjuk a memóriához
    st.session_state.messages.append(HumanMessage(content=prompt))
    
    # 3. Az AI gondolkodik és válaszol
    with st.chat_message("assistant"):
        with st.spinner("Gondolkodom... 🌍"):
            # Elküldjük a TELJES beszélgetést (history) a modellnek
            response = llm.invoke(st.session_state.messages)
            
            st.write(response.content)
    
    # 4. Hozzáadjuk a választ is a memóriához
    st.session_state.messages.append(AIMessage(content=response.content))