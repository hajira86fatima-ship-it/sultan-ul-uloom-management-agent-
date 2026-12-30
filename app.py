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
import random
import re
import threading
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
import streamlit as st
import streamlit.components.v1 as components

page_icon = "supssac.png" if os.path.exists("supssac.png") else "🏫"
st.set_page_config(
    page_title="Sultan-ul-Uloom High School — Management Agent",
    page_icon=page_icon,
    layout="wide",
    initial_sidebar_state="collapsed",
)

WELCOME_GREETING = "Hi! Welcome to Sultan-ul-Uloom High School."

CLASS_TEACHERS = {
    "Nursery": {"name": "Ms. Farhana Begum", "qualification": "NTT, B.A.", "phone": "+91 98480 11001", "email": "nursery.ct@sultanululoom.edu.in"},
    "LKG": {"name": "Mrs. Rubina Sultana", "qualification": "B.A., B.Ed.", "phone": "+91 98480 11002", "email": "lkg.ct@sultanululoom.edu.in"},
    "UKG": {"name": "Mrs. Tasneem Fatima", "qualification": "B.Sc., B.Ed.", "phone": "+91 98480 11003", "email": "ukg.ct@sultanululoom.edu.in"},
    "Class 1": {"name": "Ms. Nazia Parveen", "qualification": "B.A., D.El.Ed.", "phone": "+91 98480 11011", "email": "c1.ct@sultanululoom.edu.in"},
    "Class 2": {"name": "Mrs. Salma Siddiqui", "qualification": "B.Com., B.Ed.", "phone": "+91 98480 11012", "email": "c2.ct@sultanululoom.edu.in"},
    "Class 3": {"name": "Ms. Mehnaz Begum", "qualification": "B.A., B.Ed.", "phone": "+91 98480 11013", "email": "c3.ct@sultanululoom.edu.in"},
    "Class 4": {"name": "Mrs. Shagufta Khan", "qualification": "M.A., B.Ed.", "phone": "+91 98480 11014", "email": "c4.ct@sultanululoom.edu.in"},
    "Class 5": {"name": "Mr. Irfan Ahmed", "qualification": "B.Sc., B.Ed.", "phone": "+91 98480 11015", "email": "c5.ct@sultanululoom.edu.in"},
    "Class 6": {"name": "Mrs. Yasmeen Ali", "qualification": "M.Sc., B.Ed.", "phone": "+91 98480 11016", "email": "c6.ct@sultanululoom.edu.in"},
    "Class 7": {"name": "Mr. Sohail Qureshi", "qualification": "M.A., B.Ed.", "phone": "+91 98480 11017", "email": "c7.ct@sultanululoom.edu.in"},
    "Class 8": {"name": "Mrs. Kahkashan Mirza", "qualification": "M.Sc., B.Ed.", "phone": "+91 98480 11018", "email": "c8.ct@sultanululoom.edu.in"},
    "Class 9": {"name": "Mr. Nadeem Siddiqui", "qualification": "M.A., M.Ed.", "phone": "+91 98480 11019", "email": "c9.ct@sultanululoom.edu.in"},
    "Class 10": {"name": "Mrs. Humera Fatima", "qualification": "M.Sc., M.Ed.", "phone": "+91 98480 11020", "email": "c10.ct@sultanululoom.edu.in"},
}

DRIVER_AVAILABILITY = {
    "Bus 1": "7:00 AM – 8:30 AM & 3:00 PM – 4:30 PM",
    "Bus 2": "7:05 AM – 8:25 AM & 3:00 PM – 4:20 PM",
}

