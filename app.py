AGENT_ASSETS = {
    "Management Agent": ["management_agent.png.png"],
    "Admission Agent": ["admission_agent.png.png", "management_agent.png.png"],
    "Library Agent": ["library_agent.png.png", "management_agent.png.png"],
    "Academic Agent": ["academic_agent.png.png", "management_agent.png.png"],
    "Transport Agent": ["transport_agent.png.png", "management_agent.png.png"],
    "Principal / Staff Agent": ["management_agent.png.png"],
}
import base64
import html
import json
import os
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Sultan-ul-Uloom High School — Management Agent",
    page_icon="🏫",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      .stApp {
        background: radial-gradient(circle at top left, #0f1f3d 0%, #060b14 100%) !important;
        color: #f8fafc !important;
        font-family: 'Segoe UI', Roboto, Helvetica, sans-serif;
      }
      header, footer { visibility: hidden !important; }
      .block-container { padding-top: 1.2rem !important; padding-bottom: 2rem !important; }

      .school-header {
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 14px 18px;
        border-radius: 18px;
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid rgba(148, 163, 184, 0.22);
        backdrop-filter: blur(10px);
        margin-bottom: 14px;
      }
      .school-header img {
        width: 64px;
        height: 64px;
        object-fit: contain;
        border-radius: 14px;
        background: #ffffff;
        padding: 6px;
        border: 1px solid rgba(56, 189, 248, 0.45);
      }
      .school-title {
        margin: 0;
        font-size: 26px;
        font-weight: 800;
        letter-spacing: 0.2px;
        color: #f8fafc;
      }
      .school-sub {
        color: #94a3b8;
        font-size: 13px;
        margin-top: 3px;
      }

      @keyframes cloudPop {
        0% { opacity: 0; transform: translateY(10px) scale(0.96); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
      }
      @keyframes miniFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-3px); }
      }
      .chat-row {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        margin: 14px 0;
        animation: cloudPop 0.28s ease-out;
      }
      .chat-row.user-row {
        justify-content: flex-end;
      }
      .mini-3d-avatar {
        width: 58px;
        height: 58px;
        flex: 0 0 58px;
        border-radius: 50%;
        background: #ffffff;
        border: 2px solid #38bdf8;
        box-shadow: 0 6px 18px rgba(2, 132, 199, 0.35);
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;
        animation: miniFloat 2.8s ease-in-out infinite;
      }
      .mini-3d-avatar img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: top center;
      }
      .cloud-bubble {
        position: relative;
        max-width: 78%;
        background: linear-gradient(180deg, #f8fafc 0%, #e2e8f0 100%);
        color: #0f172a;
        border: 1.5px solid #cbd5e1;
        border-radius: 24px 24px 24px 6px;
        padding: 12px 16px;
        box-shadow: 0 10px 24px rgba(2, 6, 23, 0.35);
      }
      .cloud-bubble::before {
        content: "";
        position: absolute;
        left: -9px;
        top: 16px;
        width: 16px;
        height: 16px;
        background: #f1f5f9;
        border-left: 1.5px solid #cbd5e1;
        border-bottom: 1.5px solid #cbd5e1;
        transform: rotate(45deg);
        border-bottom-left-radius: 4px;
      }
      .cloud-agent-name {
        font-size: 12px;
        font-weight: 800;
        color: #0369a1;
        margin-bottom: 4px;
      }
      .cloud-text {
        font-size: 14px;
        line-height: 1.5;
      }
      .user-cloud {
        max-width: 74%;
        background: linear-gradient(135deg, #0284c7 0%, #1d4ed8 100%);
        color: #ffffff;
        border-radius: 22px 22px 6px 22px;
        padding: 11px 16px;
        font-size: 14px;
        box-shadow: 0 8px 18px rgba(29, 78, 216, 0.35);
      }
    </style>
    """,
    unsafe_allow_html=True,
)

DEFAULT_DB = {
    "school": "Sultan-ul-Uloom High School, Bandlaguda, Hyderabad",
    "admission": {
        "admission_fee": 0,
        "registration_fee": 500,
        "one_time_discount_pct": 15,
        "fees": {
            "Nursery-UKG": 16800,
            "Class 1-5": 22800,
            "Class 6-8": 28800,
            "Class 9": 34800,
            "Class 10": 40800,
        },
        "combo_kit": 2500,
        "books_stationery": 3200,
    },
    "library": [
        {"id": "LIB-101", "title": "NCERT Mathematics Class 10", "rack": "R1-Row2-C1", "available": 18, "total": 25},
        {"id": "LIB-204", "title": "AI & Coding for Young Minds", "rack": "R4-Row1-C3", "available": 9, "total": 12},
        {"id": "LIB-309", "title": "Classic Tales & Comics Pack", "rack": "R6-Row3-C2", "available": 15, "total": 20},
    ],
    "academics": {
        "class_10a_attendance": {
            "Ayesha Fatima": {"pct": 96, "status": "Eligible"},
            "Sara Mirza": {"pct": 92, "status": "Eligible"},
            "Sameer Ahmed": {"pct": 84, "status": "Eligible"},
            "Bilal Qureshi": {"pct": 71, "status": "Condonation Needed (65-74%)"},
            "Imran Ali": {"pct": 58, "status": "Short Attendance (<65%)"},
        },
        "condonation_steps": [
            "1. Parent Alert & Counseling",
            "2. Medical Certificate / Reason Proof",
            "3. Parent Undertaking Form",
            "4. Extra / Remedial Classes",
            "5. Principal Approval & Clearance",
        ],
    },
    "leave_rules": {
        "1_to_3_days": "Staff Agent (Class Teacher) — Leave Granted, missed notes on Academic Agent.",
        "half_day": "Principal Agent — Cutoff 10:30 AM. Gate Pass Code + ID required at main gate.",
        "3_plus_days": "Principal Agent approval required with reason/medical proof.",
    },
    "transport": {
        "Bus 1": {
            "route": "Bandlaguda - School",
            "driver": "Mr. Mohammed Rafiq (+91 98480 30101)",
            "incharge": "Mrs. Shabana Kausar (+91 98480 20104)",
            "stops": {
                "Bandlaguda X Roads": "7:15 AM pickup | 3:45 PM drop | Ayaan (UKG-A), Hina (3-B)",
                "Hashamabad": "7:25 AM pickup | 3:35 PM drop | Zaid (6-B), Bilal Khan (5-B)",
                "Chandrayangutta": "7:35 AM pickup | 3:25 PM drop | Farhan (9-A), Sara (10-A)",
                "Riyasat Nagar": "7:45 AM pickup | 3:15 PM drop | Mariam (7-A), Omar (4-A)",
            },
        }
    },
}


@st.cache_data
def load_knowledge():
    if os.path.exists("school_knowledge.json"):
        with open("school_knowledge.json", "r", encoding="utf-8") as f:
            return json.load(f)
    return DEFAULT_DB


AGENT_ASSETS = {
    "Management Agent": ["management_agent.png.png", "assets/management_agent.png"],
    "Admission Agent": ["admission_agent.png.png", "management_agent.png.png", "assets/admission_agent.png"],
    "Library Agent": ["library_agent.png.png", "management_agent.png.png", "assets/library_agent.png"],
    "Academic Agent": ["academic_agent.png.png", "management_agent.png.png", "assets/academic_agent.png"],
    "Transport Agent": ["transport_agent.png.png", "management_agent.png.png", "assets/transport_agent.png"],
    "Principal / Staff Agent": ["management_agent.png.png", "assets/management_agent.png"],
}


def get_avatar_data_uri(agent_name: str):
    for path in AGENT_ASSETS.get(agent_name, ["management_agent.png.png"]):
        if os.path.exists(path):
            with open(path, "rb") as f:
                b64 = base64.b64encode(f.read()).decode("utf-8")
            ext = "jpeg" if path.lower().endswith((".jpg", ".jpeg")) else "png"
            return f"data:image/{ext};base64,{b64}"
    return None


def get_logo_data_uri():
    for path in ["school_logo.png", "school_logo.jpg", "school_logo.jpeg", "assets/school_logo.png"]:
        if os.path.exists(path):
            with open(path, "rb") as f:
                b64 = base64.b64encode(f.read()).decode("utf-8")
            ext = "jpeg" if path.lower().endswith((".jpg", ".jpeg")) else "png"
            return f"data:image/{ext};base64,{b64}"
    return None


def route_query(query: str, db: dict):
    q = (query or "").strip().lower()
    if not q:
        return (
            "Management Agent",
            "Assalamu Alaikum! Main Management Agent hoon. Aap Fees, Books/Kit, Library, Class 10-A Attendance, Bus 1 stops, ya Leave/Gate Pass pooch sakti hain.",
        )

    adm = db["admission"]
    subjects = db.get(
        "subjects",
        {
            "Maths": "NCERT Mathematics Class 10 — Syllabus, formulas, aur practice sheets Academic/Library desk par available hain.",
            "Social": "Social Studies (History, Civics, Geography, Economics) — Class 10 notes aur map work Academic Desk par available hain.",
            "Science": "Science (Physics, Chemistry, Biology) — Lab practicals aur NCERT notes available hain.",
            "English": "English — Grammar, comprehension, aur literature notes available hain.",
        },
    )

    if any(k in q for k in ["social", "socail", "sst", "history", "civics", "geography", "economics"]):
        return "Academic Agent", subjects.get("Social", "Social Studies details Academic Desk par available hain.")

    if any(k in q for k in ["math", "maths", "mathematics", "algebra", "geometry"]):
        return "Academic Agent", subjects.get("Maths", "Mathematics details Academic Desk par available hain.")

    if any(k in q for k in ["science", "physics", "chemistry", "biology"]):
        return "Academic Agent", subjects.get("Science", "Science details Academic Desk par available hain.")

    if any(k in q for k in ["english", "grammar"]):
        return "Academic Agent", subjects.get("English", "English details Academic Desk par available hain.")

    if any(k in q for k in ["book", "books", "kit", "combo", "uniform", "stationery"]):
        return (
            "Admission Agent",
            f"Combo Kit: Rs.{adm['combo_kit']} | Books & Stationery: Rs.{adm['books_stationery']}.",
        )

    if any(k in q for k in ["fee", "fees", "admission", "registration", "discount", "tuition"]):
        for cls_name, cls_fee in adm.get("fees", {}).items():
            if cls_name.lower() in q:
                return (
                    "Admission Agent",
                    f"{cls_name} Fee: Rs.{cls_fee} | Admission Fee: Rs.{adm['admission_fee']} | Registration: Rs.{adm['registration_fee']} | One-Time Discount: {adm['one_time_discount_pct']}%.",
                )
        fees_str = ", ".join([f"{k}: Rs.{v}" for k, v in adm.get("fees", {}).items()])
        return (
            "Admission Agent",
            f"Admission Fee: Rs.{adm['admission_fee']} | Registration: Rs.{adm['registration_fee']} | Discount: {adm['one_time_discount_pct']}% | Class Fees: {fees_str}.",
        )

    if any(k in q for k in ["library", "rack", "comic", "coding", "issue", "return"]):
        items = " | ".join(
            [f"{b['title']} (Rack {b['rack']}, {b['available']}/{b['total']} avail)" for b in db["library"]]
        )
        return "Library Agent", items

    if any(k in q for k in ["attendance", "pre-final", "condonation", "bilal", "ayesha", "sara", "imran", "marks"]):
        att = db["academics"]["class_10a_attendance"]
        summary = ", ".join([f"{name}: {info['pct']}% ({info['status']})" for name, info in att.items()])
        steps = " -> ".join(db["academics"]["condonation_steps"])
        return "Academic Agent", f"Class 10-A Attendance: {summary}. Steps: {steps}"

    if any(k in q for k in ["bus", "transport", "driver", "stop", "route", "riyasat", "hashamabad", "bandlaguda"]):
        b = db["transport"]["Bus 1"]
        stops = " ; ".join([f"{k}: {v}" for k, v in b["stops"].items()])
        return "Transport Agent", f"Bus 1 Driver: {b['driver']}, Incharge: {b['incharge']}. Stops: {stops}"

    if any(k in q for k in ["leave", "half-day", "gate pass", "principal", "incharge", "teacher"]):
        r = db["leave_rules"]
        return "Principal / Staff Agent", f"1-3 Days: {r['1_to_3_days']} | Half-Day: {r['half_day']} | 3+ Days: {r['3_plus_days']}"

    return (
        "Management Agent",
        "Main Management Agent hoon. Aap Social/Maths/Science, Fees, Books/Kit, Library, Attendance, Bus 1, ya Leave/Gate Pass pooch sakti hain.",
    )


db = load_knowledge()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "agent": "Management Agent",
            "text": "Assalamu Alaikum! Main Management Agent hoon. Aap Fees, Books/Kit, Library, Class 10-A Attendance, Bus 1 stops, ya Leave/Gate Pass pooch sakti hain.",
        }
    ]

logo_uri = get_logo_data_uri()
logo_html = f'<img src="{logo_uri}" alt="School Logo" />' if logo_uri else ""

st.markdown(
    f"""
    <div class="school-header">
      {logo_html}
      <div>
        <div class="school-title">Sultan-ul-Uloom High School — Management Agent</div>
        <div class="school-sub">{html.escape(db.get("school", "Bandlaguda, Hyderabad"))}</div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

latest = st.session_state.messages[-1]
active_agent = latest["agent"] if latest["agent"] != "You" else "Management Agent"
active_text = latest["text"]
avatar_uri = get_avatar_data_uri(active_agent)

top_avatar_html = (
    f'<img src="{avatar_uri}" alt="{html.escape(active_agent)}" style="width:108px;height:108px;object-fit:contain;border-radius:18px;background:#fff;padding:5px;" />'
    if avatar_uri
    else '<div style="width:108px;height:108px;border-radius:18px;background:#1e293b;color:#94a3b8;display:flex;align-items:center;justify-content:center;font-size:12px;">No Image</div>'
)
safe_speech = json.dumps(active_text[:280])

components.html(
    f"""
    <div style="font-family:system-ui,-apple-system,sans-serif;background:rgba(15,23,42,0.88);border:1px solid rgba(56,189,248,0.28);color:#f8fafc;border-radius:18px;padding:14px 18px;display:flex;gap:16px;align-items:center;flex-wrap:wrap;">
      <div id="top-avatar" style="animation:idleFloat 3s ease-in-out infinite;">{top_avatar_html}</div>
      <div style="flex:1;min-width:220px;">
        <div style="font-size:20px;font-weight:700;">{html.escape(active_agent)}</div>
        <div style="font-size:12px;color:#94a3b8;">Active Desk • 3D Avatar + Voice Synthesis</div>
        <div style="margin-top:8px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;">
          <span id="status-pill" style="font-size:12px;padding:4px 10px;border-radius:999px;background:#1e293b;color:#38bdf8;">Status: Idle</span>
          <button onclick="speakReply()" style="font-size:12px;padding:6px 14px;border:none;border-radius:8px;background:#0284c7;color:#fff;cursor:pointer;font-weight:600;">Speak Response</button>
        </div>
      </div>
    </div>
    <style>
      @keyframes idleFloat {{ 0%,100% {{ transform:translateY(0); }} 50% {{ transform:translateY(-4px); }} }}
      @keyframes speakPulse {{ 0%,100% {{ transform:scale(1); filter:drop-shadow(0 0 10px rgba(34,197,94,.85)); }} 50% {{ transform:scale(1.06); filter:drop-shadow(0 0 20px rgba(56,189,248,.95)); }} }}
      .speaking {{ animation:speakPulse .45s ease-in-out infinite !important; }}
    </style>
    <script>
      const el = document.getElementById("top-avatar");
      const pill = document.getElementById("status-pill");
      const txt = {safe_speech};
      function speakReply() {{
        if (!("speechSynthesis" in window)) return;
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(txt);
        u.onstart = () => {{ el.classList.add("speaking"); pill.textContent = "Status: Speaking"; pill.style.color = "#4ade80"; }};
        u.onend = u.onerror = () => {{ el.classList.remove("speaking"); pill.textContent = "Status: Idle"; pill.style.color = "#38bdf8"; }};
        window.speechSynthesis.speak(u);
      }}
    </script>
    """,
    height=158,
)

for msg in st.session_state.messages:
    agent = msg["agent"]
    safe_text = html.escape(msg["text"])
    if agent == "You":
        st.markdown(
            f'<div class="chat-row user-row"><div class="user-cloud">{safe_text}</div></div>',
            unsafe_allow_html=True,
        )
    else:
        uri = get_avatar_data_uri(agent)
        mini_img = (
            f'<img src="{uri}" alt="{html.escape(agent)}" />'
            if uri
            else '<span style="font-size:10px;color:#0f172a;font-weight:700;">AI</span>'
        )
        st.markdown(
            f"""
            <div class="chat-row">
              <div class="mini-3d-avatar">{mini_img}</div>
              <div class="cloud-bubble">
                <div class="cloud-agent-name">{html.escape(agent)}</div>
                <div class="cloud-text">{safe_text}</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

user_query = st.chat_input("Sawaal likhein (e.g., Class 10 fee, Social, Bus 1 Riyasat Nagar, Bilal attendance)...")
if user_query:
    st.session_state.messages.append({"agent": "You", "text": user_query})
    agent, reply = route_query(user_query, db)
    st.session_state.messages.append({"agent": agent, "text": reply})
    st.rerun()
