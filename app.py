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

page_icon = "supssac.png" if os.path.exists("supssac.png") else "🏫"
st.set_page_config(
    page_title="Sultan-ul-Uloom High School — Management Agent",
    page_icon=page_icon,
    layout="wide",
    initial_sidebar_state="collapsed",
)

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
  padding-bottom: 3rem !important;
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
  margin-bottom: 14px;
}
.hero-left { display: flex; align-items: center; gap: 16px; }
.hero-logo {
  width: 76px; height: 76px; object-fit: contain;
  border-radius: 16px; background: #ffffff; padding: 6px; border: 1px solid #cbd5e1;
}
.hero-title { font-size: 26px; font-weight: 800; color: #0f172a; margin: 0; line-height: 1.2; }
.hero-sub { font-size: 14px; color: #475569; margin-top: 4px; }
.hero-pill {
  background: #dbeafe; color: #1e40af; font-weight: 700; font-size: 12px;
  padding: 7px 14px; border-radius: 999px; border: 1px solid #93c5fd;
}
.sub-agent-card {
  background: #ffffff;
  border: 1.5px solid #bfdbfe;
  border-radius: 16px;
  padding: 10px 8px 6px 8px;
  text-align: center;
  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
  margin-bottom: 6px;
}
.sub-agent-card img {
  width: 68px; height: 68px; border-radius: 50%;
  object-fit: cover; object-position: top center;
  border: 2px solid #1d4ed8; background: #f8fafc;
}
.sub-agent-name {
  font-size: 12px; font-weight: 800; color: #0f172a; margin-top: 6px;
}
.msg-row { display: flex; align-items: flex-start; gap: 12px; margin: 14px 0; }
.msg-row.user { justify-content: flex-end; }
.avatar-ring {
  width: 60px; height: 60px; flex: 0 0 60px; border-radius: 50%;
  background: #ffffff; border: 2.5px solid #2563eb; overflow: hidden;
  box-shadow: 0 6px 14px rgba(37, 99, 235, 0.2);
}
.avatar-ring img { width: 100%; height: 100%; object-fit: cover; object-position: top center; }
.cloud-msg {
  max-width: 82%; background: #ffffff; color: #0f172a;
  border: 1.5px solid #93c5fd; border-radius: 24px 24px 24px 6px;
  padding: 13px 18px; box-shadow: 0 6px 18px rgba(30, 64, 175, 0.1);
  white-space: pre-wrap;
}
.cloud-agent { font-size: 12px; font-weight: 800; color: #1d4ed8; margin-bottom: 4px; }
.cloud-body { font-size: 15px; line-height: 1.55; color: #0f172a; }
.user-msg {
  max-width: 72%; background: #1d4ed8; color: #ffffff;
  border-radius: 22px 22px 6px 22px; padding: 12px 18px; font-size: 15px;
  box-shadow: 0 6px 16px rgba(29, 78, 216, 0.22);
}
.stButton > button, .stFormSubmitButton > button {
  background-color: #dc2626 !important;
  color: #ffffff !important;
  border: none !important;
  border-radius: 12px !important;
  font-weight: 700 !important;
  box-shadow: 0 4px 12px rgba(220, 38, 38, 0.25) !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
  background-color: #b91c1c !important;
  color: #ffffff !important;
}
.stTextInput input {
  background: #ffffff !important;
  color: #0f172a !important;
  border: 1.5px solid #93c5fd !important;
  border-radius: 12px !important;
}
.input-avatar {
  width: 52px; height: 52px; border-radius: 50%;
  background: #ffffff; border: 2px solid #dc2626;
  overflow: hidden; margin-top: 2px;
  box-shadow: 0 4px 10px rgba(220, 38, 38, 0.2);
}
.input-avatar img { width: 100%; height: 100%; object-fit: cover; object-position: top center; }
</style>
""",
    unsafe_allow_html=True,
)

DEFAULT_DB = {
    "school": "Sultan-ul-Uloom High School, Syed Ali Chabutra, Hyderabad",
    "fee_policy": {
        "monthly_due_day": 10,
        "due_note": "Every month by the 10th (next working day if holiday)",
        "one_time_discount_pct": 10,
        "admission_fee": 0,
        "registration_fee": 500,
        "combo_kit": 2500,
        "books_stationery": 3200,
    },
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
    "admission_documents": [
        "Birth Certificate (copy)",
        "Transfer Certificate (TC) / Previous School Leaving Certificate (for Class 2+)",
        "Previous Class Progress Report / Marksheet",
        "Student & Parents Aadhaar Copy",
        "Passport-size Photographs (Student + Parents)",
        "Address Proof",
    ],
    "principal": {
        "name": "Mrs. Naheeda Afroz",
        "designation": "Principal",
        "qualification": "M.A., B.Ed.",
        "email": "principal@sultanululoom.edu.in",
        "contact": "+91 98480 10001",
    },
    "staff_directory": [
        {"sno": 1, "name": "Mrs. Naheeda Afroz", "designation": "Principal", "class": "Administration", "qualification": "M.A., B.Ed.", "email": "principal@sultanululoom.edu.in", "contact": "+91 98480 10001"},
        {"sno": 2, "name": "Mrs. Zehra Roohi", "designation": "Teacher", "class": "Nursery", "qualification": "D.El.Ed., Montessori", "email": "zehra.roohi@sultanululoom.edu.in", "contact": "+91 98480 10101"},
        {"sno": 3, "name": "Mrs. Waheedunnisa", "designation": "Teacher", "class": "LKG", "qualification": "B.A., D.El.Ed.", "email": "waheedunnisa@sultanululoom.edu.in", "contact": "+91 98480 10102"},
        {"sno": 4, "name": "Mrs. Najmunnisa Begum", "designation": "Teacher", "class": "UKG", "qualification": "B.A., B.Ed.", "email": "najmunnisa@sultanululoom.edu.in", "contact": "+91 98480 10103"},
        {"sno": 5, "name": "Rayees Unissa", "designation": "Teacher", "class": "Class 1", "qualification": "B.Sc., B.Ed.", "email": "rayees.unissa@sultanululoom.edu.in", "contact": "+91 98480 10104"},
        {"sno": 6, "name": "Mr. Md. Shafeeq Ahmed", "designation": "Teacher", "class": "Class 2", "qualification": "B.A., B.Ed.", "email": "shafeeq.ahmed@sultanululoom.edu.in", "contact": "+91 98480 10105"},
        {"sno": 7, "name": "Mrs. M. Sunitha", "designation": "Teacher", "class": "Class 3", "qualification": "B.Sc., B.Ed.", "email": "m.sunitha@sultanululoom.edu.in", "contact": "+91 98480 10106"},
        {"sno": 8, "name": "Mrs. Saba Nikhat", "designation": "Teacher", "class": "Class 4", "qualification": "M.A., B.Ed.", "email": "saba.nikhat@sultanululoom.edu.in", "contact": "+91 98480 10107"},
        {"sno": 9, "name": "Ms. Asma Siddiqua", "designation": "Teacher", "class": "Class 5", "qualification": "B.Sc., B.Ed.", "email": "asma.siddiqua@sultanululoom.edu.in", "contact": "+91 98480 10108"},
        {"sno": 10, "name": "Mrs. Nazera Begum", "designation": "Teacher", "class": "Class 6", "qualification": "B.A., B.Ed.", "email": "nazera.begum@sultanululoom.edu.in", "contact": "+91 98480 10109"},
        {"sno": 11, "name": "Mrs. Anjum Sultana", "designation": "VP/Teacher", "class": "Vice Principal", "qualification": "M.Sc., B.Ed.", "email": "vp.anjum@sultanululoom.edu.in", "contact": "+91 98480 10002"},
        {"sno": 12, "name": "Mr. Mohd Mustafa Ali", "designation": "Teacher", "class": "Class 7", "qualification": "B.Sc., B.Ed.", "email": "mustafa.ali@sultanululoom.edu.in", "contact": "+91 98480 10110"},
        {"sno": 13, "name": "Ms. B. Balamani", "designation": "Teacher", "class": "Class 8", "qualification": "M.A., B.Ed.", "email": "b.balamani@sultanululoom.edu.in", "contact": "+91 98480 10111"},
        {"sno": 14, "name": "Ms. Ruksana Jabeen", "designation": "Teacher", "class": "Class 9", "qualification": "M.Sc., B.Ed.", "email": "ruksana.jabeen@sultanululoom.edu.in", "contact": "+91 98480 10112"},
        {"sno": 15, "name": "Yasmeen Sultana", "designation": "Teacher", "class": "Class 10", "qualification": "M.A., B.Ed.", "email": "yasmeen.sultana@sultanululoom.edu.in", "contact": "+91 98480 10113"},
        {"sno": 16, "name": "Ms. Syeda Zaib Unnisa", "designation": "Teacher", "class": "Class 1 (Sec B)", "qualification": "B.A., D.El.Ed.", "email": "zaib.unnisa@sultanululoom.edu.in", "contact": "+91 98480 10114"},
        {"sno": 17, "name": "Ms. Farhat Saira", "designation": "Teacher", "class": "Class 2 (Sec B)", "qualification": "B.Com., B.Ed.", "email": "farhat.saira@sultanululoom.edu.in", "contact": "+91 98480 10115"},
        {"sno": 18, "name": "Mrs. Farheen Naaz", "designation": "Teacher", "class": "Class 3 (Sec B)", "qualification": "B.Sc., B.Ed.", "email": "farheen.naaz@sultanululoom.edu.in", "contact": "+91 98480 10116"},
        {"sno": 19, "name": "Mrs. Syeda Amtul Siraj", "designation": "Teacher", "class": "Class 4 (Sec B)", "qualification": "M.A., B.Ed.", "email": "amtul.siraj@sultanululoom.edu.in", "contact": "+91 98480 10117"},
        {"sno": 20, "name": "Mrs. Sana Sobia", "designation": "Teacher", "class": "Class 5 (Sec B)", "qualification": "B.Sc., B.Ed.", "email": "sana.sobia@sultanululoom.edu.in", "contact": "+91 98480 10118"},
        {"sno": 21, "name": "Mr. Syed Sajid Ali", "designation": "PT Teacher", "class": "Physical Education", "qualification": "B.P.Ed.", "email": "syed.sajid@sultanululoom.edu.in", "contact": "+91 98480 10119"},
        {"sno": 22, "name": "MOHAMMED SAJID", "designation": "Teacher", "class": "Class 6 (Sec B)", "qualification": "B.Sc., B.Ed.", "email": "mohd.sajid@sultanululoom.edu.in", "contact": "+91 98480 10120"},
        {"sno": 23, "name": "Mrs. Sameena Begum", "designation": "Teacher", "class": "Class 7 (Sec B)", "qualification": "M.A., B.Ed.", "email": "sameena.begum@sultanululoom.edu.in", "contact": "+91 98480 10121"},
        {"sno": 24, "name": "Mrs. Wajida Tasneem", "designation": "Teacher", "class": "Class 8 (Sec B)", "qualification": "M.Sc., B.Ed.", "email": "wajida.tasneem@sultanululoom.edu.in", "contact": "+91 98480 10122"},
    ],
    "subjects": {
        "Maths": "NCERT Mathematics Class 10 — Syllabus, formulas, aur practice sheets Academic Desk par available hain.",
        "Social": "Social Studies (History, Civics, Geography, Economics) — Class 10 notes aur map work Academic Desk par available hain.",
        "Science": "Science (Physics, Chemistry, Biology) — Lab practicals aur NCERT notes available hain.",
        "English": "English — Grammar, comprehension, aur literature notes available hain.",
    },
    "library": [
        {
            "id": "LIB-N01",
            "title": "Nursery Picture & Phonics Book",
            "class": "Nursery-UKG",
            "subject": "English",
            "rack": "R1",
            "row": "Row 1",
            "col": "C1",
            "total": 20,
            "available": 18,
            "issued_to": [
                {"student": "Ayaan (UKG-A)", "issue_date": "2026-12-20", "return_date": "2026-12-30"},
                {"student": "Zoya (Nursery)", "issue_date": "2026-12-22", "return_date": "2027-01-02"},
            ],
        },
        {
            "id": "LIB-105",
            "title": "Primary Science Explorer",
            "class": "Class 1-5",
            "subject": "Science",
            "rack": "R2",
            "row": "Row 2",
            "col": "C2",
            "total": 15,
            "available": 14,
            "issued_to": [
                {"student": "Hina (3-B)", "issue_date": "2026-12-21", "return_date": "2026-12-31"},
            ],
        },
        {
            "id": "LIB-608",
            "title": "Middle School Social Studies & Science Reader",
            "class": "Class 6-8",
            "subject": "Science",
            "rack": "R3",
            "row": "Row 1",
            "col": "C3",
            "total": 18,
            "available": 17,
            "issued_to": [
                {"student": "Mariam (7-A)", "issue_date": "2026-12-19", "return_date": "2026-12-29"},
            ],
        },
        {
            "id": "LIB-101",
            "title": "NCERT Mathematics Class 10",
            "class": "Class 10",
            "subject": "Maths",
            "rack": "R4",
            "row": "Row 2",
            "col": "C1",
            "total": 25,
            "available": 23,
            "issued_to": [
                {"student": "Ayesha Fatima (10-A)", "issue_date": "2026-12-18", "return_date": "2026-12-28"},
                {"student": "Bilal Qureshi (10-A)", "issue_date": "2026-12-20", "return_date": "2026-12-30"},
            ],
        },
        {
            "id": "LIB-402",
            "title": "Drawing & Sketching Book",
            "class": "All Classes",
            "subject": "Drawing",
            "rack": "R5",
            "row": "Row 3",
            "col": "C2",
            "total": 18,
            "available": 17,
            "issued_to": [
                {"student": "Omar (4-A)", "issue_date": "2026-12-23", "return_date": "2027-01-03"},
            ],
        },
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
            data = json.load(f)
        merged = dict(DEFAULT_DB)
        merged.update({k: v for k, v in data.items() if v})
        return merged
    return DEFAULT_DB


AGENT_ASSETS = {
    "Management Agent": ["management_agent.png.png", "management_agent.png", "assets/management_agent.png"],
    "Admission Agent": ["admission_agent.png.png", "admission_agent.png", "management_agent.png.png", "assets/admission_agent.png"],
    "Library Agent": ["library_agent.png.png", "library_agent.png", "management_agent.png.png", "assets/library_agent.png"],
    "Academic Agent": ["academic_agent.png.png", "academic_agent.png", "management_agent.png.png", "assets/academic_agent.png"],
    "Transport Agent": ["transport_agent.png.png", "transport_agent.png", "management_agent.png.png", "assets/transport_agent.png"],
    "Principal / Staff Agent": ["principal_agent.png.png", "staff_agent.png.png", "management_agent.png.png", "assets/management_agent.png"],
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
        '<rect width="96" height="96" rx="20" fill="#15803d"/>'
        '<text x="48" y="57" font-size="34" font-family="Arial,sans-serif" font-weight="800" fill="#ffffff" text-anchor="middle">SU</text>'
        '</svg>'
    )
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("utf-8")


def format_staff_card(person: dict) -> str:
    return (
        f"Name: {person.get('name', '-')}\n"
        f"Designation: {person.get('designation', '-')}\n"
        f"Class / Desk: {person.get('class', '-')}\n"
        f"Qualification: {person.get('qualification', '-')}\n"
        f"Email: {person.get('email', '-')}\n"
        f"Contact: {person.get('contact', '-')}"
    )


if "fee_ledger" not in st.session_state:
    st.session_state.fee_ledger = {
        "ayesha fatima": {
            "name": "Ayesha Fatima",
            "class": "Class 10-A",
            "yearly_fee": 36000,
            "payments": [("2026-04-08", 12000), ("2026-08-09", 12000)],
            "next_due_date": "2027-01-10",
        },
        "bilal qureshi": {
            "name": "Bilal Qureshi",
            "class": "Class 10-A",
            "yearly_fee": 36000,
            "payments": [("2026-04-10", 9000)],
            "next_due_date": "2027-01-10",
        },
        "zoya": {
            "name": "Zoya",
            "class": "Nursery",
            "yearly_fee": 14400,
            "payments": [("2026-04-06", 7200), ("2026-09-07", 3600)],
            "next_due_date": "2027-01-10",
        },
    }

if "leave_requests" not in st.session_state:
    st.session_state.leave_requests = [
        {
            "id": "LV-101",
            "student": "Ayaan (UKG-A)",
            "type": "Half-Day",
            "date": "2026-12-29",
            "reason": "Doctor appointment",
            "status": "Pending",
        }
    ]


def route_query(query: str, db: dict):
    q = (query or "").strip().lower()
    if not q:
        return (
            "Management Agent",
            "Assalamu Alaikum! Main Management Agent hoon. Aap Library, Documents, Fees, Student Fee Ledger, Teacher/Principal details, Bus 1, Attendance, ya Leave Approval pooch sakti hain.",
        )

    staff = db.get("staff_directory", DEFAULT_DB["staff_directory"])
    policy = db.get("fee_policy", DEFAULT_DB["fee_policy"])
    fees_table = db.get("fees_table", DEFAULT_DB["fees_table"])
    subjects = db.get("subjects", DEFAULT_DB["subjects"])

    # 0. Leave Approval Status lookup via chat
    if any(k in q for k in ["leave status", "approval", "approved", "halfday", "half-day", "gate pass", "leave request"]):
        reqs = st.session_state.leave_requests
        if reqs:
            lines = [
                f"• {r['id']} — {r['student']} | {r['type']} ({r['date']}) | Reason: {r['reason']} | Status: {r['status']}"
                for r in reqs
            ]
            return "Principal / Staff Agent", "Leave Requests Status:\n" + "\n".join(lines)
        return "Principal / Staff Agent", "Abhi koi leave request submit nahi hui hai."

    # 1. Library FIRST
    library_items = db.get("library", DEFAULT_DB["library"])
    library_keywords = [
        "library", "rack", "row", "col", "column", "issue", "issued", "return",
        "catalog", "catalogue", "drawing", "drwaing", "ncert", "comic", "coding",
        "book", "books", "borrow", "borrowed", "reader",
    ]
    is_admission_kit = any(k in q for k in ["combo", "kit", "uniform", "stationery", "cost", "price", "fee", "fees"])
    if any(k in q for k in library_keywords) and not is_admission_kit:
        stop_words = {
            "library", "book", "books", "available", "availabe", "want", "know",
            "about", "which", "details", "show", "rack", "row", "column", "col",
            "issue", "issued", "return", "date", "student", "name", "class", "reader",
        }
        q_words = [w for w in q.replace("drwaing", "drawing").split() if len(w) >= 2 and w not in stop_words]
        class_num = None
        for n in ["10", "9", "8", "7", "6", "5", "4", "3", "2", "1", "nursery", "lkg", "ukg"]:
            if f" {n} " in f" {q} ":
                class_num = n
                break
        matched = []
        for b in library_items:
            b_title = str(b.get("title", "")).lower()
            b_class = str(b.get("class", "")).lower()
            b_subj = str(b.get("subject", "")).lower()
            b_issued = " ".join([i.get("student", "") for i in b.get("issued_to", [])]).lower()
            haystack = f"{b_title} {b_class} {b_subj} {b_issued}"
            word_ok = (not q_words) or any(w in haystack for w in q_words if not w.isdigit())
            class_ok = True
            if class_num and class_num.isdigit():
                c_val = int(class_num)
                if "nursery" in b_class or "ukg" in b_class:
                    class_ok = False
                elif "1-5" in b_class:
                    class_ok = 1 <= c_val <= 5
                elif "6-8" in b_class:
                    class_ok = 6 <= c_val <= 8
                elif "10" in b_class:
                    class_ok = c_val == 10
                elif "all" in b_class:
                    class_ok = True
            if word_ok and class_ok:
                matched.append(b)
        if not matched:
            return "Library Agent", "Is query ke mutabik library mein koi exact book nahi mili."
        lines = []
        for b in matched:
            loc = f"{b.get('rack', '-')}-{b.get('row', '-')}-{b.get('col', '-')}"
            header = (
                f"{b.get('title', 'Book')} [{b.get('class', 'All')} | {b.get('subject', '-')}] — "
                f"Location: {loc} | Stock: {b.get('available', 0)}/{b.get('total', 0)} available"
            )
            issued = b.get("issued_to", [])
            if issued:
                issued_str = "; ".join([
                    f"{i.get('student', 'Student')} (Issued: {i.get('issue_date', '-')}, Return: {i.get('return_date', '-')})"
                    for i in issued
                ])
                lines.append(f"{header}\nIssued to: {issued_str}")
            else:
                lines.append(f"{header}\nIssued to: Abhi koi issue nahi hai")
        return "Library Agent", "\n\n".join(lines)

    # 2. Admission Documents
    if any(k in q for k in ["document", "documents", "doc", "docs", "tc", "transfer certificate", "birth certificate", "bonafide", "adhar", "aadhaar", "checklist"]):
        is_early = any(k in q for k in ["nursery", "nusrsery", "lkg", "ukg", "pre-primary", "montessori"])
        if is_early:
            docs = [
                "Birth Certificate (copy)",
                "Student & Parents Aadhaar Copy",
                "Passport-size Photographs (Student + Parents)",
                "Address Proof",
                "Vaccination / Immunization Card (recommended)",
            ]
            note = "Nursery/LKG/UKG ke liye TC aur Previous Marksheet zaroori nahi hai."
        else:
            docs = db.get("admission_documents", DEFAULT_DB["admission_documents"])
            note = "Original TC & verification office mein check honge."
        return "Admission Agent", "Admission Documents Required:\n• " + "\n• ".join(docs) + f"\n\n(Note: {note})"

    # 3. Single Teacher / Principal Lookup
    staff_triggers = [
        "principal", "head", "vp", "vice principal", "teacher", "staff", "mail", "email",
        "contact", "phone", "mobile", "qualification", "degree", "naheeda", "zehra",
        "waheedunnisa", "najmunnisa", "rayees", "shafeeq", "sunitha", "saba", "asma",
        "nazera", "anjum", "mustafa", "balamani", "ruksana", "yasmeen", "zaib",
        "farhat", "farheen", "amtul", "sana", "sajid", "sameena", "wajida",
    ]
    if any(k in q for k in staff_triggers):
        if "principal" in q or "naheeda" in q:
            return "Principal / Staff Agent", format_staff_card(db.get("principal", DEFAULT_DB["principal"]))
        if "vp" in q or "vice principal" in q or "anjum" in q:
            vp = next((s for s in staff if "vp" in s.get("designation", "").lower() or "anjum" in s.get("name", "").lower()), None)
            if vp:
                return "Principal / Staff Agent", format_staff_card(vp)
        q_tokens = [t for t in q.replace(".", " ").split() if len(t) >= 3 and t not in {"teacher", "staff", "email", "mail", "contact", "phone", "qualification", "class", "details"}]
        name_matches = [s for s in staff if any(tok in s.get("name", "").lower() for tok in q_tokens)]
        if name_matches:
            return "Principal / Staff Agent", format_staff_card(name_matches[0])
        return "Principal / Staff Agent", "Kripya kisi 1 teacher ya Principal ka naam likhein."

    # 4. Student Fee Ledger lookup by student name
    for key, rec in st.session_state.fee_ledger.items():
        if key in q and any(w in q for w in ["fee", "fees", "paid", "balance", "due", "baki"]):
            paid_total = sum(amt for _, amt in rec["payments"])
            balance_due = max(rec["yearly_fee"] - paid_total, 0)
            dates_str = ", ".join([f"{dt} (Rs.{amt})" for dt, amt in rec["payments"]])
            return (
                "Admission Agent",
                f"Student: {rec['name']} ({rec['class']})\nPaid Dates: {dates_str}\nTotal Paid: Rs.{paid_total} | Balance Due: Rs.{balance_due}\nNext Due Date: {rec['next_due_date']}",
            )

    # 5. Subjects
    if any(k in q for k in ["social", "socail", "sst", "history", "civics", "geography", "economics"]):
        return "Academic Agent", subjects.get("Social", DEFAULT_DB["subjects"]["Social"])
    if any(k in q for k in ["math", "maths", "mathematics", "algebra", "geometry"]):
        return "Academic Agent", subjects.get("Maths", DEFAULT_DB["subjects"]["Maths"])
    if any(k in q for k in ["science", "physics", "chemistry", "biology"]):
        return "Academic Agent", subjects.get("Science", DEFAULT_DB["subjects"]["Science"])
    if any(k in q for k in ["english", "grammar"]):
        return "Academic Agent", subjects.get("English", DEFAULT_DB["subjects"]["English"])

    # 6. Fees (Single class table by default)
    if any(k in q for k in ["fee", "fees", "registration", "discount", "tuition", "payment", "pay", "admission", "due"]):
        matched_class = None
        for cls_name in fees_table.keys():
            if cls_name.lower() in q:
                matched_class = cls_name
                break
        if not matched_class:
            num_map = {
                "1": "Class 1", "1st": "Class 1", "2": "Class 2", "2nd": "Class 2",
                "3": "Class 3", "3rd": "Class 3", "4": "Class 4", "4th": "Class 4",
                "5": "Class 5", "5th": "Class 5", "6": "Class 6", "6th": "Class 6",
                "7": "Class 7", "7th": "Class 7", "8": "Class 8", "8th": "Class 8",
                "9": "Class 9", "9th": "Class 9", "10": "Class 10", "10th": "Class 10",
            }
            for token, cname in num_map.items():
                if f" {token} " in f" {q} " and cname in fees_table:
                    matched_class = cname
                    break

        policy_note = (
            f"Due Date: Har mahine ki {policy['monthly_due_day']}th tarikh | "
            f"One-Time Discount: {policy['one_time_discount_pct']}% | "
            f"Registration: Rs.{policy['registration_fee']}"
        )
        if matched_class and not any(w in q for w in ["all", "full", "sab", "poora", "list"]):
            info = fees_table[matched_class]
            table_md = (
                "| Class | Monthly Fee | Yearly Fee | 10% One-Time Off |\n"
                "| :--- | :---: | :---: | :---: |\n"
                f"| {matched_class} | Rs.{info['monthly']} | Rs.{info['yearly']} | Rs.{info['one_time_10pct_off']} |"
            )
            return "Admission Agent", f"{policy_note}\n\n{table_md}"

        rows_md = "\n".join(
            [f"| {k} | Rs.{v['monthly']} | Rs.{v['yearly']} | Rs.{v['one_time_10pct_off']} |" for k, v in fees_table.items()]
        )
        table_md = (
            "| Class | Monthly Fee | Yearly Fee | 10% One-Time Off |\n"
            "| :--- | :---: | :---: | :---: |\n"
            f"{rows_md}"
        )
        return "Admission Agent", f"{policy_note}\n\n{table_md}"

    # 7. Attendance
    if any(k in q for k in ["attendance", "pre-final", "condonation", "bilal", "ayesha", "sara", "imran", "marks"]):
        att = db.get("academics", DEFAULT_DB["academics"])["class_10a_attendance"]
        summary = ", ".join([f"{name}: {info['pct']}% ({info['status']})" for name, info in att.items()])
        steps = " -> ".join(db.get("academics", DEFAULT_DB["academics"])["condonation_steps"])
        return "Academic Agent", f"Class 10-A Attendance: {summary}\n\nSteps: {steps}"

    # 8. Transport / Bus
    if any(k in q for k in ["bus", "transport", "driver", "stop", "route", "riyasat", "hashamabad", "bandlaguda"]):
        b = db.get("transport", DEFAULT_DB["transport"])["Bus 1"]
        stops = "\n• ".join([f"{k}: {v}" for k, v in b["stops"].items()])
        return "Transport Agent", f"Bus 1 Driver: {b['driver']}, Incharge: {b['incharge']}.\n\nStops:\n• {stops}"

    # 9. Leave rules
    if any(k in q for k in ["leave", "incharge"]):
        r = db.get("leave_rules", DEFAULT_DB["leave_rules"])
        return "Principal / Staff Agent", f"1-3 Days: {r['1_to_3_days']}\nHalf-Day: {r['half_day']}\n3+ Days: {r['3_plus_days']}"

    return "Management Agent", "Main Management Agent hoon. Aap Library, Documents, Fees, Student Fee, Teacher/Principal, Bus 1, Attendance, ya Leave pooch sakti hain."


db = load_knowledge()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "agent": "Management Agent",
            "text": "Assalamu Alaikum! Main Management Agent hoon. Aap Library, Documents, Fees, Student Fee, Teacher/Principal, Bus 1, Attendance, ya Leave pooch sakti hain.",
        }
    ]

logo_uri = img_to_uri([
    "supssac.png", "assets/supssac.png", "school_logo.png", "school_logo.png.png",
    "school_logo.jpg", "school_logo.jpeg", "assets/school_logo.png", "logo.png",
]) or fallback_logo_uri()
school_name = html.escape(db.get("school", "Syed Ali Chabutra, Hyderabad"))

st.markdown(
    f'<div class="hero-card"><div class="hero-left"><img class="hero-logo" src="{logo_uri}" alt="School Logo" /><div><div class="hero-title">Sultan-ul-Uloom High School</div><div class="hero-sub">{school_name} • Multi-Agent Desk</div></div></div><div class="hero-pill">3D Avatar + Voice Ready</div></div>',
    unsafe_allow_html=True,
)

latest = st.session_state.messages[-1]
active_agent = latest["agent"] if latest["agent"] != "You" else "Management Agent"
active_text = latest["text"]
desk_uri = img_to_uri(AGENT_ASSETS.get(active_agent, ["management_agent.png.png"])) or fallback_logo_uri()
safe_speech = json.dumps(active_text[:280])

components.html(
    f"""
<div style="font-family:system-ui,-apple-system,sans-serif;background:linear-gradient(135deg,#1e3a8a 0%,#0f172a 100%);color:#fff;border-radius:18px;padding:14px 20px;display:flex;align-items:center;gap:18px;flex-wrap:wrap;box-shadow:0 10px 24px rgba(15,23,42,0.18);">
  <img id="desk-img" src="{desk_uri}" alt="{html.escape(active_agent)}" style="width:92px;height:92px;border-radius:18px;background:#fff;padding:4px;object-fit:contain;" />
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

sub_agents = [
    ("Admission", "Admission Agent", "Class 10 fee"),
    ("Library", "Library Agent", "Library"),
    ("Academic", "Academic Agent", "Class 10-A attendance"),
    ("Transport", "Transport Agent", "Bus 1 route"),
    ("Principal", "Principal / Staff Agent", "Principal"),
]
cols = st.columns(len(sub_agents))
for col, (short_label, agent_key, q_text) in zip(cols, sub_agents):
    a_uri = img_to_uri(AGENT_ASSETS.get(agent_key, ["management_agent.png.png"])) or fallback_logo_uri()
    with col:
        st.markdown(
            f'<div class="sub-agent-card"><img src="{a_uri}" alt="{html.escape(short_label)}" /><div class="sub-agent-name">{html.escape(short_label)}</div></div>',
            unsafe_allow_html=True,
        )
        if st.button(f"Ask {short_label}", key=f"sub_{short_label}", use_container_width=True):
            st.session_state.messages.append({"agent": "You", "text": q_text})
            agent, reply = route_query(q_text, db)
            st.session_state.messages.append({"agent": agent, "text": reply})
            st.rerun()

for msg in st.session_state.messages:
    agent = msg["agent"]
    safe_text = html.escape(msg["text"])
    if agent == "You":
        st.markdown(f'<div class="msg-row user"><div class="user-msg">{safe_text}</div></div>', unsafe_allow_html=True)
    else:
        uri = img_to_uri(AGENT_ASSETS.get(agent, ["management_agent.png.png"])) or fallback_logo_uri()
        av_html = f'<img src="{uri}" alt="{html.escape(agent)}" />'
        if "| Class |" in msg["text"]:
            st.markdown(
                f'<div class="msg-row"><div class="avatar-ring">{av_html}</div><div class="cloud-msg"><div class="cloud-agent">{html.escape(agent)}</div></div></div>',
                unsafe_allow_html=True,
            )
            st.markdown(msg["text"])
        else:
            st.markdown(
                f'<div class="msg-row"><div class="avatar-ring">{av_html}</div><div class="cloud-msg"><div class="cloud-agent">{html.escape(agent)}</div><div class="cloud-body">{safe_text}</div></div></div>',
                unsafe_allow_html=True,
            )

with st.expander("Parent Fee Ledger & Leave Approval Desk", expanded=False):
    tab_fee, tab_leave = st.tabs(["Student Fee Ledger", "Leave Request & Approval"])

    with tab_fee:
        student_key = st.selectbox(
            "Select Student",
            options=list(st.session_state.fee_ledger.keys()),
            format_func=lambda k: f"{st.session_state.fee_ledger[k]['name']} ({st.session_state.fee_ledger[k]['class']})",
        )
        rec = st.session_state.fee_ledger[student_key]
        paid_total = sum(amt for _, amt in rec["payments"])
        balance_due = max(rec["yearly_fee"] - paid_total, 0)
        paid_dates_str = ", ".join([f"{dt}: Rs.{amt}" for dt, amt in rec["payments"]]) or "No payments yet"
        st.markdown(
            f"| Student | Class | Paid Dates & Amounts | Total Paid | Balance Due | Next Due Date |\n"
            f"| :--- | :--- | :--- | :---: | :---: | :---: |\n"
            f"| {rec['name']} | {rec['class']} | {paid_dates_str} | Rs.{paid_total} | Rs.{balance_due} | {rec['next_due_date']} |"
        )

    with tab_leave:
        with st.form("leave_req_form", clear_on_submit=True):
            l_col1, l_col2, l_col3 = st.columns(3)
            with l_col1:
                lv_student = st.text_input("Student Name & Class", placeholder="e.g. Hina (3-B)")
            with l_col2:
                lv_type = st.selectbox("Leave Type", ["Half-Day", "Full-Day Leave", "Absence"])
            with l_col3:
                lv_date = st.text_input("Date", value="2026-12-29")
            lv_reason = st.text_input("Reason", placeholder="e.g. Fever / Family emergency")
            lv_submit = st.form_submit_button("Submit Leave Request")

        if lv_submit and lv_student.strip():
            new_id = f"LV-{101 + len(st.session_state.leave_requests)}"
            st.session_state.leave_requests.append({
                "id": new_id,
                "student": lv_student.strip(),
                "type": lv_type,
                "date": lv_date.strip() or "2026-12-29",
                "reason": lv_reason.strip() or "Not specified",
                "status": "Pending",
            })
            st.rerun()

        for idx, req in enumerate(st.session_state.leave_requests):
            r_c1, r_c2, r_c3 = st.columns([6, 2, 2])
            r_c1.write(f"**{req['id']}** — {req['student']} | {req['type']} ({req['date']}) | {req['reason']} | Status: **{req['status']}**")
            if r_c2.button("Approve", key=f"app_{idx}"):
                st.session_state.leave_requests[idx]["status"] = "Approved"
                st.rerun()
            if r_c3.button("Reject", key=f"rej_{idx}"):
                st.session_state.leave_requests[idx]["status"] = "Rejected"
                st.rerun()

with st.form("chat_form", clear_on_submit=True):
    in_col, av_col, btn_col = st.columns([8, 1, 1.5])
    with in_col:
        user_query = st.text_input("Question", value="", placeholder="", label_visibility="collapsed")
    with av_col:
        st.markdown(f'<div class="input-avatar"><img src="{desk_uri}" alt="Agent" /></div>', unsafe_allow_html=True)
    with btn_col:
        submitted = st.form_submit_button("Send", use_container_width=True)

if submitted and user_query.strip():
    st.session_state.messages.append({"agent": "You", "text": user_query.strip()})
    agent, reply = route_query(user_query.strip(), db)
    st.session_state.messages.append({"agent": agent, "text": reply})
    st.rerun()