st.markdown(
    """
<style>
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
  overflow-y: auto !important;
  overflow-x: hidden !important;
  height: auto !important;
  max-height: none !important;
}
.stApp, [data-testid="stAppViewContainer"] {
  background: linear-gradient(180deg, #f0fdf4 0%, #f8fafc 48%, #eff6ff 100%) !important;
  color: #0f172a !important;
}
[data-testid="stHeader"] {
  height: 2.2rem !important;
  background: transparent !important;
}
footer { visibility: hidden !important; }
.block-container {
  max-width: 1320px !important;
  width: 100% !important;
  padding: 2.2rem 1rem 1rem 1rem !important;
}
.top-header-card {
  position: relative !important;
  top: 0 !important;
  width: 100% !important;
  z-index: 10;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  background: #ffffff;
  border: 1.5px solid #99f6e4;
  border-left: 7px solid #0d9488;
  border-radius: 16px;
  padding: 9px 16px;
  margin-bottom: 8px;
  box-shadow: 0 4px 14px rgba(13, 148, 136, 0.10);
}
.school-side {
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 240px;
  flex: 1 1 420px;
}
.school-logo {
  width: 50px;
  height: 50px;
  object-fit: contain;
  border-radius: 12px;
  background: #f0fdfa;
  padding: 4px;
  border: 1px solid #99f6e4;
  flex-shrink: 0;
}
.school-name {
  font-size: 20px;
  font-weight: 900;
  color: #0f172a;
  line-height: 1.18;
  margin: 0;
  white-space: normal;
  word-break: break-word;
}
.school-addr {
  font-size: 12px;
  color: #334155;
  margin-top: 2px;
  font-weight: 500;
}
.agent-side {
  display: flex;
  align-items: center;
  gap: 10px;
  background: linear-gradient(135deg, #e0f2fe 0%, #dcfce7 100%) !important;
  color: #0f172a !important;
  border: 1.5px solid #7dd3fc;
  border-radius: 14px;
  padding: 6px 12px;
  min-width: 230px;
  max-width: 330px;
  width: 100%;
  flex: 0 1 310px;
}
.agent-side img {
  width: 42px;
  height: 42px;
  border-radius: 10px;
  background: #ffffff;
  padding: 2px;
  object-fit: cover;
  object-position: top center;
  flex-shrink: 0;
}
.agent-side-title {
  font-size: 14px;
  font-weight: 800;
  line-height: 1.2;
  color: #0f172a;
}
.sub-agent-card {
  background: #ffffff;
  border: 1.5px solid #bae6fd;
  border-radius: 12px;
  padding: 4px 4px 2px 4px;
  text-align: center;
  box-shadow: 0 2px 8px rgba(14, 165, 233, 0.08);
  margin-bottom: 3px;
  transition: transform 0.15s ease;
}
.sub-agent-card:hover { transform: translateY(-2px); }
.sub-agent-card img {
  width: 32px; height: 32px; border-radius: 50%;
  object-fit: cover; object-position: top center;
  border: 2px solid #0d9488; background: #f0fdfa;
}
.sub-agent-name { font-size: 10px; font-weight: 800; color: #0f172a; margin-top: 2px; }
.panel-box {
  background: #ffffff;
  border: 1.5px solid #cbd5e1;
  border-radius: 14px;
  padding: 10px 12px;
  box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
}
.panel-title {
  font-size: 14px;
  font-weight: 800;
  color: #0f172a;
  margin-bottom: 6px;
  border-bottom: 2px solid #ccfbf1;
  padding-bottom: 4px;
}
.msg-row {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  margin: 7px 0;
}
.msg-row.user { justify-content: flex-end; }
.avatar-ring {
  width: 40px; height: 40px; flex: 0 0 40px; border-radius: 50%;
  background: #ffffff; border: 2px solid #0d9488; overflow: hidden;
  box-shadow: 0 3px 10px rgba(13, 148, 136, 0.16);
}
.avatar-ring img { width: 100%; height: 100%; object-fit: cover; object-position: top center; }
.cloud-msg {
  max-width: 92%; background: #ffffff; color: #0f172a;
  border: 1.5px solid #99f6e4; border-radius: 18px 18px 18px 4px;
  padding: 8px 12px; box-shadow: 0 3px 12px rgba(13, 148, 136, 0.08);
  white-space: pre-wrap; word-break: break-word;
}
.cloud-msg a { color: #0369a1; }
.cloud-agent { font-size: 11px; font-weight: 800; color: #0f766e; margin-bottom: 2px; }
.cloud-body { font-size: 13px; line-height: 1.45; color: #0f172a; }
.user-msg {
  max-width: 75%; background: #0d9488 !important; color: #ffffff !important;
  border-radius: 18px 18px 4px 18px; padding: 8px 12px; font-size: 13px;
  box-shadow: 0 3px 10px rgba(13, 148, 136, 0.22); word-break: break-word;
}
.report-card-box {
  margin-top: 6px;
  background: linear-gradient(135deg, #f0fdfa 0%, #eff6ff 100%);
  border: 1.5px solid #5eead4;
  border-radius: 14px;
  padding: 9px 11px;
  overflow-x: auto;
}
.report-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  margin-bottom: 6px;
  font-size: 12px;
  font-weight: 700;
  color: #0f172a;
}
.badge-ok {
  background: #dcfce7; color: #166534; border: 1px solid #86efac;
  padding: 2px 9px; border-radius: 999px; font-size: 11px;
}
.badge-warn {
  background: #fef3c7; color: #92400e; border: 1px solid #fcd34d;
  padding: 2px 9px; border-radius: 999px; font-size: 11px;
}
.badge-low {
  background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5;
  padding: 2px 9px; border-radius: 999px; font-size: 11px;
}
.styled-tbl {
  width: 100%;
  border-collapse: collapse;
  font-size: 12px;
  background: #ffffff;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
}
.styled-tbl th {
  background: linear-gradient(90deg, #0d9488 0%, #0284c7 100%);
  color: #ffffff;
  padding: 6px 8px;
  text-align: center;
  font-weight: 800;
}
.styled-tbl th:first-child, .styled-tbl td:first-child { text-align: left; }
.styled-tbl td {
  padding: 5px 8px;
  border-bottom: 1px solid #e2e8f0;
  color: #0f172a;
  text-align: center;
}
.styled-tbl tbody tr:nth-child(even) { background: #f0fdfa; }
.styled-tbl tbody tr:hover { background: #e0f2fe; }
.leave-card {
  background: #f0fdf4;
  border: 1px solid #bbf7d0;
  border-left: 4px solid #0d9488;
  border-radius: 10px;
  padding: 8px 10px;
  margin-top: 8px;
  font-size: 12px;
}
.stButton > button, .stFormSubmitButton > button {
  background-color: #0d9488 !important;
  color: #ffffff !important;
  border: none !important;
  border-radius: 9px !important;
  font-weight: 700 !important;
  font-size: 12px !important;
  padding: 0.34rem 0.5rem !important;
  white-space: nowrap !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
  background-color: #0f766e !important;
  color: #ffffff !important;
}
.stTextInput input {
  background: #ffffff !important;
  color: #0f172a !important;
  border: 1.5px solid #5eead4 !important;
  border-radius: 9px !important;
}
.input-avatar {
  width: 34px; height: 34px; border-radius: 50%;
  background: #ffffff; border: 2px solid #0d9488 !important;
  overflow: hidden; margin: 2px auto 0 auto;
}
.input-avatar img { width: 100%; height: 100%; object-fit: cover; object-position: top center; }
/* page fixed: sirf chat messages aur right panel apne andar scroll honge */
[data-testid="stLayoutWrapper"]:has(> .st-key-chat_box) { height: calc(100dvh - 362px) !important; flex: 0 0 calc(100dvh - 362px) !important; min-height: 160px !important; }
[data-testid="stLayoutWrapper"]:has(> .st-key-side_panel) { height: calc(100dvh - 150px) !important; flex: 0 0 calc(100dvh - 150px) !important; min-height: 200px !important; }
.st-key-chat_box, .st-key-side_panel { height: 100% !important; max-height: none !important; overflow-y: auto !important; overscroll-behavior: contain; }
@media (min-width: 641px) and (min-height: 561px) {
  html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    height: 100dvh !important; overflow: hidden !important;
  }
  .block-container { padding-bottom: 0 !important; }
}
@media (max-width: 640px) {
  .block-container { padding: 8.2rem 0.6rem 6rem 0.6rem !important; }
  [data-testid="stHeader"] { background: #f0fdf4 !important; }
  .top-header-card { position: fixed !important; top: 3.8rem !important; left: 0.6rem; right: 0.6rem; width: auto !important; z-index: 100; padding: 6px 10px; flex-wrap: nowrap; gap: 6px; }
  [data-testid="stForm"]:has(.input-avatar) { position: fixed; left: 0.6rem; right: 0.6rem; bottom: 0.5rem; top: auto !important; height: auto !important; width: auto !important; z-index: 100; background: #ffffff; padding: 8px !important; }
  .school-side { min-width: 0; flex: 1 1 auto; gap: 8px; }
  .school-logo { width: 36px; height: 36px; }
  .styled-tbl { min-width: 430px; }
  .msg-row .avatar-ring { width: 28px; height: 28px; flex-basis: 28px; }
  .school-name { font-size: 14px; }
  .school-addr { font-size: 10px; }
  .agent-side { min-width: 0; flex: 0 0 auto; width: auto; padding: 4px 8px; }
  .agent-side img, .sub-agent-card, .input-avatar { display: none !important; }
  .agent-side-title { font-size: 11px; }
  .st-key-agent_row [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; overflow-x: auto; }
  .st-key-agent_row [data-testid="stColumn"] { min-width: 105px !important; flex: 0 0 105px !important; }
  [data-testid="stForm"]:has(.input-avatar) [data-testid="stHorizontalBlock"] { flex-wrap: nowrap !important; gap: 6px !important; }
  [data-testid="stForm"]:has(.input-avatar) [data-testid="stColumn"] { min-width: 0 !important; }
  [data-testid="stForm"]:has(.input-avatar) [data-testid="stColumn"]:nth-child(2) { display: none !important; }
  [data-testid="stForm"]:has(.input-avatar) button { font-size: 11px !important; }
  [data-testid="stLayoutWrapper"]:has(> .st-key-chat_box) { height: calc(100dvh - 292px) !important; flex-basis: calc(100dvh - 292px) !important; }
}
.user-avatar { border-color: #0284c7; }
</style>
""",
    unsafe_allow_html=True,
)


