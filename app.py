import base64
import difflib
import hmac
import html
import json
import os
import random
import re
import threading
import time
import urllib.error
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
[data-testid="stLayoutWrapper"]:has(> .st-key-chat_box) { height: calc(100dvh - 392px) !important; flex: 0 0 calc(100dvh - 392px) !important; min-height: 160px !important; }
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
  .st-key-chat_dock { position: fixed; left: 0.6rem; right: 0.6rem; bottom: 0.5rem; width: auto !important; z-index: 100; background: #ffffff; padding: 8px !important; border-radius: 12px; }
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
  [data-testid="stLayoutWrapper"]:has(> .st-key-chat_box) { height: calc(100dvh - 322px) !important; flex-basis: calc(100dvh - 322px) !important; }
}
.user-avatar { border-color: #0284c7; }
/* Gentle snowfall overlay; decorative and click-through. */
.festive-overlay {
  position: fixed;
  inset: 0;
  z-index: 9999;
  pointer-events: none;
  overflow: hidden;
}
.festive-overlay::before,
.festive-overlay::after {
  content: "";
  position: absolute;
  top: -120%;
  left: 0;
  width: 100%;
  height: 220%;
  pointer-events: none;
  background-repeat: repeat;
}
.festive-overlay::before {
  opacity: .78;
  background-image:
    radial-gradient(3px 3px at 24px 38px, rgba(150,190,220,.75) 98%, transparent),
    radial-gradient(2px 2px at 82px 116px, rgba(170,205,230,.8) 98%, transparent),
    radial-gradient(3px 3px at 146px 72px, rgba(145,185,215,.65) 98%, transparent),
    radial-gradient(2px 2px at 196px 154px, rgba(180,210,235,.8) 98%, transparent),
    radial-gradient(2px 2px at 252px 28px, rgba(155,195,225,.75) 98%, transparent);
  background-size: 280px 190px;
  animation: school-snow-fall 17s linear infinite;
}
.festive-overlay::after {
  opacity: .52;
  background-image:
    radial-gradient(2px 2px at 42px 64px, rgba(120,165,200,.7) 98%, transparent),
    radial-gradient(3px 3px at 118px 142px, rgba(175,205,230,.8) 98%, transparent),
    radial-gradient(2px 2px at 208px 44px, rgba(135,180,210,.7) 98%, transparent),
    radial-gradient(2px 2px at 278px 176px, rgba(170,205,230,.8) 98%, transparent);
  background-size: 340px 230px;
  animation: school-snow-fall 25s linear infinite;
}
@keyframes school-snow-fall {
  from { transform: translate3d(0, -8%, 0); }
  to { transform: translate3d(22px, 55%, 0); }
}
@media (prefers-reduced-motion: reduce) {
  .festive-overlay::before, .festive-overlay::after { animation: none; }
}
</style>
""",
    unsafe_allow_html=True,
)

# Decorative gentle snowfall; pointer-events:none keeps all app controls usable.
st.markdown('<div class="festive-overlay" aria-hidden="true"></div>', unsafe_allow_html=True)


def build_full_library():
    """Demo library catalogue covering subjects and reading/enrichment books."""
    items = []
    classes = [
        ("Nursery", "R1"), ("LKG", "R1"), ("UKG", "R1")
    ] + [(f"Class {i}", f"R{2 + (i - 1) // 2}") for i in range(1, 11)]

    # Catalogue categories are available across classes; titles are class-labelled
    # so a student can search by class, subject, or book type.
    catalogue = [
        ("English", "English Reader & Grammar"),
        ("Hindi", "Hindi Reader & Grammar"),
        ("Urdu", "Urdu Reader & Writing"),
        ("Maths", "Mathematics Practice Book"),
        ("Science", "Science Explorer"),
        ("Social", "Social Studies Reader"),
        ("Drawing", "Drawing & Art Activity Book"),
        ("Painting", "Painting and Colour Art Book"),
        ("Story Books", "Stories for Young Readers"),
        ("Comics", "Educational Comics Collection"),
        ("GK", "General Knowledge for Young Learners"),
        ("AI & New Technology", "AI, Robotics & New Technologies for Students"),
        ("Robotics & Science", "Young Innovators: Robotics and Science"),
    ]
    idx = 1
    for cls_name, rack in classes:
        for s_idx, (category, book_name) in enumerate(catalogue):
            row = f"Row {(s_idx // 3) + 1}"
            col = f"C{(s_idx % 3) + 1}"
            total = 20 if cls_name != "Class 10" else 24
            issued = []
            # DEMO issue records; asli library register se replace karein.
            if category in ("English", "Maths", "Science"):
                pupils = build_report_cards()[cls_name]
                today = datetime.now().date()
                for n in range(2 if category == "English" else 1):
                    taken = today - timedelta(days=n)
                    issued.append({
                        "student": pupils[(s_idx + n) % len(pupils)]["name"],
                        "issue_date": taken.isoformat(),
                        "return_date": (taken + timedelta(days=3)).isoformat(),
                    })
            available = max(total - len(issued), 0)
            items.append({
                "id": f"LIB-{idx:03d}",
                "title": f"{cls_name} {book_name}",
                "class": cls_name,
                "subject": category,
                "rack": rack,
                "row": row,
                "col": col,
                # Illustrative demo price only; replace with the school's verified price.
                "price": {"English": 220, "Hindi": 200, "Urdu": 200, "Maths": 250,
                          "Science": 280, "Social": 260, "Drawing": 150, "Painting": 180,
                          "Story Books": 160, "Comics": 140, "GK": 190,
                          "AI & New Technology": 320, "Robotics & Science": 300}.get(category, 200),
                "total": total,
                "available": available,
                "issued_to": issued,
                "return_days": 3,
            })
            idx += 1
    return items


def build_academic_catalogue():
    """Separate class-wise academic book list; independent of library stock."""
    classes = ["Nursery", "LKG", "UKG"] + [f"Class {i}" for i in range(1, 11)]
    subjects = ["English", "Hindi", "Urdu", "Maths", "Science", "Social"]
    titles = {
        "English": "English Reader & Grammar",
        "Hindi": "Hindi Reader & Grammar",
        "Urdu": "Urdu Reader & Writing",
        "Maths": "Mathematics Textbook & Practice",
        "Science": "General Science Textbook",
        "Social": "Social Studies Textbook",
    }
    demo_prices = {"English": 220, "Hindi": 200, "Urdu": 200, "Maths": 250, "Science": 280, "Social": 260}
    catalogue = []
    for cls in classes:
        active_subjects = subjects if cls not in ["Nursery", "LKG", "UKG"] else ["English", "Hindi", "Urdu", "Maths"]
        for subject in active_subjects:
            # Illustrative demo price only; not an official school price.
            class_factor = 1.0 if cls in ["Nursery", "LKG", "UKG"] else (1.0 + (int(cls.split()[-1]) - 1) * 0.025)
            price = round(demo_prices[subject] * class_factor / 10) * 10
            catalogue.append({"class": cls, "subject": subject, "title": f"{cls} {titles[subject]}", "price": price})
    return catalogue


def build_stationery_catalogue():
    """Demo stationery suggestions by class band; separate from academic books."""
    classes = ["Nursery", "LKG", "UKG"] + [f"Class {i}" for i in range(1, 11)]
    pre_primary = [("Pencils", 10), ("Eraser", 10), ("Sharpener", 15), ("Wax Crayons", 60), ("Drawing Book", 50), ("Colouring Book", 60), ("Glue Stick", 30), ("Child-safe Scissors", 45), ("A4 Notebook", 45)]
    primary = [("Pencils", 10), ("Blue Pens", 15), ("Eraser", 10), ("Sharpener", 15), ("Scale", 20), ("Notebooks", 45), ("Drawing Book", 50), ("Colour Pencils", 80), ("Geometry Notebook", 60), ("Glue Stick", 30)]
    upper = [("Blue/Black Pens", 15), ("Pencils", 10), ("Eraser", 10), ("Sharpener", 15), ("Scale", 20), ("Subject Notebooks", 55), ("Graph Book", 45), ("Geometry Box", 120), ("Practical Record Book", 70), ("Highlighters", 35)]
    result = []
    for cls in classes:
        items = pre_primary if cls in ["Nursery", "LKG", "UKG"] else (primary if cls in [f"Class {i}" for i in range(1, 6)] else upper)
        result.append({"class": cls, "items": items})
    return result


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
                {"place": "Bandlaguda X Roads", "pickup_time": "7:15 AM", "students_picked": ["Ayaan Khan (UKG-A)", "Hina Begum (Class 3-B)"], "drop_time": "4:12 PM", "students_dropped": ["Ayaan Khan (UKG-A)", "Hina Begum (Class 3-B)"], "lat": 17.3152, "lng": 78.4704},
                {"place": "Hashamabad", "pickup_time": "7:28 AM", "students_picked": ["Zaid Hussain (Class 6-B)", "Bilal Qureshi (Class 5-B)"], "drop_time": "3:58 PM", "students_dropped": ["Zaid Hussain (Class 6-B)", "Bilal Qureshi (Class 5-B)"], "lat": 17.3263, "lng": 78.4706},
                {"place": "Tolichowki", "pickup_time": "7:45 AM", "students_picked": ["Farhan Ahmed (Class 9-A)", "Sara Mirza (Class 10-A)"], "drop_time": "3:42 PM", "students_dropped": ["Farhan Ahmed (Class 9-A)", "Sara Mirza (Class 10-A)"], "lat": 17.399, "lng": 78.4157},
                {"place": "Mehdipatnam X Roads", "pickup_time": "7:58 AM", "students_picked": ["Mariam Fatima (Class 7-A)", "Omar Farooq (Class 4-A)"], "drop_time": "3:30 PM", "students_dropped": ["Mariam Fatima (Class 7-A)", "Omar Farooq (Class 4-A)"], "lat": 17.3986, "lng": 78.4365},
                {"place": "Sultan-ul-Uloom School", "pickup_time": "8:15 AM (Reach)", "students_picked": [], "drop_time": "3:15 PM (Start)", "students_dropped": [], "lat": 17.3475, "lng": 78.4719},
            ],
        },
        "Bus 2": {
            "route": "School (Syed Ali Chabutra) <-> Bahadurpura <-> Chandrayangutta <-> Barkas",
            "driver_name": "Mr. Abdul Kareem",
            "driver_phone": "+91 98480 30102",
            "incharge_name": "Ms. Asma Siddiqua",
            "incharge_phone": "+91 98480 20108",
            "stops": [
                {"place": "Barkas", "pickup_time": "7:20 AM", "students_picked": ["Zoya Siddiqui (Nursery-A)", "Tariq Mahmood (Class 4-B)"], "drop_time": "3:58 PM", "students_dropped": ["Zoya Siddiqui (Nursery-A)", "Tariq Mahmood (Class 4-B)"], "lat": 17.3132, "lng": 78.4833},
                {"place": "Chandrayangutta", "pickup_time": "7:34 AM", "students_picked": ["Ayesha Fatima (Class 10-A)", "Rehan Siddiqui (Class 7-B)"], "drop_time": "3:45 PM", "students_dropped": ["Ayesha Fatima (Class 10-A)", "Rehan Siddiqui (Class 7-B)"], "lat": 17.3051, "lng": 78.4743},
                {"place": "Bahadurpura", "pickup_time": "7:52 AM", "students_picked": ["Danish Ali (Class 8-A)", "Bushra Khan (Class 2-A)"], "drop_time": "3:28 PM", "students_dropped": ["Danish Ali (Class 8-A)", "Bushra Khan (Class 2-A)"], "lat": 17.3574, "lng": 78.4617},
                {"place": "Sultan-ul-Uloom School", "pickup_time": "8:10 AM (Reach)", "students_picked": [], "drop_time": "3:15 PM (Start)", "students_dropped": [], "lat": 17.3475, "lng": 78.4719},
            ],
        },
    },
}


def build_gmaps_url(bus_info: dict) -> str:
    stops = bus_info.get("stops", [])
    if len(stops) < 2:
        return "https://www.google.com/maps"
    origin = urllib.parse.quote(f"{stops[0]['lat']},{stops[0]['lng']}")
    dest = urllib.parse.quote(f"{stops[-1]['lat']},{stops[-1]['lng']}")
    waypoints = "|".join([f"{s['lat']},{s['lng']}" for s in stops[1:-1]])
    wp_q = f"&waypoints={urllib.parse.quote(waypoints)}" if waypoints else ""
    return f"https://www.google.com/maps/dir/?api=1&origin={origin}&destination={dest}{wp_q}&travelmode=driving"


def format_bus_details(bus_name: str, bus_info: dict) -> str:
    lines = [
        f"{bus_name} Details (Pick-up & Drop-off):",
        f"• Route: {bus_info['route']}",
        f"• Driver: {bus_info['driver_name']} ({bus_info['driver_phone']}) | Timing: {DRIVER_AVAILABILITY.get(bus_name, '7:00 AM – 4:30 PM')}",
        f"• Incharge Teacher: {bus_info['incharge_name']} ({bus_info['incharge_phone']})",
        "• Stops, Pick-up & Drop-off Details:",
    ]
    for stp in bus_info["stops"]:
        picked = ", ".join(stp.get("students_picked", [])) if stp.get("students_picked") else "School Reach"
        dropped = ", ".join(stp.get("students_dropped", [])) if stp.get("students_dropped") else "School Start"
        p_time = stp.get("pickup_time", "-")
        d_time = stp.get("drop_time", stp.get("time", "-"))
        lines.append(
            f"  - {stp['place']}\n"
            f"    • Pick-up ({p_time}): {picked}\n"
            f"    • Drop-off ({d_time}): {dropped}"
        )
    lines.append(f"• Google Maps Route: {build_gmaps_url(bus_info)}")
    return "\n".join(lines)


def format_person_profile(
    designation: str,
    name: str,
    phone: str,
    email: str = "",
    qualification: str = "",
    class_name: str = "",
    bus_name: str = "",
    timing: str = "",
) -> str:
    lines = [f"Designation: {designation}", f"Name: {name}"]
    if qualification:
        lines.append(f"Qualification: {qualification}")
    if class_name:
        lines.append(f"Class: {class_name}")
    if bus_name:
        lines.append(f"Bus: {bus_name}")
    lines.append(f"Contact No: {phone}")
    if email:
        lines.append(f"Email: {email}")
    if timing:
        lines.append(f"Available Timing: {timing}")
    return "\n".join(lines)


@st.cache_data
def load_knowledge():
    merged = dict(DEFAULT_DB)
    merged["class_teachers"] = {k: dict(v) for k, v in CLASS_TEACHERS.items()}
    if os.path.exists("school_knowledge.json"):
        with open("school_knowledge.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        for k, v in data.items():
            if k == "library":
                if isinstance(v, list) and len(v) >= 30:
                    merged["library"] = v
            elif k == "transport" and isinstance(v, dict):
                for b_name, b_val in v.items():
                    if "stops" in b_val and isinstance(b_val["stops"], dict):
                        continue
                    merged["transport"][b_name] = b_val
            elif k == "class_teachers" and isinstance(v, dict):
                for cls_k, val in v.items():
                    base_info = CLASS_TEACHERS.get(cls_k, {})
                    if isinstance(val, dict):
                        merged["class_teachers"][cls_k] = {
                            "name": val.get("name", base_info.get("name", "Class Teacher")),
                            "qualification": val.get("qualification", base_info.get("qualification", "B.Ed.")),
                            "phone": val.get("phone", base_info.get("phone", "+91 98480 11000")),
                            "email": val.get("email", base_info.get("email", "staff@sultanululoom.edu.in")),
                        }
                    else:
                        prev = merged["class_teachers"].get(cls_k, {})
                        merged["class_teachers"][cls_k] = {
                            "name": str(val),
                            "qualification": prev.get("qualification", base_info.get("qualification", "B.Ed.")),
                            "phone": prev.get("phone", "+91 98480 11000"),
                            "email": prev.get("email", "staff@sultanululoom.edu.in"),
                        }
            elif v:
                merged[k] = v
    return merged


AGENT_ASSETS = {
    "Management Agent": ["management_agent.png.png"],
    "Admission Agent": ["admission_agent.png.png", "management_agent.png.png"],
    "Library Agent": ["library_agent.png.png", "management_agent.png.png"],
    "Academic Agent": ["academic_agent.png.png", "management_agent.png.png"],
    "Transport Agent": ["transport_agent.png.png", "management_agent.png.png"],
    "Principal / Staff Agent": ["management_agent.png.png"],
}


def img_to_uri(paths):
    for path in paths:
        if os.path.exists(path):
            with open(path, "rb") as f:
                b64 = base64.b64encode(f.read()).decode("utf-8")
            ext = "jpeg" if path.lower().endswith((".jpg", ".jpeg")) else "png"
            return f"data:image/{ext};base64,{b64}"
    return None


def fallback_logo_uri():
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">'
        '<rect width="96" height="96" rx="20" fill="#0d9488"/>'
        '<text x="48" y="57" font-size="34" font-family="Arial,sans-serif" font-weight="800" fill="#ffffff" text-anchor="middle">SU</text>'
        '</svg>'
    )
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("utf-8")


def parent_avatar_uri():
    """parent.png rakhenge to wahi dikhegi, warna simple icon."""
    custom = img_to_uri(["parent.png", "assets/parent.png"])
    if custom:
        return custom
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">'
        '<rect width="96" height="96" fill="#e0f2fe"/>'
        '<circle cx="48" cy="36" r="18" fill="#0284c7"/>'
        '<path d="M14 96c0-22 15-36 34-36s34 14 34 36z" fill="#0284c7"/>'
        '</svg>'
    )
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("utf-8")


def fix_ordinals(q: str) -> str:
    words = ("first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth")
    for n, word in enumerate(words, 1):
        q = re.sub(rf"\b{word}(?=\s+(?:class|standard|std)\b)", f"{n}th", q)
    return q


def extract_class_label(q: str):
    q_low = (q or "").lower()
    if "nursery" in q_low or "nusrsery" in q_low:
        return "Nursery"
    if "ukg" in q_low:
        return "UKG"
    if "lkg" in q_low:
        return "LKG"
    # "bus 2", "row 3", "fa 1", "3 din" jaise numbers class nahi hain
    q_num = re.sub(r"\b(?:bus|row|rack|roll|fa|sa)\s*(?:no\.?|number)?\s*\d+\b", " ", q_low)
    q_num = re.sub(r"\b\d+\s*(?:din|days?)\b", " ", q_num)
    q_num = re.sub(r"\b\d+(?:st|nd|rd|th)?\s*(?:%|percent\b|per cent\b|tarikh\b|tareekh\b)", " ", q_num)
    m = re.search(r"\bclass\s*(10|[1-9])(?:st|nd|rd|th)?\b", q_num) or re.search(r"\b(10|[1-9])(?:st|nd|rd|th)?\b", q_num)
    if m:
        return f"Class {m.group(1)}"
    word_map = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}
    mw = re.search(r"\bclass\s+(one|two|three|four|five|six|seven|eight|nine|ten)\b", q_low)
    if mw:
        return f"Class {word_map[mw.group(1)]}"
    return None


def extract_fee_classes(q: str) -> list:
    """Ek class, kai classes ("6 aur 7") ya range ("1 se 5"). Khali list = pura structure."""
    q = re.sub(r"\b\d+(?:st|nd|rd|th)?\s*(?:%|percent\b|per cent\b|tarikh\b|tareekh\b)", " ", q)
    r = re.search(r"\b(10|[1-9])\s*(?:to|se|-|–)\s*(?:class\s*)?(10|[1-9])\b", q)
    if r:
        a, b = sorted((int(r.group(1)), int(r.group(2))))
        return [f"Class {i}" for i in range(a, b + 1)]
    found = [name for key, name in (("nursery", "Nursery"), ("lkg", "LKG"), ("ukg", "UKG")) if key in q]
    found += [f"Class {n}" for n in dict.fromkeys(re.findall(r"\b(10|[1-9])(?:st|nd|rd|th)?\b", q))]
    if not found and extract_class_label(q):
        found = [extract_class_label(q)]
    return found


NAME_FILLER = set("mr mrs ms sir madam maam mam miss ji kaun kon hai hain ka ki ke ko who is about batao bataiye details detail info contact number no phone teacher driver incharge principal".split())


def find_staff(q: str, db: dict):
    """Sirf staff ka naam (poora ya aadha) likhne par profile."""
    words = [w for w in re.findall(r"[a-z]+", q) if w not in NAME_FILLER]
    if not words or re.search(r"\d", q) or any(len(w) < 3 for w in words):
        return None
    p = db["principal"]
    people = [(p["name"], format_person_profile("Principal", p["name"], p["contact"], p["email"], p["qualification"], timing="8:30 AM – 3:30 PM"))]
    for cls, t in db.get("class_teachers", CLASS_TEACHERS).items():
        people.append((t["name"], format_person_profile("Class Teacher", t["name"], t["phone"], t["email"], t.get("qualification", ""), class_name=cls, timing="8:15 AM – 3:30 PM")))
    for bus, b in db["transport"].items():
        for role, key in (("Bus Driver", "driver"), ("Bus Incharge Teacher", "incharge")):
            people.append((b[f"{key}_name"], format_person_profile(role, b[f"{key}_name"], b[f"{key}_phone"], bus_name=bus, timing=DRIVER_AVAILABILITY.get(bus, ""))))
    hits = []
    for name, profile in people:
        tokens = [t for t in re.findall(r"[a-z]+", name.lower()) if t not in NAME_FILLER]
        if all(any(t.startswith(w) for t in tokens) for w in words):
            hits.append(profile)
    return "\n\n".join(hits) or None


def extract_subject_label(q: str):
    q = (q or "").lower()
    if has_word(q, ["painting", "paint"]):
        return "Painting"
    if has_word(q, ["gk", "general knowledge"]):
        return "GK"
    if has_word(q, ["robotics and science", "robotics & science"]):
        return "Robotics & Science"
    if has_word(q, ["ai", "artificial intelligence", "robot", "robotics", "technology", "new technology"]):
        return "AI & New Technology"
    if has_word(q, ["drawing", "art", "colouring", "coloring"]):
        return "Drawing"
    if has_word(q, ["story", "stories", "fiction"]):
        return "Story Books"
    if has_word(q, ["comic", "comics"]):
        return "Comics"
    if has_word(q, ["hindi"]):
        return "Hindi"
    if has_word(q, ["urdu"]):
        return "Urdu"
    if has_word(q, ["math", "maths", "mathematics"]):
        return "Maths"
    if has_word(q, ["social", "sst", "history", "civics", "geography"]):
        return "Social"
    if has_word(q, ["science", "physics", "chemistry", "biology"]):
        return "Science"
    if has_word(q, ["english", "reader", "grammar"]):
        return "English"
    return None



def has_word(q: str, words: list) -> bool:
    # poora word match: "syllabus" mein "bus" ya "kitab" mein "kit" nahi pakdega
    return any(re.search(rf"\b{re.escape(w)}\b", q) for w in words)


def to_chat_html(text: str) -> str:
    safe = html.escape(text.replace("### ", "").replace("**", ""))
    safe = re.sub(r"(https://[^\s<]+)", r'<a href="\1" target="_blank">\1</a>', safe)
    return safe.replace("\n", "<br>")


def format_teachers_table(teachers_map: dict, target_cls: str = None) -> str:
    if target_cls and target_cls in teachers_map:
        info = teachers_map[target_cls]
        return format_person_profile(
            designation="Class Teacher",
            name=info["name"],
            qualification=info.get("qualification", "B.Ed."),
            class_name=target_cls,
            phone=info["phone"],
            email=info["email"],
            timing="8:15 AM – 3:30 PM",
        )
    rows = [
        "| Class | Class Teacher | Qualification | Phone | Email | Timing |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for cls_name, info in teachers_map.items():
        qual = info.get("qualification", "B.Ed.")
        rows.append(f"| {cls_name} | {info['name']} | {qual} | {info['phone']} | {info['email']} | 8:15 AM – 3:30 PM |")
    return "Class-Wise Teachers Directory:\n\n" + "\n".join(rows)


LIBRARY_POLICY = (
    "- Every book must be returned **within 3 days** of the issue date.\n"
    "- The return date is shown in the issue record.\n"
    "- Books must be returned clean and in good condition."
)


def format_library_table(matched: list, cls_label: str = None, subj: str = None) -> str:
    total_books = sum(int(b.get("total", 0)) for b in matched)
    available_books = sum(int(b.get("available", 0)) for b in matched)
    issued_books = max(total_books - available_books, 0)
    heading = (
        f"### 📚 Library Catalogue — {cls_label or 'All Classes'}"
        f"{f' • {subj}' if subj else ''}\n\n"
        f"**Book titles:** {len(matched)}  |  **Total copies:** {total_books}  |  "
        f"**Available:** {available_books}  |  **Issued:** {issued_books}\n\n"
        "**Return policy:** Please return every borrowed book within **3 days** of issue. "
        "Return date is shown in the issue record.\n\n"
    )
    rows = [
        "| Book Title | Class | Subject / Type | Rack | Row | Column | Sample Price (₹) | Total | Available | Issued | Issued To | Issue date | Return date |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- |",
    ]
    for b in matched:
        loc = f"{b['rack']} | {b['row']} | {b['col']}"
        total = int(b.get("total", 0))
        available = int(b.get("available", 0))
        issued = max(total - available, 0)
        records = b.get("issued_to", [])
        issue_dates = ", ".join(str(r.get("issue_date", "-")) for r in records) or "—"
        return_dates = ", ".join(str(r.get("return_date", "-")) for r in records) or "—"
        students = ", ".join(str(r.get("student", "-")) for r in records) or "—"
        rows.append(
            f"| {b['title']} | {b['class']} | {b['subject']} | {loc} | "
            f"₹{b.get('price', '—')} | {total} | {available} | {issued} | {students} | {issue_dates} | {return_dates} |"
        )
    rows.append("")
    issued_rows = [(r, b["title"]) for b in matched for r in b.get("issued_to", [])]
    if issued_rows:
        rows.extend(["#### 📅 Return Schedule", "", "| Student Name | Book Title | Issue Date | Due Date |", "|---|---|---|---|"])
        for r, title in issued_rows:
            due = datetime.strptime(r["return_date"], "%Y-%m-%d").strftime("%d-%m-%Y")
            taken = datetime.strptime(r["issue_date"], "%Y-%m-%d").strftime("%d-%m-%Y")
            rows.append(f"| {r['student']} | {title} | {taken} | **{due}** |")
        rows.append("")
    rows.extend(["#### 📋 Library Return Policy", "", LIBRARY_POLICY, "", "*Demo issue records.*"])
    return heading + "\n".join(rows)



def decide_leave_authority(student_text: str, leave_type: str, days: int, reason: str, db: dict):
    teachers_map = db.get("class_teachers", CLASS_TEACHERS)
    cls_label = extract_class_label(student_text) or "Class 1"
    class_teacher = teachers_map.get(cls_label, {}).get("name", "Class Teacher")
    principal_name = db["principal"]["name"]

    reason_low = (reason or "").lower()
    if days >= 3 or "medical" in reason_low or "hospital" in reason_low or "marriage" in reason_low:
        authority = f"Principal ({principal_name})"
        status = "Pending - Principal approval"
        note = "3+ days / special leave routed to Principal."
    else:
        authority = f"Class Teacher ({class_teacher}) — {cls_label}"
        status = "Pending - Class Teacher approval"
        note = "Routed to student's Class Teacher."

    return cls_label, authority, status, note


def format_student_report_html(r: dict) -> str:
    att = r["attendance_pct"]
    color = "#16a34a" if att >= 75 else ("#d97706" if att >= 65 else "#dc2626")
    subs = r["subjects"]

    def tile(label, value, bg):
        return (f'<div style="flex:1;min-width:110px;background:{bg};color:#fff;border-radius:12px;padding:8px;text-align:center;">'
                f'<div style="font-size:11px;">{label}</div><div style="font-size:19px;font-weight:900;">{value}</div></div>')

    rows = "".join(
        f"<tr><td><b>{html.escape(n)}</b></td><td>{c['FA1']}/25</td><td>{c['FA2']}/25</td><td>{c['FA3']}/25</td>"
        f"<td>{c['SA1']}/100</td><td><b>{c['total']}/{c['max']}</b></td><td><b>{c['total'] * 100 / c['max']:.1f}%</b></td></tr>"
        for n, c in subs.items()
    )
    sums = {k: sum(c[k] for c in subs.values()) for k in ("FA1", "FA2", "FA3", "SA1")}
    rows += (
        f'<tr style="background:#ccfbf1;font-weight:900;"><td>TOTAL</td>'
        + "".join(f"<td>{sums[k]}/{len(subs) * (100 if k == 'SA1' else 25)}</td>" for k in sums)
        + f"<td>{r['total_obtained']}/{r['total_max']}</td><td>{r['percentage']}%</td></tr>"
    )
    return (
        f'<div class="report-card-box">'
        f'<div style="font-size:16px;font-weight:900;">🎓 {html.escape(r["name"])}</div>'
        f'<div style="font-size:12px;margin-bottom:8px;">{html.escape(r["class"])} | Roll No. {r["roll"]} | Demo data</div>'
        f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px;">'
        + tile("Total Marks", f"{r['total_obtained']}/{r['total_max']}", "#0d9488")
        + tile("Percentage", f"{r['percentage']}%", "#0284c7")
        + tile("Attendance", f"{att}%", color)
        + f'</div><div style="font-size:12px;margin-bottom:6px;">Attendance status: <b>{html.escape(r["attendance_status"])}</b></div>'
        f'<table class="styled-tbl"><thead><tr><th>Subject</th><th>FA1</th><th>FA2</th><th>FA3</th><th>SA1</th><th>Total</th><th>%</th></tr></thead>'
        f'<tbody>{rows}</tbody></table></div>'
    )


def format_class_report_html(cls_label: str, students: list) -> str:
    rows_html = []
    for s in students:
        att = s["attendance_pct"]
        badge_cls = "badge-ok" if att >= 75 else ("badge-warn" if att >= 65 else "badge-low")
        rows_html.append(
            f"<tr>"
            f"<td>{s['roll']}</td>"
            f"<td><b>{html.escape(s['name'])}</b></td>"
            f"<td>{s['total_obtained']}/{s['total_max']}</td>"
            f"<td><b>{s['percentage']}%</b></td>"
            f"<td><span class='{badge_cls}'>{att}%</span></td>"
            f"<td>{html.escape(s['attendance_status'])}</td>"
            f"</tr>"
        )
    return (
        f'<div class="report-card-box">'
        f'<div class="report-meta"><span>{html.escape(cls_label)} — FA1, FA2, FA3 &amp; SA1 Result Summary</span></div>'
        f'<table class="styled-tbl">'
        f'<thead><tr><th>Roll</th><th>Student</th><th>Total</th><th>%</th><th>Att%</th><th>Status</th></tr></thead>'
        f'<tbody>{"".join(rows_html)}</tbody>'
        f'</table>'
        f'</div>'
    )


if "fee_ledger" not in st.session_state:
    st.session_state.fee_ledger = {
        "ayesha fatima": {"name": "Ayesha Fatima", "class": "Class 10-A", "yearly_fee": 36000, "payments": [("2026-04-08", 12000), ("2026-08-09", 12000)], "next_due_date": "2027-01-10"},
        "bilal qureshi": {"name": "Bilal Qureshi", "class": "Class 10-A", "yearly_fee": 36000, "payments": [("2026-04-10", 9000)], "next_due_date": "2027-01-10"},
        "zoya": {"name": "Zoya", "class": "Nursery", "yearly_fee": 14400, "payments": [("2026-04-06", 7200), ("2026-09-07", 3600)], "next_due_date": "2027-01-10"},
    }

LEAVE_FILE = "leave_requests.json"
IST = timezone(timedelta(hours=5, minutes=30))
SAMPLE_LEAVES = [
    {
        "id": "LV-101",
        "student": "Ayaan (UKG-A)",
        "class": "UKG",
        "type": "Half-Day",
        "days": 1,
        "date": "2026-12-29",
        "reason": "Doctor appointment",
        "approver": "Class Teacher (Mrs. Tasneem Fatima) — UKG",
        "status": "Approved by Class Teacher",
    }
]


@st.cache_resource
def leave_lock():
    return threading.Lock()


def load_leaves() -> list:
    """Sab users (parents, teachers) ek hi list dekhte hain."""
    if not os.path.exists(LEAVE_FILE):
        return [dict(r) for r in SAMPLE_LEAVES]
    with open(LEAVE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_leaves(items: list):
    tmp = LEAVE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)
    os.replace(tmp, LEAVE_FILE)


def add_leave(entry: dict) -> str:
    with leave_lock():
        items = load_leaves()
        entry["id"] = f"LV-{101 + len(items)}"
        items.insert(0, entry)
        save_leaves(items)
    return entry["id"]


def decide_leave(req_id: str, decision: str, role: str):
    with leave_lock():
        items = load_leaves()
        for r in items:
            if r["id"] == req_id and r["status"].startswith("Pending"):
                r["status"] = f"{decision} by {role}"
                r["decided_on"] = datetime.now(IST).strftime("%d-%m-%Y %I:%M %p")
        save_leaves(items)


def find_leave(text: str):
    m = re.search(r"\blv[\s-]*(\d+)\b", (text or "").lower())
    if not m:
        return None, None
    req_id = f"LV-{m.group(1)}"
    return req_id, next((r for r in load_leaves() if r["id"] == req_id), None)


def leave_status_text(req_id: str, req: dict) -> str:
    if not req:
        return f"{req_id} naam ki koi leave request nahi mili."
    lines = [f"Leave {req_id} — {req['student']}", f"Date: {req['date']} ({req['days']} day(s))", f"Status: {req['status']}"]
    if req.get("decided_on"):
        lines.append(f"Faisla: {req['decided_on']}")
    return "\n".join(lines)


def whatsapp_link(req: dict):
    digits = re.sub(r"\D", "", req.get("parent_phone", ""))
    if len(digits) == 10:
        digits = "91" + digits
    if len(digits) != 12:
        return None
    text = "Sultan-ul-Uloom High School\n" + leave_status_text(req["id"], req)
    return f"https://wa.me/{digits}?text={urllib.parse.quote(text)}"


if "scroll_nonce" not in st.session_state:
    st.session_state.scroll_nonce = 0


def get_setting(name: str, default: str = "") -> str:
    try:
        return st.secrets[name]
    except Exception:
        return os.environ.get(name, default)


def ask_gemini(question: str, db: dict):
    """Sirf tab chalta hai jab GEMINI_API_KEY ho. Student records aur phone numbers nahi bheje jaate."""
    key = get_setting("GEMINI_API_KEY")
    if not key:
        return None
    public_info = {
        "school": db.get("school"),
        "principal": db["principal"]["name"],
        "fees": db.get("fees_table"),
        "uniform": UNIFORM_CATALOG,
        "bus_routes": {name: bus["route"] for name, bus in db["transport"].items()},
    }
    rules = (
        "You are a school help desk. Reply briefly in the user's language. "
        "Use only the school information below for facts. If the answer is not there, "
        "say you do not know and suggest contacting the school office.\n"
        + json.dumps(public_info)
    )
    body = {
        "system_instruction": {"parts": [{"text": rules}]},
        "contents": [{"parts": [{"text": question}]}],
    }
    model = get_setting("GEMINI_MODEL", "gemini-3.8-flash")
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.load(resp)
        parts = data["candidates"][0]["content"]["parts"]
        return "".join(p.get("text", "") for p in parts if not p.get("thought")).strip() or None
    except Exception as e:
        print(f"Gemini error: {e}")
        return None


def mic_log(message: str):
    print(message)
    # screen par chhoti wajah dikhane ke liye (key isme nahi hoti)
    st.session_state.mic_reason = " ".join(message.split())[:220]


def transcribe_audio(audio_bytes: bytes, audio_mime_type: str = "audio/wav"):
    """Mic audio ko Gemini se text mein convert karta hai; temporary failures retry hote hain."""
    st.session_state.mic_reason = ""
    key = get_setting("GEMINI_API_KEY")
    if not key:
        mic_log("Mic transcription: GEMINI_API_KEY is missing.")
        return None
    if not audio_bytes:
        mic_log("Mic transcription: browser ne empty audio bheja.")
        return None

    # Browser ka actual MIME type preserve karein (e.g. audio/webm;codecs=opus).
    audio_mime_type = (audio_mime_type or "audio/webm").split(";")[0].strip().lower()
    supported_audio_types = {
        "audio/aac", "audio/flac", "audio/mp3", "audio/mpeg", "audio/mpga",
        "audio/mp4", "audio/ogg", "audio/opus", "audio/pcm", "audio/wav", "audio/webm",
    }
    if audio_mime_type not in supported_audio_types:
        mic_log(f"Mic transcription: unsupported browser MIME type {audio_mime_type!r}; checking audio signature.")
        # Streamlit/browser recordings commonly use WebM/Opus.
        audio_mime_type = "audio/webm" if audio_bytes[:4] == b"\x1aE\xdf\xa3" else "audio/wav"

    model = get_setting("GEMINI_MODEL", "gemini-3.8-flash")
    body = {"contents": [{"parts": [
        {"text": "Transcribe this school help desk question. Write it in Roman (English) letters, keeping Hindi/Urdu words as Hinglish and names in English spelling. Reply with the transcript only."},
        {"inline_data": {"mime_type": audio_mime_type, "data": base64.b64encode(audio_bytes).decode("utf-8")}},
    ]}]}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

    # 429 / temporary server or network failures can occur briefly; retry without changing app behavior.
    for attempt in range(3):
        req = urllib.request.Request(
            url,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json", "x-goog-api-key": key},
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                data = json.load(resp)
            candidates = data.get("candidates") or []
            if not candidates:
                mic_log(f"Mic transcription: Gemini returned no candidates. Response keys: {list(data.keys())}")
                return None
            parts = (candidates[0].get("content") or {}).get("parts") or []
            transcript = "".join(part.get("text", "") for part in parts if not part.get("thought")).strip()
            if not transcript:
                mic_log("Mic transcription: Gemini response contained no transcript text.")
            return transcript or None
        except urllib.error.HTTPError as e:
            try:
                detail = e.read().decode("utf-8", errors="replace")[:1200]
            except Exception:
                detail = str(e)
            mic_log(f"Mic transcription HTTP {e.code} (attempt {attempt + 1}/3), MIME={audio_mime_type}, bytes={len(audio_bytes)}: {detail}")
            if e.code not in (408, 429, 500, 502, 503, 504) or attempt == 2:
                return None
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            mic_log(f"Mic transcription network/timeout (attempt {attempt + 1}/3), MIME={audio_mime_type}, bytes={len(audio_bytes)}: {e}")
            if attempt == 2:
                return None
        except Exception as e:
            mic_log(f"Mic transcription unexpected error, MIME={audio_mime_type}, bytes={len(audio_bytes)}: {type(e).__name__}: {e}")
            return None
        time.sleep(1.5 * (attempt + 1))
    return None


DEMO_PARENTS = {
    "9000000001": {"pin": "4321", "children": [{"name": "Ayesha Fatima", "class": "Class 10"}]},
    "9000000002": {"pin": "5678", "children": [{"name": "Zaid Hussain", "class": "Class 6"}]},
}


def is_demo() -> bool:
    return not get_setting("PARENTS")


def check_login(kind: str, login_id: str, pin: str):
    """Sahi ho to user dict, warna None. Real school mein PARENTS aur PIN Secrets se aate hain."""
    same = lambda a, b: bool(b) and hmac.compare_digest(str(a).encode(), str(b).encode())
    if kind == "Parent":
        acc = (get_setting("PARENTS") or DEMO_PARENTS).get(login_id)
        if acc and same(pin, acc["pin"]):
            return {"role": "Parent", "phone": login_id, "children": [dict(c) for c in acc["children"]]}
        return None
    for role, key, demo_pin in (("Principal", "PRINCIPAL_PIN", "2222"), ("Class Teacher", "TEACHER_PIN", "1111")):
        if same(pin, get_setting(key, demo_pin if is_demo() else "")):
            return {"role": role}
    return None


def is_own(children: list, name: str, cls: str) -> bool:
    base = name.split(" (")[0].strip().lower()
    return any(c["name"].lower() == base and c["class"] == cls for c in children)


def own_leave(children: list, req: dict) -> bool:
    return bool(req) and is_own(children, req["student"], req.get("class"))


def parent_view(db: dict, children: list) -> dict:
    """Parent ke liye data: doosre bachchon ke naam aur marks hata diye jaate hain."""
    view = dict(db)
    view["parent_children"] = children
    view["report_cards"] = {cls: [r for r in rows if is_own(children, r["name"], cls)] for cls, rows in db["report_cards"].items()}
    names = {c["name"].lower(): c["class"] for c in children}
    transport = {}
    for bus, info in db["transport"].items():
        stops = []
        for stop in info["stops"]:
            stop = dict(stop)
            for key in ("students_picked", "students_dropped"):
                if stop.get(key):
                    mine = [x for x in stop[key] if x.split(" (")[0].lower() in names and f"({names[x.split(' (')[0].lower()]}-" in x]
                    stop[key] = mine or ["Private"]
            stops.append(stop)
        transport[bus] = dict(info, stops=stops)
    view["transport"] = transport
    return view


# ---- ADD-ON: Hindi / Urdu ----
LANG_WORDS = {
    "class": ["कक्षा", "क्लास", "کلاس", "جماعت"], "report card": ["रिपोर्ट कार्ड", "رپورٹ کارڈ"],
    "fees": ["फीस", "फ़ीस", "فیس"], "bus": ["बस", "بس"], "driver": ["ड्राइवर", "ڈرائیور"],
    "route": ["रूट", "रास्ता", "روٹ", "راستہ"], "library": ["लाइब्रेरी", "पुस्तकालय", "لائبریری"],
    "book": ["किताब", "पुस्तक", "کتاب"], "teacher": ["टीचर", "शिक्षक", "ٹیچر", "استاد"],
    "principal": ["प्रिंसिपल", "پرنسپل"], "uniform": ["यूनिफॉर्म", "वर्दी", "یونیفارم", "وردی"],
    "leave": ["छुट्टी", "چھٹی"], "social": ["सामाजिक", "سماجی"], "maths": ["गणित", "ریاضی"],
    "science": ["विज्ञान", "سائنس"], "english": ["अंग्रेज़ी", "अंग्रेजी", "इंग्लिश", "انگریزی", "انگلش"],
    "hindi": ["हिंदी", "हिन्दी", "ہندی"], "urdu": ["उर्दू", "اردو"],
}
TELUGU_WORDS = {
    "class": ["తరగతి", "క్లాస్"], "report card": ["రిపోర్ట్ కార్డ్"], "fees": ["ఫీజు", "ఫీజ్", "ఫీస్"],
    "bus": ["బస్సు", "బస్"], "driver": ["డ్రైవర్"], "route": ["రూట్", "మార్గం"], "library": ["లైబ్రరీ", "గ్రంథాలయం"],
    "book": ["పుస్తకం", "బుక్"], "teacher": ["టీచర్", "ఉపాధ్యాయు"], "principal": ["ప్రిన్సిపాల్"],
    "uniform": ["యూనిఫాం", "యూనిఫామ్"], "leave": ["సెలవు"], "social": ["సాంఘిక", "సోషల్"], "maths": ["గణితం", "లెక్కలు"],
    "science": ["సైన్స్", "విజ్ఞాన"], "english": ["ఇంగ్లీష్", "ఆంగ్లం"], "hindi": ["హిందీ"], "urdu": ["ఉర్దూ"],
}
for _english, _words in TELUGU_WORDS.items():
    LANG_WORDS[_english] = LANG_WORDS.get(_english, []) + _words

AGENT_INTRO = {
    "తెలుగు": {"Admission Agent": "అడ్మిషన్ / ఫీజు వివరాలు ఇవి:", "Library Agent": "లైబ్రరీ వివరాలు ఇవి:",
               "Academic Agent": "చదువు / రిపోర్ట్ వివరాలు ఇవి:", "Transport Agent": "బస్సు వివరాలు ఇవి:",
               "Principal / Staff Agent": "సిబ్బంది / సెలవు వివరాలు ఇవి:", "Management Agent": "నమస్కారం! నేను మీకు ఎలా సహాయం చేయగలను?"},
    "हिंदी": {"Admission Agent": "यह रही एडमिशन / फीस की जानकारी:", "Library Agent": "यह रही लाइब्रेरी की जानकारी:",
              "Academic Agent": "यह रही पढ़ाई / रिपोर्ट की जानकारी:", "Transport Agent": "यह रही बस की जानकारी:",
              "Principal / Staff Agent": "यह रही स्टाफ / छुट्टी की जानकारी:", "Management Agent": "नमस्ते! मैं आपकी क्या मदद करूँ?"},
    "اردو": {"Admission Agent": "یہ رہی داخلہ / فیس کی معلومات:", "Library Agent": "یہ رہی لائبریری کی معلومات:",
             "Academic Agent": "یہ رہی تعلیم / رپورٹ کی معلومات:", "Transport Agent": "یہ رہی بس کی معلومات:",
             "Principal / Staff Agent": "یہ رہی اسٹاف / چھٹی کی معلومات:", "Management Agent": "السلام علیکم! میں آپ کی کیا مدد کروں؟"},
}


TRANSLATIONS = """Stop / Place|स्टॉप / जगह|اسٹاپ / جگہ|స్టాప్ / స్థలం
Students Picked Up|बस में चढ़े छात्र|سوار ہونے والے طلبہ|ఎక్కిన విద్యార్థులు
Students Dropped|उतरे छात्र|اترنے والے طلبہ|దిగిన విద్యార్థులు
Pick-up Time|पिक-अप समय|پک اپ کا وقت|పికప్ సమయం
Drop-off Time|ड्रॉप समय|ڈراپ کا وقت|డ్రాప్ సమయం
Mr.|श्री|جناب|శ్రీ
Mrs.|श्रीमती|محترمہ|శ్రీమతి
Ms.|सुश्री|محترمہ|కుమారి
AM|सुबह|صبح|ఉ.
PM|शाम|شام|సా.
B.A.|बी.ए.|بی اے|బి.ఎ.
B.Ed.|बी.एड.|بی ایڈ|బి.ఎడ్.
B.Sc.|बी.एससी.|بی ایس سی|బి.ఎస్సీ.
B.Com.|बी.कॉम.|بی کام|బి.కాం.
M.A.|एम.ए.|ایم اے|ఎం.ఎ.
M.Sc.|एम.एससी.|ایم ایس سی|ఎం.ఎస్సీ.
M.Ed.|एम.एड.|ایم ایڈ|ఎం.ఎడ్.
D.El.Ed.|डी.एल.एड.|ڈی ایل ایڈ|డి.ఎల్.ఎడ్.
NTT|एन.टी.टी.|این ٹی ٹی|ఎన్.టి.టి.
Farhana|फ़रहाना|فرحانہ|ఫర్హానా
Begum|बेगम|بیگم|బేగం
Rubina|रूबीना|روبینہ|రుబీనా
Sultana|सुल्ताना|سلطانہ|సుల్తానా
Tasneem|तसनीम|تسنیم|తస్నీమ్
Fatima|फ़ातिमा|فاطمہ|ఫాతిమా
Nazia|नाज़िया|نازیہ|నాజియా
Parveen|परवीन|پروین|పర్వీన్
Salma|सलमा|سلمیٰ|సల్మా
Siddiqui|सिद्दीकी|صدیقی|సిద్ధిఖీ
Mehnaz|महनाज़|مہناز|మెహనాజ్
Shagufta|शगुफ़्ता|شگفتہ|షగుఫ్తా
Khan|ख़ान|خان|ఖాన్
Irfan|इरफ़ान|عرفان|ఇర్ఫాన్
Ahmed|अहमद|احمد|అహ్మద్
Yasmeen|यास्मीन|یاسمین|యాస్మీన్
Ali|अली|علی|అలీ
Sohail|सोहेल|سہیل|సోహైల్
Qureshi|क़ुरैशी|قریشی|ఖురేషీ
Kahkashan|कहकशाँ|کہکشاں|కహకషాన్
Mirza|मिर्ज़ा|مرزا|మిర్జా
Nadeem|नदीम|ندیم|నదీమ్
Humera|हुमैरा|حمیرا|హుమేరా
Naheeda|नाहीदा|ناہیدہ|నాహీదా
Afroz|अफ़रोज़|افروز|అఫ్రోజ్
Mohammed|मोहम्मद|محمد|మహ్మద్
Rafiq|रफ़ीक़|رفیق|రఫీక్
Shabana|शबाना|شبانہ|షబానా
Kausar|कौसर|کوثر|కౌసర్
Abdul|अब्दुल|عبدال|అబ్దుల్
Kareem|करीम|کریم|కరీం
Asma|अस्मा|اسماء|అస్మా
Siddiqua|सिद्दीक़ा|صدیقہ|సిద్ధిఖా
Ayesha|आयशा|عائشہ|ఆయేషా
Bilal|बिलाल|بلال|బిలాల్
Sara|सारा|سارہ|సారా
Sameer|समीर|سمیر|సమీర్
Imran|इमरान|عمران|ఇమ్రాన్
Zoya|ज़ोया|زویا|జోయా
Ayaan|अयान|ایان|అయాన్
Hina|हिना|حنا|హీనా
Mariam|मरियम|مریم|మరియం
Omar|उमर|عمر|ఒమర్
Farooq|फ़ारूक़|فاروق|ఫారూఖ్
Zaid|ज़ैद|زید|జైద్
Hussain|हुसैन|حسین|హుసేన్
Farhan|फ़रहान|فرحان|ఫర్హాన్
Sana|सना|ثناء|సనా
Rehan|रेहान|ریحان|రెహాన్
Nadia|नादिया|نادیہ|నాదియా
Tariq|तारिक़|طارق|తారిక్
Mahmood|महमूद|محمود|మహమూద్
Amna|आमना|آمنہ|ఆమ్నా
Sheikh|शेख़|شیخ|షేక్
Danish|दानिश|دانش|డానిష్
Bushra|बुशरा|بشریٰ|బుష్రా
Arham|अरहम|ارحم|అర్హం
Raza|रज़ा|رضا|రజా
Bandlaguda|बंडलागुड़ा|بنڈلہ گوڑہ|బండ్లగూడ
Hashamabad|हशमाबाद|ہاشم آباد|హషామాబాద్
Tolichowki|टोलीचौकी|ٹولی چوکی|టోలిచౌకి
Mehdipatnam|मेहदीपटनम|مہدی پٹنم|మెహదీపట్నం
Barkas|बरकस|بارکس|బార్కస్
Chandrayangutta|चंद्रायनगुट्टा|چندرائن گٹہ|చాంద్రాయణగుట్ట
Bahadurpura|बहादुरपुरा|بہادر پورہ|బహదూర్‌పురా
Syed|सैयद|سید|సయ్యద్
Chabutra|चबूतरा|چبوترہ|చబుత్రా
Sultan-ul-Uloom|सुल्तान-उल-उलूम|سلطان العلوم|సుల్తాన్-ఉల్-ఉలూమ్
X Roads|चौराहा|چوراہا|క్రాస్ రోడ్స్
Class Teacher|क्लास टीचर|کلاس ٹیچر|క్లాస్ టీచర్
Bus Incharge Teacher|बस इंचार्ज टीचर|بس انچارج ٹیچر|బస్ ఇన్‌చార్జ్ టీచర్
Incharge Teacher|इंचार्ज टीचर|انچارج ٹیچر|ఇన్‌చార్జ్ టీచర్
Bus Driver|बस ड्राइवर|بس ڈرائیور|బస్ డ్రైవర్
Driver|ड्राइवर|ڈرائیور|డ్రైవర్
Teachers Directory|शिक्षक सूची|اساتذہ کی فہرست|ఉపాధ్యాయుల జాబితా
Teacher|शिक्षक|استاد|ఉపాధ్యాయుడు
Principal|प्रिंसिपल|پرنسپل|ప్రిన్సిపాల్
Designation|पद|عہدہ|హోదా
Name|नाम|نام|పేరు
Qualification|योग्यता|تعلیمی قابلیت|విద్యార్హత
Contact No|संपर्क नंबर|رابطہ نمبر|ఫోన్ నంబర్
Phone|फ़ोन|فون|ఫోన్
Email|ईमेल|ای میل|ఈమెయిల్
Available Timing|मिलने का समय|دستیابی کا وقت|అందుబాటు సమయం
Timing|समय|وقت|సమయం
Fee Structure|फीस का विवरण|فیس کی تفصیل|ఫీజు వివరాలు
Monthly Fee|मासिक फीस|ماہانہ فیس|నెలవారీ ఫీజు
Yearly Fee|सालाना फीस|سالانہ فیس|వార్షిక ఫీజు
Ek saath bharne par (10% off)|एक साथ भरने पर (10% छूट)|ایک ساتھ ادا کرنے پر (10% رعایت)|ఒకేసారి కడితే (10% తగ్గింపు)
Due Date: Har mahine ki 10th tarikh|आखिरी तारीख: हर महीने की 10 तारीख|آخری تاریخ: ہر مہینے کی 10 تاریخ|చివరి తేదీ: ప్రతి నెల 10వ తేదీ
Sabhi Classes|सभी कक्षाएँ|تمام جماعتیں|అన్ని తరగతులు
All Classes|सभी कक्षाएँ|تمام جماعتیں|అన్ని తరగతులు
Class|कक्षा|جماعت|తరగతి
Details (Pick-up & Drop-off)|विवरण (पिक-अप और ड्रॉप)|تفصیل (پک اپ اور ڈراپ)|వివరాలు (పికప్, డ్రాప్)
Stops, Pick-up & Drop-off Details|स्टॉप, पिक-अप और ड्रॉप|اسٹاپ، پک اپ اور ڈراپ|స్టాప్‌లు, పికప్, డ్రాప్
Google Maps Route|गूगल मैप रास्ता|گوگل میپ راستہ|గూగుల్ మ్యాప్ మార్గం
Route|रास्ता|راستہ|మార్గం
Pick-up|पिक-अप|پک اپ|పికప్
Drop-off|ड्रॉप|ڈراپ|డ్రాప్
School Reach|स्कूल पहुँचना|اسکول آمد|స్కూల్ చేరుట
School Start|स्कूल से रवाना|اسکول سے روانگی|స్కూల్ నుంచి బయలుదేరుట
Reach|पहुँचना|آمد|చేరుట
Start|रवाना|روانگی|బయలుదేరుట
School|स्कूल|اسکول|స్కూల్
Bus|बस|بس|బస్
Library Catalogue|लाइब्रेरी सूची|لائبریری فہرست|లైబ్రరీ జాబితా
Library Return Policy|किताब वापसी के नियम|کتاب واپسی کے اصول|పుస్తకం తిరిగి ఇచ్చే నియమాలు
Return Schedule|वापसी की तारीखें|واپسی کی تاریخیں|తిరిగి ఇచ్చే తేదీలు
Return policy|वापसी नियम|واپسی کا اصول|రిటర్న్ నియమం
Please return every borrowed book within|हर किताब इतने समय में लौटाएँ:|ہر کتاب اتنی مدت میں واپس کریں:|ప్రతి పుస్తకాన్ని ఈ గడువులో తిరిగి ఇవ్వండి:
of issue|(लेने की तारीख से)|(لینے کی تاریخ سے)|(తీసుకున్న తేదీ నుంచి)
Every book must be returned|हर किताब लौटानी है|ہر کتاب واپس کرنی ہے|ప్రతి పుస్తకం తిరిగి ఇవ్వాలి
within 3 days|3 दिन के अंदर|3 دن کے اندر|3 రోజుల్లో
of the issue date|(लेने की तारीख से)|(لینے کی تاریخ سے)|(తీసుకున్న తేదీ నుంచి)
3 days|3 दिन|3 دن|3 రోజులు
The return date is shown in the issue record|वापसी की तारीख रिकॉर्ड में लिखी है|واپسی کی تاریخ ریکارڈ میں درج ہے|తిరిగి ఇచ్చే తేదీ రికార్డులో ఉంది
Return date is shown in the issue record|वापसी की तारीख रिकॉर्ड में लिखी है|واپسی کی تاریخ ریکارڈ میں درج ہے|తిరిగి ఇచ్చే తేదీ రికార్డులో ఉంది
Books must be returned clean and in good condition|किताब साफ़ और अच्छी हालत में लौटाएँ|کتاب صاف اور اچھی حالت میں واپس کریں|పుస్తకాన్ని శుభ్రంగా తిరిగి ఇవ్వండి
Demo issue records|डेमो रिकॉर्ड|ڈیمو ریکارڈ|డెమో రికార్డులు
Book titles|किताबें|کتابیں|పుస్తకాలు
Total copies|कुल प्रतियाँ|کل کاپیاں|మొత్తం కాపీలు
Book Title|किताब का नाम|کتاب کا نام|పుస్తకం పేరు
Subject / Type|विषय|مضمون|సబ్జెక్ట్
Subject|विषय|مضمون|సబ్జెక్ట్
Rack|रैक|ریک|ర్యాక్
Row|पंक्ति|قطار|వరుస
Column|कॉलम|کالم|నిలువు వరుస
Sample Price|नमूना कीमत|نمونہ قیمت|నమూనా ధర
Total Marks|कुल अंक|کل نمبر|మొత్తం మార్కులు
Total|कुल|کل|మొత్తం
TOTAL|कुल|کل|మొత్తం
Available|उपलब्ध|دستیاب|అందుబాటులో
Issued To|किसने ली|کس نے لی|ఎవరు తీసుకున్నారు
Issued|जारी|جاری|ఇచ్చినవి
Issue Date|लेने की तारीख|لینے کی تاریخ|తీసుకున్న తేదీ
Issue date|लेने की तारीख|لینے کی تاریخ|తీసుకున్న తేదీ
Return date|वापसी तारीख|واپسی تاریخ|తిరిగి ఇచ్చే తేదీ
Due Date|आखिरी तारीख|آخری تاریخ|గడువు తేదీ
Student Name|छात्र का नाम|طالب علم کا نام|విద్యార్థి పేరు
Student|छात्र|طالب علم|విద్యార్థి
Academic Books|पाठ्य पुस्तकें|نصابی کتابیں|పాఠ్య పుస్తకాలు
Stationery Items|स्टेशनरी सामान|اسٹیشنری سامان|స్టేషనరీ వస్తువులు
English|अंग्रेज़ी|انگریزی|ఇంగ్లీష్
Hindi|हिंदी|ہندی|హిందీ
Urdu|उर्दू|اردو|ఉర్దూ
Maths|गणित|ریاضی|గణితం
Mathematics|गणित|ریاضی|గణితం
Science|विज्ञान|سائنس|సైన్స్
Social Studies|सामाजिक अध्ययन|سماجی علوم|సాంఘిక శాస్త్రం
Social|सामाजिक|سماجی|సాంఘిక
Reader|रीडर|ریڈر|రీడర్
Uniform Details|यूनिफॉर्म विवरण|یونیفارم کی تفصیل|యూనిఫాం వివరాలు
Boys|लड़के|لڑکے|బాలురు
Girls|लड़कियाँ|لڑکیاں|బాలికలు
Sports / PT Dress|खेल की पोशाक|کھیل کا لباس|క్రీడల దుస్తులు
Combo Kit Price|किट की कीमत|کٹ کی قیمت|కిట్ ధర
Percentage|प्रतिशत|فیصد|శాతం
Attendance status|उपस्थिति स्थिति|حاضری کی حالت|హాజరు స్థితి
Attendance|उपस्थिति|حاضری|హాజరు
Eligible|योग्य|اہل|అర్హులు
Roll No.|रोल नंबर|رول نمبر|రోల్ నంబర్
Roll Number|रोल नंबर|رول نمبر|రోల్ నంబర్
Roll|रोल|رول|రోల్
Status|स्थिति|حالت|స్థితి
Approval ho gaya!|मंज़ूरी हो गई!|منظوری ہو گئی!|ఆమోదం అయింది!
APPROVED|मंज़ूर|منظور|ఆమోదించబడింది
Approved|मंज़ूर|منظور|ఆమోదించబడింది
Leave|छुट्टी|چھٹی|సెలవు
Authority|अधिकारी|مجاز|అధికారి
Note|नोट|نوٹ|గమనిక
Auto approval (demo)|अपने आप मंज़ूरी (डेमो)|خودکار منظوری (ڈیمو)|ఆటో ఆమోదం (డెమో)
Status dekhne ke liye chat mein likhein|स्थिति देखने के लिए चैट में लिखें|حالت دیکھنے کے لیے چیٹ میں لکھیں|స్థితి కోసం చాట్‌లో రాయండి
Demo data|डेमो डेटा|ڈیمو ڈیٹا|డెమో డేటా"""
LANG_COLUMN = {"हिंदी": 1, "اردو": 2, "తెలుగు": 3}


def translate_answer(text: str, lang: str) -> str:
    col = LANG_COLUMN.get(lang)
    if not col:
        return text
    table = {row[0]: row[col] for row in (line.split("|") for line in TRANSLATIONS.split("\n"))}
    words = "|".join(re.escape(k) for k in sorted(table, key=len, reverse=True))
    # HTML tags, links aur email ko waise hi rakhna hai
    pattern = re.compile(r"(<[^>]+>|https?://\S+|\S+@\S+)|(?<![A-Za-z])(" + words + r")(?![A-Za-z])")
    return pattern.sub(lambda m: m.group(1) or table[m.group(2)], text)


def shown_payload(agent: str, payload: dict) -> dict:
    picked = st.session_state.get("lang", "English")
    lang = picked if picked != "English" else payload.get("lang", "English")
    intro = AGENT_INTRO.get(lang, {}).get(agent)
    if not intro:
        return payload
    out = dict(payload)
    if out.get("type") == "html":
        out["html"] = f'<div class="cloud-body" dir="auto">{intro}</div>' + translate_answer(out["html"], lang)
    else:
        out["text"] = intro + "\n\n" + translate_answer(out["text"], lang)
    return out


KNOWN_WORDS = """principal staff teacher teachers faculty class driver incharge transport route report card result marks attendance
fees fee yearly monthly discount uniform dress shoes socks leave chutti library book books reader grammar available issued
return policy rack column social studies science maths english hindi urdu drawing painting story comics robotics technology
stationery pencil notebook geometry textbook nursery student students contact want please there this that with which where
start stop school name phone number kitne kitni batao chahiye
ayesha fatima bilal qureshi sara mirza sameer ahmed imran zoya siddiqui ayaan khan hina begum mariam omar farooq zaid hussain
farhan sana sultana rehan nadia tariq mahmood amna sheikh danish bushra arham raza""".split()


def fix_spelling(q: str) -> str:
    def fix(m):
        word = m.group(0).lower()
        if len(word) < 4 or word in KNOWN_WORDS:
            return m.group(0)
        same = [k for k in KNOWN_WORDS if k[0] == word[0]]
        swapped = [k for k in same if sorted(k) == sorted(word)]
        close = swapped or difflib.get_close_matches(word, same, n=1, cutoff=0.8)
        return close[0] if close else m.group(0)

    return re.sub(r"[A-Za-z]+", fix, q)


def answer_in_language(question: str, db: dict):
    lang = st.session_state.get("lang", "English")
    if re.search(r"[\u0900-\u097f]", question):
        lang = "हिंदी"
    elif re.search(r"[\u0600-\u06ff]", question):
        lang = "اردو"
    elif re.search(r"[\u0c00-\u0c7f]", question):
        lang = "తెలుగు"
    q = question.translate(str.maketrans("०१२३४५६७८९۰۱۲۳۴۵۶۷۸۹", "0123456789" * 2))
    q = q.replace("वीं", "").replace("वी ", " ")
    q = re.sub(r"(\d+)\s*వ(?:ది)?(?=\s)", r"\1", q)
    for english, words in LANG_WORDS.items():
        for word in words:
            q = q.replace(word, f" {english} ")
    agent, payload = route_query(fix_spelling(" ".join(q.split())), db)
    if re.search(r"[\u0900-\u097f\u0600-\u06ff\u0c00-\u0c7f]", question):
        payload = dict(payload, lang=lang)
    return agent, payload


def route_query(query: str, db: dict):
    q = fix_ordinals((query or "").strip().lower())
    if not q:
        return "Management Agent", {"type": "text", "text": WELCOME_GREETING}

    children = db.get("parent_children")
    req_id, req = find_leave(q)
    if req_id:
        if children and not own_leave(children, req):
            req = None
        if not req:
            return "Principal / Staff Agent", {"type": "text", "text": f"{req_id} naam ki koi leave request nahi mili."}
        return "Principal / Staff Agent", {"type": "text", "text": f"Leave request {req_id} status: {req['status']}. Personal details are available only through the school office."}

    if has_word(q, ["staff"]) and has_word(q, ["principal", "all", "sab"]):
        p = db["principal"]
        bus_rows = ["| Bus | Role | Name | Phone |", "|---|---|---|---|"]
        for bus, b in db["transport"].items():
            bus_rows.append(f"| {bus} | Driver | {b['driver_name']} | {b['driver_phone']} |")
            bus_rows.append(f"| {bus} | Incharge Teacher | {b['incharge_name']} | {b['incharge_phone']} |")
        text = (format_person_profile("Principal", p["name"], p["contact"], p["email"], p["qualification"], timing="8:30 AM – 3:30 PM")
                + "\n\n" + format_teachers_table(db.get("class_teachers", CLASS_TEACHERS))
                + "\n\n" + "\n".join(bus_rows))
        return "Principal / Staff Agent", {"type": "text", "text": text}

    staff = find_staff(q, db)
    if staff:
        return "Principal / Staff Agent", {"type": "text", "text": staff}

    cls_label = extract_class_label(q)
    teachers_map = db.get("class_teachers", CLASS_TEACHERS)
    transport_map = db.get("transport", DEFAULT_DB["transport"])

    # Student-name lookup: show only the student's basic profile.
    # Marks and the full report card remain available only when explicitly requested.
    rc_map = db.get("report_cards", DEFAULT_DB["report_cards"])
    student_matches = []
    for class_name, class_students in rc_map.items():
        if cls_label and class_name != cls_label:
            continue
        for student in class_students:
            base_name = student.get("name", "").split(" (")[0].strip()
            if base_name and re.search(r"(?<![a-z])" + re.escape(base_name.lower()) + r"(?![a-z])", q):
                student_matches.append(student)

    if student_matches:
        if len(student_matches) == 1:
            r = student_matches[0]
            return "Academic Agent", {"type": "html", "html": format_student_report_html(r),
                                      "plain": f"{r['name']}, {r['percentage']} percent, attendance {r['attendance_pct']} percent"}

        rows = ["| Class | Roll Number | Class Teacher | Attendance |", "|---|---:|---|---:|"]
        for student in student_matches:
            class_name = student.get("class", "Not available")
            teacher = teachers_map.get(class_name, {})
            teacher_name = teacher.get("name", "Not available") if isinstance(teacher, dict) else str(teacher)
            rows.append(
                f"| {class_name} | {student.get('roll', 'Not available')} | {teacher_name} | "
                f"{student.get('attendance_pct', 'Not available')}% |"
            )
        return "Academic Agent", {
            "type": "text",
            "text": (
                f"'{student_matches[0].get('name', '').split(' (')[0]}' naam ke multiple demo records mile. "
                "Sahi student identify karne ke liye class bhi likhein.\n\n" + "\n".join(rows)
            ),
        }
    bus_no = re.search(r"\bbus\s*(?:no\.?|number)?\s*([12])\b", q)
    bus_key = f"Bus {bus_no.group(1)}" if bus_no else "Bus 1"

    if "driver" in q:
        b = transport_map[bus_key]
        return "Transport Agent", {
            "type": "text",
            "text": format_person_profile(
                designation="Bus Driver",
                name=b["driver_name"],
                phone=b["driver_phone"],
                bus_name=bus_key,
                timing=DRIVER_AVAILABILITY.get(bus_key, "7:00 AM – 4:30 PM"),
            ),
        }

    if "incharge" in q:
        b = transport_map[bus_key]
        return "Transport Agent", {
            "type": "text",
            "text": format_person_profile(
                designation="Bus Incharge Teacher",
                name=b["incharge_name"],
                phone=b["incharge_phone"],
                bus_name=bus_key,
                timing=DRIVER_AVAILABILITY.get(bus_key, "7:15 AM – 4:15 PM"),
            ),
        }

    if "principal" in q:
        p = db["principal"]
        return "Principal / Staff Agent", {
            "type": "text",
            "text": format_person_profile(
                designation="Principal",
                name=p["name"],
                qualification=p["qualification"],
                phone=p["contact"],
                email=p["email"],
                timing="8:30 AM – 3:30 PM",
            ),
        }

    if any(k in q for k in ["teacher", "teachers", "staff", "class teacher", "faculty", "qualification"]) or ("contact" in q and not (bus_no or has_word(q, ["bus", "transport"]))):
        if cls_label or any(k in q for k in ["teacher", "teachers", "staff", "class teacher", "faculty", "qualification"]):
            return "Principal / Staff Agent", {"type": "text", "text": format_teachers_table(teachers_map, cls_label)}
        p = db["principal"]
        return "Principal / Staff Agent", {
            "type": "text",
            "text": format_person_profile(
                designation="Principal",
                name=p["name"],
                qualification=p["qualification"],
                phone=p["contact"],
                email=p["email"],
                timing="8:30 AM – 3:30 PM",
            ),
        }

    if any(k in q for k in ["leave", "chutti", "chhutti", "chuti", "absent", "half-day", "half day"]):
        target_cls = cls_label or "sabhi classes"
        ct = teachers_map.get(cls_label, {}).get("name", "apni class ke teacher")
        return (
            "Principal / Staff Agent",
            {
                "type": "text",
                "text": (
                    f"Leave Desk ({target_cls}):\n"
                    f"• 1–2 din ki leave Class Teacher ({ct}) approve karti/karte hain.\n"
                    f"• 3+ din ya medical/special leave Principal ({db['principal']['name']}) approve karti hain.\n\n"
                    "Parents, side mein (mobile par neeche) 'Leave' tab kholkar form bharein:\n"
                    "1. Apne bachche ka naam chunein\n"
                    "2. Leave type aur kitne din\n"
                    "3. Date (saal-mahina-din, e.g. 2027-01-04)\n"
                    "4. Wajah (reason)\n"
                    "5. Parent WhatsApp number (approval ka message isi par bheja jayega)\n"
                    "6. 'Submit Leave Request' dabayein aur Leave ID note kar lein"
                ),
            },
        )

    if has_word(q, ["uniform", "uniforms", "unifrom", "dress", "tie", "ties", "belt", "belts", "shoe", "shoes", "socks", "kit", "kits"]):
        if not cls_label:
            return "Admission Agent", {"type": "text", "text": "Kaunsi class ka uniform chahiye? e.g. Class 5 uniform"}
        return "Admission Agent", {"type": "text", "text": format_uniform_details(cls_label)}

    fees_table = db.get("fees_table", DEFAULT_DB["fees_table"])
    if has_word(q, ["fee", "fees", "feez", "fess", "due", "dues", "discount", "yearly", "monthly"]):
        if has_word(q, ["bus", "transport", "exam", "admission"]):
            return "Admission Agent", {"type": "text", "text": "Bus, exam aur admission fee ki jaankari abhi record mein nahi hai. School office se poochein.\nTuition fee ke liye likhein: fee structure"}
        classes = [c for c in extract_fee_classes(q) if c in fees_table]
        if len(classes) == 1:
            info = fees_table[classes[0]]
            for word, label in (("yearly", "Yearly"), ("monthly", "Monthly")):
                other = "monthly" if word == "yearly" else "yearly"
                if word in q and other not in q and "discount" not in q:
                    return "Admission Agent", {"type": "text", "text": f"{classes[0]} ki {label} Fee: Rs.{info[word]}"}
        rows = ["| Class | Monthly Fee | Yearly Fee | Ek saath bharne par (10% off) |", "| :--- | :---: | :---: | :---: |"]
        for c in classes or list(fees_table):
            info = fees_table[c]
            rows.append(f"| {c} | Rs.{info['monthly']} | Rs.{info['yearly']} | Rs.{info['one_time_10pct_off']} |")
        title = f"Fee Structure ({', '.join(classes) if classes else 'Sabhi Classes'})"
        return "Admission Agent", {"type": "text", "text": f"{title}\nDue Date: Har mahine ki 10th tarikh\n\n" + "\n".join(rows)}

    if bus_no or has_word(q, ["transport", "transportation", "bus", "buses", "route", "routes", "drop", "dropoff", "map", "maps", "stop", "stops", "pickup", "pick up"]):
        if bus_no:
            return "Transport Agent", {"type": "text", "text": format_bus_details(bus_key, transport_map[bus_key])}
        all_buses = [format_bus_details(b_name, b_info) for b_name, b_info in transport_map.items()]
        return "Transport Agent", {"type": "text", "text": "\n\n".join(all_buses)}

    # class ka naam ho to sirf usi class ke students
    if cls_label and cls_label in rc_map and (
        has_word(q, ["report card", "report cards", "result", "marks", "attendance", "students", "student", "bache", "bachche"])
        or q in (cls_label.lower(), f"{cls_label.lower()} class")
    ):
        return "Academic Agent", {"type": "html", "html": format_class_report_html(cls_label, rc_map[cls_label]),
                                  "plain": f"{cls_label} ke students ka result"}

    if has_word(q, ["report card", "marks", "attendance"]) and not (cls_label and has_word(q, ["class result", "all students"])):
        return "Academic Agent", {"type": "text", "text": "Bachche ka poora naam aur class likhein, e.g. Ayesha Fatima Class 10 report card"}

    rc_map = db.get("report_cards", DEFAULT_DB["report_cards"])
    if children and any(w in q for w in ["report", "result", "marks", "fa1", "fa2", "fa3", "sa1", "attendance", "exam"]):
        cards = "".join(format_student_report_html(r) for rows in rc_map.values() for r in rows)
        note = "<div class='cloud-body'>Aap sirf apne bachche ka record dekh sakte hain.</div>"
        return "Academic Agent", {"type": "html", "html": note + (cards or "Record nahi mila. Office se poochein."), "plain": "Aapke bachche ka report card"}
    if any(w in q for w in ["report", "result", "marks", "fa1", "fa2", "fa3", "sa1", "attendance", "exam"]):
        found = [
            st_rec
            for cls_name, students in rc_map.items()
            if not cls_label or cls_name == cls_label
            for st_rec in students
            if st_rec["name"].split(" (")[0].lower() in q
        ]
        if len(found) > 1 and not cls_label:
            name = found[0]["name"].split(" (")[0]
            classes = ", ".join(r["class"] for r in found)
            return "Academic Agent", {"type": "text", "text": f"{name} naam ke students in classes mein hain: {classes}.\nClass ke saath poochein, e.g. {name} {found[0]['class']} report card"}
        if found:
            st_rec = found[0]
            return "Academic Agent", {
                "type": "html",
                "html": format_student_report_html(st_rec),
                "plain": f"{st_rec['name']} {st_rec['total_obtained']}/{st_rec['total_max']} ({st_rec['percentage']}%)",
            }

    if any(w in q for w in ["report card", "report", "result", "fa1", "fa2", "fa3", "sa1", "attendance", "final exam", "marks"]):
        target_cls = cls_label or "Class 10"
        students = rc_map.get(target_cls, [])
        return "Academic Agent", {
            "type": "html",
            "html": format_class_report_html(target_cls, students),
            "plain": f"{target_cls} report card table",
        }

    # Stationery is separate and is shown only when explicitly requested.
    stationery_intent = has_word(q, ["stationery", "stationary", "pencil", "pencils", "pen", "pens", "eraser", "sharpener", "notebook", "notebooks", "geometry", "school supplies"])
    if stationery_intent:
        if not cls_label:
            return "Academic Agent", {"type": "text", "text": "Stationery list ke liye class batayein. Example: Class 4 stationery items."}
        stationery_rows = build_stationery_catalogue()
        entry = next((x for x in stationery_rows if x["class"].lower() == cls_label.lower()), None)
        if not entry:
            return "Academic Agent", {"type": "text", "text": f"{cls_label} ke liye stationery list nahi mili."}
        lines = [f"### ✏️ {cls_label} – Stationery Items", "", "| No. | Stationery Item | Sample Price (₹) |", "|---:|---|---:|"]
        lines.extend(f"| {i} | {item} | ₹{price} |" for i, (item, price) in enumerate(entry["items"], 1))
        lines.extend(["", "_Prices are illustrative demo prices, not verified school prices._"])
        return "Academic Agent", {"type": "text", "text": "\n".join(lines)}

    # Academic books are independent of library stock, racks and issue records.
    academic_book_intent = any(term in q for term in [
        "academic book", "academic books", "textbook", "textbooks",
        "text book", "text books", "school book list", "school books",
        "subject books", "syllabus books", "books for class", "book list",
        "academic", "prescribed books"
    ])
    library_question = has_word(q, ["library", "rack", "row", "column", "available", "availability", "issued", "issue", "return", "stock", "borrow"])
    if academic_book_intent and not library_question:
        if not cls_label:
            classes_text = "Nursery, LKG, UKG and Class 1 to Class 10"
            return "Academic Agent", {"type": "text", "text": f"Academic book lists are available class-wise for {classes_text}. Please mention the class, e.g. academic books for Class 4."}
        academic_items = [x for x in build_academic_catalogue() if x["class"].lower() == cls_label.lower()]
        subj = extract_subject_label(q)
        if subj:
            academic_items = [x for x in academic_items if x["subject"] == subj]
        if not academic_items:
            return "Academic Agent", {"type": "text", "text": f"{cls_label} ki {subj} textbook record mein nahi hai."}
        rows = [f"### 📚 {cls_label} – Academic Books", "", "| Subject | Academic Book Title | Sample Price (₹) |", "|---|---|---:|"]
        rows.extend(f"| {item['subject']} | {item['title']} | ₹{item['price']} |" for item in academic_items)
        total_price = sum(item["price"] for item in academic_items)
        rows.extend([f"", f"**Sample total for listed books: ₹{total_price}**", "", "_Book titles and prices are illustrative demo data. Confirm the official prescribed list and prices with the school._"])
        return "Academic Agent", {"type": "text", "text": "\n".join(rows)}

    other = next((w for w in ["computer", "telugu", "arabic", "sanskrit"] if has_word(q, [w])), None)
    if other:
        return "Library Agent", {"type": "text", "text": f"{other.title()} ki book library record mein nahi hai."}

    if "return policy" in q or (has_word(q, ["book", "books", "kitab", "library"]) and has_word(q, ["return", "wapas"]) and has_word(q, ["din", "days", "policy"])):
        return "Library Agent", {"type": "text", "text": "Library Return Policy:\n" + LIBRARY_POLICY.replace("**", "").replace("- ", "• ")}

    library_items = db.get("library", DEFAULT_DB["library"])
    if has_word(q, ["library", "book", "books", "textbook", "textbooks", "kitab", "kitaab", "reader", "readers", "rack", "racks", "row", "rows", "col", "issue", "issued", "drawing", "story", "stories", "comic", "comics", "hindi", "ai", "robot", "technology"]) or extract_subject_label(q):
        subj = extract_subject_label(q)
        matched = library_items
        if cls_label:
            matched = [b for b in matched if b.get("class", "").lower() == cls_label.lower()]
        if subj:
            matched = [b for b in matched if b.get("subject", "").lower() == subj.lower()]
        if not matched:
            return "Library Agent", {"type": "text", "text": f"{cls_label or 'Is class'} ke liye {subj or 'book'} stock mein nahi hai."}
        return "Library Agent", {"type": "text", "text": format_library_table(matched, cls_label, subj)}

    ai_text = ask_gemini(query, db)
    if ai_text:
        return "Management Agent", {"type": "text", "text": f"{ai_text}\n\n(AI jawab - zaroori baat office se confirm karein)"}

    return (
        "Management Agent",
        {
            "type": "text",
            "text": (
                "Is sawal ka exact match nahi mila. Aap yeh pooch sakte hain:\n"
                "• Driver contact no / Bus 1 route\n"
                "• Class 5 teacher / Class-wise teachers\n"
                "• Sameer Ahmed report card / Class 10 result\n"
                "• Fee structure / Class 10 fee\n"
                "• Teacher ya driver ka naam\n"
                "• Class 6 English reader"
            ),
        },
    )


db = load_knowledge()

# One shared public app: no login screen.
# Private student-level information and staff approval controls are not exposed
# in a public, no-login app.
user = {"role": "Public", "phone": "", "children": []}
is_parent = False

if "messages" not in st.session_state:
    st.session_state.messages = [{"agent": "Management Agent", "payload": {"type": "text", "text": WELCOME_GREETING}}]

logo_uri = img_to_uri(["supssac.png", "assets/supssac.png", "school_logo.png"]) or fallback_logo_uri()
latest = st.session_state.messages[-1]
active_agent = latest["agent"] if latest["agent"] != "You" else "Management Agent"
desk_uri = img_to_uri(AGENT_ASSETS.get(active_agent, ["management_agent.png.png"])) or fallback_logo_uri()
latest_payload = latest.get("payload", {"type": "text", "text": latest.get("text", "")})
speech_src = latest_payload.get("plain") or latest_payload.get("text") or ""
safe_speech = json.dumps(speech_src[:260]).replace("<", "\\u003c")

school_full = db.get("school", DEFAULT_DB["school"])
if "," in school_full:
    school_title, school_addr = [p.strip() for p in school_full.split(",", 1)]
else:
    school_title, school_addr = school_full, "Hyderabad"

st.markdown(
    f"""
<div class="top-header-card">
  <div class="school-side">
    <img class="school-logo" src="{logo_uri}" alt="Logo" />
    <div>
      <div class="school-name">{html.escape(school_title)}</div>
      <div class="school-addr">{html.escape(school_addr)}</div>
    </div>
  </div>
  <div class="agent-side">
    <img src="{desk_uri}" alt="Agent" />
    <div>
      <div class="agent-side-title">{html.escape(active_agent)}</div>
      <div style="margin-top:4px;display:flex;gap:6px;align-items:center;">
        <span id="st-badge" style="font-size:10.5px;padding:2px 8px;border-radius:999px;background:#0d9488;color:#fff;font-weight:700;">Idle</span>
        <button id="speak-btn" type="button" style="font-size:10.5px;padding:2px 9px;border:none;border-radius:6px;background:#0284c7;color:#ffffff;font-weight:700;cursor:pointer;">Speak</button>
      </div>
    </div>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([1.85, 1.0], gap="medium")

with left_col:
    sub_agents = [
        ("Admission", "Admission Agent", "Fee structure"),
        ("Library", "Library Agent", "Class 6 english reader"),
        ("Academic", "Academic Agent", "Ayesha Fatima Class 10 report card"),
        ("Transport", "Transport Agent", "Bus 1 route"),
        ("Principal", "Principal / Staff Agent", "Principal and all staff"),
    ]
    scols = st.container(key="agent_row").columns(len(sub_agents), gap="small")
    for scol, (short_label, agent_key, q_text) in zip(scols, sub_agents):
        a_uri = img_to_uri(AGENT_ASSETS.get(agent_key, ["management_agent.png.png"])) or fallback_logo_uri()
        with scol:
            card_style = ""
            if agent_key == active_agent:
                card_style = "background:#fbbf24;border:2px solid #b45309;"
                st.markdown(f"<style>.st-key-sub_{short_label} button {{background-color:#ea580c !important;}}</style>", unsafe_allow_html=True)
            st.markdown(f'<div class="sub-agent-card" style="{card_style}"><img src="{a_uri}" /><div class="sub-agent-name">{"Principal & Staff" if short_label == "Principal" else short_label}</div></div>', unsafe_allow_html=True)
            if st.button("Ask Principal & Staff" if short_label == "Principal" else f"Ask {short_label}", key=f"sub_{short_label}", use_container_width=True):
                st.session_state.messages.append({"agent": "You", "payload": {"type": "text", "text": q_text}})
                ag, pl = answer_in_language(q_text, db)
                st.session_state.messages.append({"agent": ag, "payload": pl})
                st.session_state.scroll_nonce += 1
                st.rerun()

    chat_box = st.container(height=280, border=True, key="chat_box")
    with chat_box:
        for msg in st.session_state.messages:
            agent = msg["agent"]
            pl = msg.get("payload") or {"type": "text", "text": msg.get("text", "")}
            if agent != "You":
                pl = shown_payload(agent, pl)
            if agent == "You":
                st.markdown(f'<div class="msg-row user"><div class="user-msg">{html.escape(pl.get("text", ""))}</div><div class="avatar-ring user-avatar"><img src="{parent_avatar_uri()}" alt="Parent" /></div></div>', unsafe_allow_html=True)
            else:
                uri = img_to_uri(AGENT_ASSETS.get(agent, ["management_agent.png.png"])) or fallback_logo_uri()
                if pl.get("type") == "html":
                    st.markdown(
                        f'<div class="msg-row"><div class="avatar-ring"><img src="{uri}" /></div><div class="cloud-msg" style="width:100%;"><div class="cloud-agent">{html.escape(agent)}</div>{pl["html"]}</div></div>',
                        unsafe_allow_html=True,
                    )
                else:
                    txt = pl.get("text", "")
                    if "\n\n|" in txt:
                        head_part, table_part = txt.split("\n\n|", 1)
                        st.markdown(
                            f'<div class="msg-row"><div class="avatar-ring"><img src="{uri}" /></div><div class="cloud-msg"><div class="cloud-agent">{html.escape(agent)}</div><div class="cloud-body">{to_chat_html(head_part)}</div></div></div>',
                            unsafe_allow_html=True,
                        )
                        st.markdown("|" + table_part)
                    else:
                        st.markdown(
                            f'<div class="msg-row"><div class="avatar-ring"><img src="{uri}" /></div><div class="cloud-msg"><div class="cloud-agent">{html.escape(agent)}</div><div class="cloud-body">{to_chat_html(txt)}</div></div></div>',
                            unsafe_allow_html=True,
                        )
        st.markdown('<div id="chat-bottom"></div>', unsafe_allow_html=True)

    with st.container(key="chat_dock"):
        entry = st.chat_input("Sawal likhein ya mic dabakar bolein...", accept_audio=True, key="chat_in")
        clear_clicked = st.button("Clear Chat", key="clear_chat")

    if clear_clicked:
        st.session_state.messages = [{"agent": "Management Agent", "payload": {"type": "text", "text": WELCOME_GREETING}}]
        st.session_state.scroll_nonce += 1
        st.rerun()

    if entry:
        question, mic_error = (entry.text or "").strip(), ""
        if not question and entry.audio:
            with st.spinner("Awaaz sun rahe hain..."):
                audio_bytes = entry.audio.getvalue()
                audio_mime_type = getattr(entry.audio, "type", None) or "audio/wav"
                question = transcribe_audio(audio_bytes, audio_mime_type) or ""
            if not question:
                mic_error = "Awaaz samajh nahi aayi ya mic service set nahi hai. Kripya sawal likhein. " + st.session_state.get("mic_reason", "")
        if question:
            st.session_state.messages.append({"agent": "You", "payload": {"type": "text", "text": question}})
            ag, pl = answer_in_language(question, db)
            st.session_state.messages.append({"agent": ag, "payload": pl})
        elif mic_error:
            st.session_state.messages.append({"agent": "Management Agent", "payload": {"type": "text", "text": mic_error}})
        if question or mic_error:
            st.session_state.scroll_nonce += 1
            st.rerun()

with right_col:
    right_scroll = st.container(height=410, border=False, key="side_panel")
    with right_scroll:
        st.caption("Shared school information desk")
        st.radio("Language / भाषा / زبان / భాష", ["English", "हिंदी", "اردو", "తెలుగు"], horizontal=True, key="lang")
        st.markdown('<div class="panel-box"><div class="panel-title">School Tools & Records</div>', unsafe_allow_html=True)
        tab_bus, tab_rc, tab_uni, tab_fee, tab_leave = st.tabs(["Transport", "Reports", "Uniform", "Fees", "Leave"])

        with tab_bus:
            bus_names = list(db["transport"].keys())
            sel_bus = st.selectbox("Select Bus", bus_names, key="side_bus")
            b_info = db["transport"][sel_bus]
            gmaps_url = build_gmaps_url(b_info)
            st.markdown(
                f"**Driver:** {b_info['driver_name']} (`{b_info['driver_phone']}`)  \n"
                f"**Incharge:** {b_info['incharge_name']} (`{b_info['incharge_phone']}`)  \n"
                f"[Open Route in Google Maps]({gmaps_url})"
            )
            stop_rows = [
                {
                    "Stop / Place": s["place"],
                    "Pick-up Time": s.get("pickup_time", "-"),
                    "Students Picked Up": ", ".join(s.get("students_picked", [])) or "-",
                    "Drop-off Time": s.get("drop_time", s.get("time", "-")),
                    "Students Dropped": ", ".join(s.get("students_dropped", [])) or "-",
                }
                for s in b_info["stops"]
            ]
            stop_rows = [{translate_answer(k, st.session_state.get("lang", "English")): translate_answer(str(v), st.session_state.get("lang", "English")) for k, v in row.items()} for row in stop_rows]
            st.dataframe(stop_rows, use_container_width=True, hide_index=True)

            stops_json = json.dumps(b_info["stops"])
            components.html(
                f"""
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<div id="bus-map" style="height:200px;width:100%;border-radius:10px;border:1px solid #cbd5e1;"></div>
<script>
const stops = {stops_json};
const map = L.map("bus-map").setView([stops[0].lat, stops[0].lng], 12);
L.tileLayer("https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png", {{
  maxZoom: 19, attribution: "&copy; OpenStreetMap"
}}).addTo(map);
const latlngs = stops.map(s => [s.lat, s.lng]);
L.polyline(latlngs, {{ color: "#0d9488", weight: 4 }}).addTo(map);
stops.forEach((s, idx) => {{
  const picked = (s.students_picked && s.students_picked.length) ? s.students_picked.join(", ") : "School Reach";
  const dropped = (s.students_dropped && s.students_dropped.length) ? s.students_dropped.join(", ") : "School Start";
  const pTime = s.pickup_time || "-";
  const dTime = s.drop_time || s.time || "-";
  L.marker([s.lat, s.lng]).addTo(map).bindPopup(
    `<b>${{idx+1}}. ${{s.place}}</b><br/>` +
    `<b>Pick-up (${{pTime}}):</b> ${{picked}}<br/>` +
    `<b>Drop-off (${{dTime}}):</b> ${{dropped}}`
  );
}});
map.fitBounds(L.latLngBounds(latlngs).pad(0.15));
</script>
""",
                height=215,
            )

        with tab_rc:
            rc_cls = st.selectbox("Class", list(db["report_cards"]), key="side_rc")
            kids = db["report_cards"][rc_cls]
            rolls = {k["name"]: k["roll"] for k in kids}
            kid = st.selectbox("Student", list(rolls), key=f"side_kid_{rc_cls}",
                               format_func=lambda n, lg=st.session_state.get("lang", "English"): translate_answer(f"{n.split(' (')[0]} (Roll No. {rolls[n]})", lg))
            st.markdown(translate_answer(format_student_report_html(next(k for k in kids if k["name"] == kid)), st.session_state.get("lang", "English")), unsafe_allow_html=True)

        with tab_uni:
            uni_classes = ["Nursery", "LKG", "UKG"] + [f"Class {i}" for i in range(1, 11)]
            sel_u_cls = st.selectbox("Select Class for Uniform", uni_classes, index=3, key="side_uni")
            st.markdown(format_uniform_details(sel_u_cls).replace("\n", "  \n"))

        with tab_fee:
            st.markdown("**Fee Structure (sabhi classes)**")
            st.dataframe(
                [{"Class": c, "Monthly": f"Rs.{i['monthly']}", "Yearly": f"Rs.{i['yearly']}", "10% off": f"Rs.{i['one_time_10pct_off']}"} for c, i in db["fees_table"].items()],
                use_container_width=True, hide_index=True,
            )
            st.info("Individual student fee records are private. Please contact the school office for a personal fee statement.")

        with tab_leave:
            with st.form("leave_req_form", clear_on_submit=True):
                if is_parent:
                    lv_student = st.selectbox("Bachcha", [f"{c['name']} ({c['class']})" for c in user["children"]])
                else:
                    lv_student = st.text_input("Student Name & Class", placeholder="e.g. Syed Ahmad (Class 5)")
                c_type, c_days = st.columns([2, 1])
                lv_type = c_type.selectbox("Leave Type", ["Half-Day", "Full-Day Leave", "Absence"])
                lv_days = c_days.number_input("Days", min_value=1, max_value=30, value=1, step=1)
                lv_date = st.text_input("Date", value=datetime.now(IST).strftime("%Y-%m-%d"))
                lv_reason = st.text_input("Reason", placeholder="e.g. Fever / Medical")
                lv_phone = st.text_input("Parent WhatsApp No (optional)", value=user.get("phone", ""), placeholder="10 digit mobile number")
                lv_submit = st.form_submit_button("Submit Leave Request", use_container_width=True)

            phone_digits = re.sub(r"\D", "", lv_phone)
            if lv_submit and not lv_student.strip():
                st.warning("Student ka naam aur class likhein, e.g. Syed Ahmad (Class 5)")
            elif lv_submit and lv_phone.strip() and len(phone_digits) not in (10, 12):
                st.warning("WhatsApp number 10 digit ka likhein. Request abhi submit nahi hui.")
            elif lv_submit and not extract_class_label(lv_student):
                st.warning("Student ke naam ke saath class bhi likhein, e.g. Syed Ahmad (Class 5)")
            elif lv_submit:
                student_clean = lv_student.strip()
                reason_clean = lv_reason.strip() or "Not specified"
                cls_lbl, authority, status, note = decide_leave_authority(
                    student_clean, lv_type, int(lv_days), reason_clean, db
                )
                with st.spinner("Leave approval ho raha hai..."):
                    time.sleep(2)
                status = "Approved"
                note = "Auto approval (demo)"
                req_id = add_leave({
                    "student": student_clean,
                    "class": cls_lbl,
                    "type": lv_type,
                    "days": int(lv_days),
                    "date": lv_date.strip() or datetime.now(IST).strftime("%Y-%m-%d"),
                    "reason": reason_clean,
                    "approver": authority,
                    "status": status,
                    "parent_phone": lv_phone.strip(),
                })
                st.session_state.messages.append({
                    "agent": "Principal / Staff Agent",
                    "payload": {
                        "type": "text",
                        "text": (
                            f"✅ Approval ho gaya! Leave {req_id} APPROVED for {student_clean} ({lv_type}, {int(lv_days)} day(s))\n"
                            f"• Status: {status}\n"
                            f"• Authority: {authority}\n"
                            f"• Note: {note}\n"
                            f"• Status dekhne ke liye chat mein likhein: {req_id}"
                        ),
                    },
                })
                st.session_state.scroll_nonce += 1
                st.rerun()

            st.markdown("**Leave ka status dekhein**")
            asked = st.text_input("Leave ID", placeholder="e.g. LV-102", key="status_id")
            if asked.strip():
                found_id, found_req = find_leave(asked)
                if is_parent and not own_leave(user["children"], found_req):
                    found_req = None
                if found_id:
                    st.info(leave_status_text(found_id, found_req).replace("\n", "  \n"))
                else:
                    st.warning("ID aise likhein: LV-102")

            # Public app: requests can be submitted, but private leave lists and
            # approval/rejection controls remain staff-only and are not displayed.
            role = None
            for req in load_leaves() if role else []:
                st.markdown(
                    f'<div class="leave-card">'
                    f'<b>{html.escape(req["id"])}</b> — {html.escape(req["student"])} ({html.escape(req["type"])}, {req["days"]}d)<br/>'
                    f'Date: {html.escape(req["date"])} | Reason: {html.escape(req["reason"])}<br/>'
                    f'<b>{html.escape(req["status"])}</b> — <i>{html.escape(req["approver"])}</i>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                # Principal sab approve kar sakti hain; teacher sirf apne level ki
                allowed = role == "Principal" or req["approver"].startswith("Class Teacher")
                if req["status"].startswith("Pending") and allowed:
                    ok_col, no_col = st.columns(2)
                    if ok_col.button("Approve", key=f"ok_{req['id']}", use_container_width=True):
                        decide_leave(req["id"], "Approved", role)
                        st.rerun()
                    if no_col.button("Reject", key=f"no_{req['id']}", use_container_width=True):
                        decide_leave(req["id"], "Rejected", role)
                        st.rerun()
                elif not req["status"].startswith("Pending") and whatsapp_link(req):
                    st.link_button("Parent ko WhatsApp bhejein", whatsapp_link(req), use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)

components.html(
    f"""
<script>
(function() {{
  const nonce = {st.session_state.scroll_nonce};
  function scrollChatInside() {{
    try {{
      const doc = window.parent.document;
      const anchor = doc.getElementById("chat-bottom");
      if (!anchor) return;
      let el = anchor.parentElement;
      while (el) {{
        const cs = window.parent.getComputedStyle(el);
        if (cs.overflowY === "auto" || cs.overflowY === "scroll") {{
          el.scrollTop = el.scrollHeight;
          break;
        }}
        el = el.parentElement;
      }}
    }} catch (e) {{}}
  }}
  function bindSpeak() {{
    const win = window.parent;
    const btn = win.document.getElementById("speak-btn");
    if (!btn) return;
    btn.onclick = function() {{
      const badge = win.document.getElementById("st-badge");
      if (!("speechSynthesis" in win)) return;
      win.speechSynthesis.cancel();
      const u = new win.SpeechSynthesisUtterance({safe_speech});
      u.onstart = () => {{ if (badge) badge.textContent = "Speaking..."; }};
      u.onend = u.onerror = () => {{ if (badge) badge.textContent = "Idle"; }};
      win.speechSynthesis.speak(u);
    }};
  }}
  setTimeout(scrollChatInside, 80);
  setTimeout(scrollChatInside, 250);
  bindSpeak();
  // bhari photos se page der se banta hai, isliye dobara jodte rahein
  setInterval(bindSpeak, 500);
}})();
</script>
""",
    height=0,
)
