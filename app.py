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

# Clean, bright modern theme (override Streamlit default dark theme conflicts)
st.markdown(
    """
    <style>
      .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background: linear-gradient(180deg, #eef6ff 0%, #f8fafc 45%, #e6f0fa 100%) !important;
        color: #0f172a !important;
      }
      footer { visibility: hidden !important; }
      .block-container {
        max-width: 1120px !important;
        padding-top: 1.2rem !important;
        padding-bottom: 5rem !important;
      }

      .hero-card {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        flex-wrap: wrap;
        background: #ffffff;
        border: 1px solid #bfdbfe;
        border-left: 6px solid #1d4ed8;
        border-radius: 20px;
        padding: 16px 22px;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.08);
        margin-bottom: 16px;
      }
      .hero-left {
        display: flex;
        align-items: center;
        gap: 16px;
      }
      .hero-logo {
        width: 72px;
        height: 72px;
        object-fit: contain;
        border-radius: 16px;
        background: #f1f5f9;
        padding: 6px;
        border: 1px solid #cbd5e1;
      }
      .hero-title {
        font-size: 26px;
        font-weight: 800;
        color: #0f172a;
        margin: 0;
        line-height: 1.2;
      }
      .hero-sub {
        font-size: 14px;
        color: #475569;
        margin-top: 4px;
      }
      .hero-pill {
        background: #dbeafe;
        color: #1e40af;
        font-weight: 700;
        font-size: 12px;
        padding: 7px 14px;
        border-radius: 999px;
        border: 1px solid #93c5fd;
      }

      .desk-card {
        display: flex;
        align-items: center;
        gap: 18px;
        flex-wrap: wrap;
        background: linear-gradient(135deg, #1e3a8a 0%, #0f172a 100%);
        color: #ffffff;
        border-radius: 20px;
        padding: 16px 22px;
        box-shadow: 0 12px 28px rgba(30, 58, 138, 0.22);
        margin-bottom: 18px;
      }
      .desk-avatar {
        width: 96px;
        height: 96px;
        border-radius: 20px;
        background: #ffffff;
        padding: 5px;
        object-fit: contain;
        box-shadow: 0 8px 18px rgba(0, 0, 0, 0.25);
      }

      .chat-box {
        background: rgba(255, 255, 255, 0.75);
        border: 1px solid #cbd5e1;
        border-radius: 22px;
        padding: 18px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
      }
      .msg-row {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        margin: 14px 0;
      }
      .msg-row.user {
        justify-content: flex-end;
      }
      .avatar-ring {
        width: 60px;
        height: 60px;
        flex: 0 0 60px;
        border-radius: 50%;
        background: #ffffff;
        border: 2.5px solid #2563eb;
        overflow: hidden;
        box-shadow: 0 6px 14px rgba(37, 99, 235, 0.2);
      }
      .avatar-ring img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: top center;
      }
      .cloud-msg {
        max-width: 78%;
        background: #ffffff;
        color: #0f172a;
        border: 1.5px solid #93c5fd;
        border-radius: 24px 24px 24px 6px;
        padding: 13px 18px;
        box-shadow: 0 6px 18px rgba(30, 64, 175, 0.1);
      }
      .cloud-agent {
        font-size: 12px;
        font-weight: 800;
        color: #1d4ed8;
        margin-bottom: 4px;
      }
      .cloud-body {
        font-size: 15px;
        line-height: 1.5;
        color: #0f172a;
      }
      .user-msg {
        max-width: 72%;
        background: #1d4ed8;
        color: #ffffff;
        border-radius: 22px 22px 6px 22px;
        padding: 12px 18px;
        font-size: 15px;
        box-shadow: 0 6px 16px rgba(29, 78, 216, 0.22);
      }

      /* Chat input clean contrast */
      [data-testid="stChatInput"] textarea {
        background: #ffffff !important;
        color: #0f172a !important;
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


def img_to_uri(paths):
    for path in paths:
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
            "Assalamu Alaikum! Main Management Agent hoon. Aap Fees, Books/Kit, Library, Attendance, Bus 1, ya Leave/Gate Pass pooch sakti hain.",
        )

    adm = db["admission"]
    subjects = db.get(
        "subjects",
        {
            "Maths": "NCERT Mathematics Class 10 — Syllabus, formulas, aur practice sheets Academic Desk par available hain.",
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
        return "Admission Agent", f"Combo Kit: Rs.{adm['combo_kit']} | Books & Stationery: Rs.{adm['books_stationery']}."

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

logo_uri = img_to_uri(["school_logo.png", "school_logo.jpg", "school_logo.jpeg", "assets/school_logo.png"])
logo_html = f'<img class="hero-logo" src="{logo_uri}" alt="Logo" />' if logo_uri else ""

st.markdown(
    f"""
    <div class="hero-card">
      <div class="hero-left">
        {logo_html}
        <div>
          <div class="hero-title">Sultan-ul-Uloom High School</div>
          <div class="hero-sub">{html.escape(db.get("school", "Bandlaguda, Hyderabad"))} • Multi-Agent Desk</div>
        </div>
      </div>
      <div class="hero-pill">3D Avatar + Voice Ready</div>
    </div>
    """,
    unsafe_allow_html=True,
)

latest = st.session_state.messages[-1]
active_agent = latest["agent"] if latest["agent"] != "You" else "Management Agent"
active_text = latest["text"]
desk_uri = img_to_uri(AGENT_ASSETS.get(active_agent, ["management_agent.png.png"]))
safe_speech = json.dumps(active_text[:280])

components.html(
    f"""
    <div style="font-family:system-ui,-apple-system,sans-serif;background:linear-gradient(135deg,#1e3a8a 0%,#0f172a 100%);color:#fff;border-radius:18px;padding:14px 20px;display:flex;align-items:center;gap:18px;flex-wrap:wrap;box-shadow:0 10px 24px rgba(15,23,42,0.18);">
      <img id="desk-img" src="{desk_uri or ''}" alt="{html.escape(active_agent)}" style="width:92px;height:92px;border-radius:18px;background:#fff;padding:4px;object-fit:contain;" />
      <div style="flex:1;min-width:220px;">
        <div style="font-size:20px;font-weight:800;">{html.escape(active_agent)}</div>
        <div style="font-size:13px;color:#cbd5e1;margin-top:2px;">Active Department Desk</div>
        <div style="margin-top:8px;display:flex;gap:10px;align-items:center;">
          <span id="st-badge" style="font-size:12px;padding:4px 12px;border-radius:999px;background:#1d4ed8;color:#fff;font-weight:600;">Idle</span>
          <button onclick="speakNow()" style="font-size:12px;padding:6px 14px;border:none;border-radius:9px;background:#22c55e;color:#052e16;font-weight:700;cursor:pointer;">Speak Response</button>
        </div>
      </div>
    </div>
    <script>
      const img = document.getElementById("desk-img");
      const badge = document.getElementById("st-badge");
      const txt = {safe_speech};
      function speakNow() {{
        if (!("speechSynthesis" in window)) return;
        window.speechSynthesis.cancel();
        const u = new SpeechSynthesisUtterance(txt);
        u.onstart = () => {{ badge.textContent = "Speaking..."; img.style.transform = "scale(1.06)"; }};
        u.onend = u.onerror = () => {{ badge.textContent = "Idle"; img.style.transform = "scale(1)"; }};
        window.speechSynthesis.speak(u);
      }}
    </script>
    """,
    height=142,
)

# Quick sample chips
c1, c2, c3, c4 = st.columns(4)
samples = [
    ("Class 10 Fee", "Class 10 fee"),
    ("Social Subject", "Social"),
    ("Bus 1 Route", "Bus 1 Riyasat Nagar"),
    ("Attendance", "Bilal attendance"),
]
for col, (label, q_text) in zip([c1, c2, c3, c4], samples):
    if col.button(label, use_container_width=True):
        st.session_state.messages.append({"agent": "You", "text": q_text})
        agent, reply = route_query(q_text, db)
        st.session_state.messages.append({"agent": agent, "text": reply})
        st.rerun()

# Cloud chat container
st.markdown('<div class="chat-box">', unsafe_allow_html=True)
for msg in st.session_state.messages:
    agent = msg["agent"]
    safe_text = html.escape(msg["text"])
    if agent == "You":
        st.markdown(
            f'<div class="msg-row user"><div class="user-msg">{safe_text}</div></div>',
            unsafe_allow_html=True,
        )
    else:
        uri = img_to_uri(AGENT_ASSETS.get(agent, ["management_agent.png.png"]))
        av_html = f'<img src="{uri}" alt="{html.escape(agent)}" />' if uri else ""
        st.markdown(
            f"""
            <div class="msg-row">
              <div class="avatar-ring">{av_html}</div>
              <div class="cloud-msg">
                <div class="cloud-agent">{html.escape(agent)}</div>
                <div class="cloud-body">{safe_text}</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
st.markdown("</div>", unsafe_allow_html=True)

user_query = st.chat_input("Sawaal likhein (e.g., Class 10 fee, Social, Bus 1 Riyasat Nagar, Bilal attendance)...")
if user_query:
    st.session_state.messages.append({"agent": "You", "text": user_query})
    agent, reply = route_query(user_query, db)
    st.session_state.messages.append({"agent": agent, "text": reply})
    st.rerun()