def build_full_library():
    items = []
    subjects_by_band = {
        "Pre-Primary": ["English", "Maths", "Rhymes & Drawing", "Urdu"],
        "Primary": ["English", "Maths", "Science", "Social", "Urdu"],
        "Upper": ["English", "Maths", "Science", "Social", "Urdu"],
    }
    classes = [
        ("Nursery", "Pre-Primary", "R1"),
        ("LKG", "Pre-Primary", "R1"),
        ("UKG", "Pre-Primary", "R1"),
    ] + [(f"Class {i}", "Primary" if i <= 5 else "Upper", f"R{2 + (i - 1) // 2}") for i in range(1, 11)]

    idx = 1
    for cls_name, band, rack in classes:
        for s_idx, subj in enumerate(subjects_by_band[band]):
            row = f"Row {(s_idx % 3) + 1}"
            col = f"C{(idx % 3) + 1}"
            total = 24 if cls_name == "Class 10" else 20
            issued = (
                [{"student": "Zaid (6-B)", "issue_date": "2026-12-20", "return_date": "2026-12-30"}]
                if (cls_name == "Class 6" and subj == "English")
                else []
            )
            available = max(total - len(issued), 0)
            title = (
                f"{cls_name} English Reader & Grammar"
                if subj == "English"
                else f"{cls_name} {subj} Textbook & Reader"
            )
            items.append({
                "id": f"LIB-{idx:03d}",
                "title": title,
                "class": cls_name,
                "subject": subj,
                "rack": rack,
                "row": row,
                "col": col,
                "total": total,
                "available": available,
                "issued_to": issued,
            })
            idx += 1
    return items


@st.cache_data
def build_report_cards():
    rng = random.Random(2026)
    classes = ["Nursery", "LKG", "UKG"] + [f"Class {i}" for i in range(1, 11)]
    base_names = [
        "Ayesha Fatima", "Bilal Qureshi", "Sara Mirza", "Sameer Ahmed", "Imran Ali",
        "Zoya Siddiqui", "Ayaan Khan", "Hina Begum", "Mariam Fatima", "Omar Farooq",
        "Zaid Hussain", "Farhan Ahmed", "Sana Sultana", "Rehan Siddiqui", "Nadia Begum",
        "Tariq Mahmood", "Amna Sheikh", "Danish Ali", "Bushra Khan", "Arham Raza",
    ]
    report_cards = {}
    for c_idx, cls in enumerate(classes):
        subjs = ["English", "Maths", "Urdu"] if cls in ["Nursery", "LKG", "UKG"] else ["English", "Maths", "Science", "Social", "Urdu"]
        students = []
        for s_idx in range(10):
            base = base_names[(c_idx * 3 + s_idx) % len(base_names)]
            name = base if s_idx < 5 else f"{base} ({cls.replace('Class ', 'C')}-{s_idx + 1})"
            att = rng.randint(58, 64) if s_idx == 8 else (rng.randint(66, 73) if s_idx == 9 else rng.randint(76, 98))

            subj_scores = {}
            total_obtained = 0
            total_max = 0
            for sub in subjs:
                fa1 = rng.randint(14, 25)
                fa2 = rng.randint(14, 25)
                fa3 = rng.randint(15, 25)
                sa1 = rng.randint(48, 96)
                sub_total = fa1 + fa2 + fa3 + sa1
                total_obtained += sub_total
                total_max += 175
                subj_scores[sub] = {"FA1": fa1, "FA2": fa2, "FA3": fa3, "SA1": sa1, "total": sub_total, "max": 175}

            req_att = 75
            shortfall = max(0, req_att - att)
            status = "Eligible" if att >= 75 else ("Condonation Needed (65-74%)" if att >= 65 else "Short Attendance (<65%)")
            students.append({
                "roll": s_idx + 1,
                "name": name,
                "class": cls,
                "attendance_pct": att,
                "required_final_att_pct": req_att,
                "attendance_shortfall_pct": shortfall,
                "attendance_status": status,
                "subjects": subj_scores,
                "total_obtained": total_obtained,
                "total_max": total_max,
                "percentage": round((total_obtained / total_max) * 100, 2),
            })
        report_cards[cls] = students
    return report_cards


UNIFORM_CATALOG = {
    "Pre-Primary": {
        "boys": "Sky blue shirt, navy blue shorts, school tie, belt, black shoes, navy socks",
        "girls": "Sky blue tunic/pinafore with inner shirt or salwar-kameez, school tie, belt, black shoes, navy socks",
        "sports": "House T-shirt + navy track pants (Wednesdays & Saturdays)",
        "kit_price": 2200,
    },
    "Primary": {
        "boys": "Sky blue shirt, navy blue trousers/shorts, school tie, ID card, belt, black shoes, navy socks",
        "girls": "Sky blue kameez with navy salwar/dupatta (or tunic), school tie, belt, black shoes, navy socks",
        "sports": "House T-shirt + navy track pants (Wednesdays & Saturdays)",
        "kit_price": 2500,
    },
    "Upper": {
        "boys": "Sky blue formal shirt, navy blue trousers, school tie, blazer (winter), belt, black shoes",
        "girls": "Sky blue kameez, navy salwar & dupatta, school tie, blazer (winter), black shoes",
        "sports": "House T-shirt + navy track pants (Wednesdays & Saturdays)",
        "kit_price": 2800,
    },
}


def get_uniform_band(cls_label: str) -> str:
    if cls_label in ["Nursery", "LKG", "UKG"]:
        return "Pre-Primary"
    if cls_label in ["Class 1", "Class 2", "Class 3", "Class 4", "Class 5"]:
        return "Primary"
    return "Upper"


def format_uniform_details(cls_label: str) -> str:
    band = get_uniform_band(cls_label)
    u = UNIFORM_CATALOG[band]
    return (
        f"{cls_label} Uniform Details ({band} Wing):\n"
        f"• Boys: {u['boys']}\n"
        f"• Girls: {u['girls']}\n"
        f"• Sports / PT Dress: {u['sports']}\n"
        f"• Combo Kit Price: Rs.{u['kit_price']} (School Store / Admission Counter)"
    )


DEFAULT_DB = {
    "school": "Sultan-ul-Uloom High School, Syed Ali Chabutra, Hyderabad",
    "fees_table": {
        "Nursery": {"monthly": 1200, "yearly": 14400, "one_time_10pct_off": 12960},
        "LKG": {"monthly": 1200, "yearly": 14400, "one_time_10pct_off": 12960},
        "UKG": {"monthly": 1200, "yearly": 14400, "one_time_10pct_off": 12960},
        "Class 1": {"monthly": 1600, "yearly": 19200, "one_time_10pct_off": 17280},
        "Class 2": {"monthly": 1600, "yearly": 19200, "one_time_10pct_off": 17280},
        "Class 3": {"monthly": 1600, "yearly": 19200, "one_time_10pct_off": 17280},
        "Class 4": {"monthly": 1600, "yearly": 19200, "one_time_10pct_off": 17280},
        "Class 5": {"monthly": 1600, "yearly": 19200, "one_time_10pct_off": 17280},
        "Class 6": {"monthly": 2000, "yearly": 24000, "one_time_10pct_off": 21600},
        "Class 7": {"monthly": 2000, "yearly": 24000, "one_time_10pct_off": 21600},
        "Class 8": {"monthly": 2000, "yearly": 24000, "one_time_10pct_off": 21600},
        "Class 9": {"monthly": 2500, "yearly": 30000, "one_time_10pct_off": 27000},
        "Class 10": {"monthly": 3000, "yearly": 36000, "one_time_10pct_off": 32400},
    },
    "principal": {
        "name": "Mrs. Naheeda Afroz",
        "qualification": "M.A., B.Ed.",
        "email": "principal@sultanululoom.edu.in",
        "contact": "+91 98480 10001",
    },
    "class_teachers": CLASS_TEACHERS,
    "library": build_full_library(),
    "report_cards": build_report_cards(),
    "transport": {
        "Bus 1": {
            "route": "School (Syed Ali Chabutra) <-> Mehdipatnam <-> Tolichowki <-> Hashamabad <-> Bandlaguda X Roads",
            "driver_name": "Mr. Mohammed Rafiq",
            "driver_phone": "+91 98480 30101",
            "incharge_name": "Mrs. Shabana Kausar",
            "incharge_phone": "+91 98480 20104",
            "stops": [
                {"place": "Bandlaguda X Roads", "pickup_time": "7:15 AM", "students_picked": ["Ayaan Khan (UKG-A)", "Hina Begum (Class 3-B)"], "drop_time": "4:12 PM", "students_dropped": ["Ayaan Khan (UKG-A)"
