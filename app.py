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
import urllib.parse
import streamlit as st
import streamlit.components.v1 as components

page_icon = "supssac.png" if os.path.exists("supssac.png") else "🏫"
st.set_page_config(
    page_title="Sultan-ul-Uloom High School — Management Agent",
    page_icon=page_icon,
    layout="wide",
    initial_sidebar_state="collapsed",
)

WELCOME_GREETING = "Assalamu Alaikum! Welcome to Sultan-ul-Uloom High School."

st.markdown(
    """
<style>
html { scroll-behavior: smooth; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
  background: linear-gradient(180deg, #eef6ff 0%, #f8fafc 45%, #e6f0fa 100%) !important;
  color: #0f172a !important;
}
footer { visibility: hidden !important; }
.block-container {
  max-width: 1160px !important;
  padding-top: 0.75rem !important;
  padding-bottom: 5.5rem !important;
}
.sticky-top-wrap {
  position: sticky;
  top: 0;
  z-index: 999;
  background: rgba(238, 246, 255, 0.96);
  backdrop-filter: blur(8px);
  padding: 6px 0 8px 0;
  border-bottom: 1px solid #cbd5e1;
  margin-bottom: 14px;
}
.hero-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  background: #ffffff;
  border: 1px solid #bfdbfe;
  border-left: 6px solid #15803d;
  border-radius: 18px;
  padding: 12px 18px;
  box-shadow: 0 8px 20px rgba(15, 23, 42, 0.08);
  margin-bottom: 10px;
}
.hero-left { display: flex; align-items: center; gap: 14px; }
.hero-logo {
  width: 62px; height: 62px; object-fit: contain;
  border-radius: 14px; background: #ffffff; padding: 5px; border: 1px solid #cbd5e1;
}
.hero-title { font-size: 23px; font-weight: 800; color: #0f172a; margin: 0; line-height: 1.15; }
.hero-sub { font-size: 13px; color: #475569; margin-top: 3px; }
.hero-pill {
  background: #dcfce7; color: #166534; font-weight: 700; font-size: 12px;
  padding: 6px 13px; border-radius: 999px; border: 1px solid #86efac;
}
.sub-agent-card {
  background: #ffffff;
  border: 1.5px solid #bfdbfe;
  border-radius: 14px;
  padding: 8px 6px 5px 6px;
  text-align: center;
  box-shadow: 0 3px 10px rgba(15, 23, 42, 0.06);
  margin-bottom: 5px;
}
.sub-agent-card img {
  width: 52px; height: 52px; border-radius: 50%;
  object-fit: cover; object-position: top center;
  border: 2px solid #1d4ed8; background: #f8fafc;
}
.sub-agent-name { font-size: 11.5px; font-weight: 800; color: #0f172a; margin-top: 4px; }
.msg-row {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  margin: 14px 0;
  scroll-margin-bottom: 140px;
}
.msg-row.user { justify-content: flex-end; }
.avatar-ring {
  width: 56px; height: 56px; flex: 0 0 56px; border-radius: 50%;
  background: #ffffff; border: 2.5px solid #2563eb; overflow: hidden;
  box-shadow: 0 6px 14px rgba(37, 99, 235, 0.2);
}
.avatar-ring img { width: 100%; height: 100%; object-fit: cover; object-position: top center; }
.cloud-msg {
  max-width: 86%; background: #ffffff; color: #0f172a;
  border: 1.5px solid #93c5fd; border-radius: 22px 22px 22px 6px;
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
  width: 48px; height: 48px; border-radius: 50%;
  background: #ffffff; border: 2px solid #dc2626;
  overflow: hidden; margin-top: 2px;
  box-shadow: 0 4px 10px rgba(220, 38, 38, 0.2);
}
.input-avatar img { width: 100%; height: 100%; object-fit: cover; object-position: top center; }
#chat-bottom { height: 12px; scroll-margin-bottom: 120px; }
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
            name = base if s_idx < 5 else f"{base} ({cls[:2]}-{s_idx + 1})"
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


DEFAULT_DB = {
    "school": "Sultan-ul-Uloom High School, Syed Ali Chabutra, Hyderabad",
    "school_coords": {"lat": 17.3765, "lng": 78.4585},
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
    "library": build_full_library(),
    "report_cards": build_report_cards(),
    "transport": {
        "Bus 1": {
            "route": "School (Syed Ali Chabutra) -> Mehdipatnam -> Tolichowki -> Bandlaguda X Roads",
            "driver_name": "Mr. Mohammed Rafiq",
            "driver_phone": "+91 98480 30101",
            "incharge_name": "Mrs. Shabana Kausar",
            "incharge_phone": "+91 98480 20104",
            "stops": [
                {"place": "Sultan-ul-Uloom School (Start)", "time": "3:15 PM", "lat": 17.3765, "lng": 78.4585, "students_dropped": []},
                {"place": "Mehdipatnam X Roads", "time": "3:30 PM", "lat": 17.3959, "lng": 78.4312, "students_dropped": ["Mariam Fatima (Class 7-A)", "Omar Farooq (Class 4-A)"]},
                {"place": "Tolichowki", "time": "3:42 PM", "lat": 17.3984, "lng": 78.4126, "students_dropped": ["Farhan Ahmed (Class 9-A)", "Sara Mirza (Class 10-A)"]},
                {"place": "Hashamabad", "time": "3:58 PM", "lat": 17.3398, "lng": 78.4748, "students_dropped": ["Zaid Hussain (Class 6-B)", "Bilal Qureshi (Class 5-B)"]},
                {"place": "Bandlaguda X Roads (End)", "time": "4:12 PM", "lat": 17.3195, "lng": 78.4867, "students_dropped": ["Ayaan Khan (UKG-A)", "Hina Begum (Class 3-B)"]},
            ],
        },
        "Bus 2": {
            "route": "School (Syed Ali Chabutra) -> Bahadurpura -> Chandrayangutta -> Barkas",
            "driver_name": "Mr. Abdul Kareem",
            "driver_phone": "+91 98480 30102",
            "incharge_name": "Ms. Asma Siddiqua",
            "incharge_phone": "+91 98480 20108",
            "stops": [
                {"place": "Sultan-ul-Uloom School (Start)", "time": "3:15 PM", "lat": 17.3765, "lng": 78.4585, "students_dropped": []},
                {"place": "Bahadurpura", "time": "3:28 PM", "lat": 17.3616, "lng": 78.4557, "students_dropped": ["Danish Ali (Class 8-A)", "Bushra Khan (Class 2-A)"]},
                {"place": "Chandrayangutta", "time": "3:45 PM", "lat": 17.3217, "lng": 78.4789, "students_dropped": ["Ayesha Fatima (Class 10-A)", "Rehan Siddiqui (Class 7-B)"]},
                {"place": "Barkas (End)", "time": "3:58 PM", "lat": 17.3168, "lng": 78.4998, "students_dropped": ["Zoya Siddiqui (Nursery-A)", "Tariq Mahmood (Class 4-B)"]},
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
        f"{bus_name} Details:",
        f"• Route: {bus_info['route']}",
        f"• Driver: {bus_info['driver_name']} ({bus_info['driver_phone']})",
        f"• Incharge Teacher: {bus_info['incharge_name']} ({bus_info['incharge_phone']})",
        "• Stops & Drop-off Details (School se Start):",
    ]
    for stp in bus_info["stops"]:
        dropped = ", ".join(stp["students_dropped"]) if stp["students_dropped"] else "No drop-off (Boarding/Start)"
        lines.append(f"  - {stp['place']} ({stp['time']}) -> Dropped: {dropped}")
    lines.append(f"• Google Maps Route: {build_gmaps_url(bus_info)}")
    return "\n".join(lines)


@st.cache_data
def load_knowledge():
    merged = dict(DEFAULT_DB)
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
            elif v:
                merged[k] = v
    return merged


AGENT_ASSETS = {
    "Management Agent": ["management_agent.png.png", "management_agent.png", "assets/management_agent.png"],
    "Admission Agent": ["admission_agent.png.png", "admission_agent.png", "management_agent.png.png"],
    "Library Agent": ["library_agent.png.png", "library_agent.png", "management_agent.png.png"],
    "Academic Agent": ["academic_agent.png.png", "academic_agent.png", "management_agent.png.png"],
    "Transport Agent": ["transport_agent.png.png", "transport_agent.png", "management_agent.png.png"],
    "Principal / Staff Agent": ["principal_agent.png.png", "staff_agent.png.png", "management_agent.png.png"],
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


def extract_class_label(q: str):
    if "nursery" in q or "nusrsery" in q:
        return "Nursery"
    if "ukg" in q:
        return "UKG"
    if "lkg" in q:
        return "LKG"
    m = re.search(r"\b(?:class\s*)?(10|[1-9])(?:st|nd|rd|th)?\b", q)
    if m:
        return f"Class {m.group(1)}"
    return None


def extract_subject_label(q: str):
    if any(w in q for w in ["english", "reader", "grammar"]):
        return "English"
    if any(w in q for w in ["math", "maths", "mathematics"]):
        return "Maths"
    if any(w in q for w in ["science", "physics", "chemistry", "biology"]):
        return "Science"
    if any(w in q for w in ["social", "sst", "history", "civics", "geography"]):
        return "Social"
    if "urdu" in q:
        return "Urdu"
    return None


def format_student_report(st_rec: dict) -> str:
    subj_lines = [
        f"  - {sub}: FA1={sc['FA1']}/25, FA2={sc['FA2']}/25, FA3={sc['FA3']}/25, SA1={sc['SA1']}/100 => {sc['total']}/{sc['max']}"
        for sub, sc in st_rec["subjects"].items()
    ]
    short_note = (
        f"Shortfall: {st_rec['attendance_shortfall_pct']}% (Required for Final Exam: {st_rec['required_final_att_pct']}%)"
        if st_rec["attendance_shortfall_pct"] > 0
        else f"Eligible for Final Exam (Required: {st_rec['required_final_att_pct']}%)"
    )
    return (
        f"Roll {st_rec['roll']} — {st_rec['name']} ({st_rec['class']})\n"
        f"Total Marks: {st_rec['total_obtained']}/{st_rec['total_max']} ({st_rec['percentage']}%)\n"
        f"Attendance: {st_rec['attendance_pct']}% | {st_rec['attendance_status']} | {short_note}\n"
        + "\n".join(subj_lines)
    )


if "fee_ledger" not in st.session_state:
    st.session_state.fee_ledger = {
        "ayesha fatima": {"name": "Ayesha Fatima", "class": "Class 10-A", "yearly_fee": 36000, "payments": [("2026-04-08", 12000), ("2026-08-09", 12000)], "next_due_date": "2027-01-10"},
        "bilal qureshi": {"name": "Bilal Qureshi", "class": "Class 10-A", "yearly_fee": 36000, "payments": [("2026-04-10", 9000)], "next_due_date": "2027-01-10"},
        "zoya": {"name": "Zoya", "class": "Nursery", "yearly_fee": 14400, "payments": [("2026-04-06", 7200), ("2026-09-07", 3600)], "next_due_date": "2027-01-10"},
    }

if "leave_requests" not in st.session_state:
    st.session_state.leave_requests = [
        {"id": "LV-101", "student": "Ayaan (UKG-A)", "type": "Half-Day", "date": "2026-12-29", "reason": "Doctor appointment", "status": "Pending"}
    ]

if "scroll_nonce" not in st.session_state:
    st.session_state.scroll_nonce = 0


def route_query(query: str, db: dict):
    q = (query or "").strip().lower()
    if not q:
        return "Management Agent", WELCOME_GREETING

    # Transport / Bus routing (checked first so it never falls back to Management Agent)
    transport_map = db.get("transport", DEFAULT_DB["transport"])
    if any(k in q for k in ["transport", "bus", "route", "drop", "driver", "incharge", "map", "stop", "pickup"]):
        if "bus 2" in q or "bus2" in q:
            return "Transport Agent", format_bus_details("Bus 2", transport_map["Bus 2"])
        if "bus 1" in q or "bus1" in q:
            return "Transport Agent", format_bus_details("Bus 1", transport_map["Bus 1"])
        all_buses = [format_bus_details(b_name, b_info) for b_name, b_info in transport_map.items()]
        return "Transport Agent", "\n\n".join(all_buses)

    rc_map = db.get("report_cards", DEFAULT_DB["report_cards"])
    cls_label = extract_class_label(q)

    for cls_name, students in rc_map.items():
        for st_rec in students:
            base_n = st_rec["name"].split(" (")[0].lower()
            if base_n in q and any(w in q for w in ["report", "card", "marks", "fa1", "fa2", "fa3", "sa1", "attendance", "exam"]):
                return "Academic Agent", format_student_report(st_rec)

    if any(w in q for w in ["report card", "fa1", "fa2", "fa3", "sa1", "attendance", "final exam", "marks"]):
        target_cls = cls_label or "Class 10"
        students = rc_map.get(target_cls, [])
        lines = [
            f"• Roll {s['roll']} {s['name']}: {s['total_obtained']}/{s['total_max']} ({s['percentage']}%) | Att: {s['attendance_pct']}% (Req: {s['required_final_att_pct']}%, {s['attendance_status']})"
            for s in students
        ]
        return "Academic Agent", f"{target_cls} FA1, FA2, FA3 & SA1 Report Cards (10 Students):\n" + "\n".join(lines)

    library_items = db.get("library", DEFAULT_DB["library"])
    if any(k in q for k in ["library", "book", "books", "reader", "rack", "row", "col", "issue"]):
        subj = extract_subject_label(q)
        matched = library_items
        if cls_label:
            matched = [b for b in matched if b.get("class", "").lower() == cls_label.lower()]
        if subj:
            matched = [b for b in matched if b.get("subject", "").lower() == subj.lower()]
        if not matched:
            return "Library Agent", f"{cls_label or 'Is class'} ke liye {subj or 'book'} stock mein nahi hai."
        out = [
            f"{b['title']} [{b['class']} | {b['subject']}] — {b['rack']}-{b['row']}-{b['col']} | Stock: {b['available']}/{b['total']}"
            for b in matched[:8]
        ]
        return "Library Agent", "\n".join(out)

    fees_table = db.get("fees_table", DEFAULT_DB["fees_table"])
    if any(k in q for k in ["fee", "fees", "due", "discount"]):
        c = cls_label or "Class 10"
        info = fees_table[c]
        table_md = (
            "| Class | Monthly Fee | Yearly Fee | 10% One-Time Off |\n"
            "| :--- | :---: | :---: | :---: |\n"
            f"| {c} | Rs.{info['monthly']} | Rs.{info['yearly']} | Rs.{info['one_time_10pct_off']} |"
        )
        return "Admission Agent", f"Due Date: Har mahine ki 10th tarikh\n\n{table_md}"

    if "principal" in q:
        p = db["principal"]
        return "Principal / Staff Agent", f"Name: {p['name']}\nQualification: {p['qualification']}\nEmail: {p['email']}\nContact: {p['contact']}"

    if any(g in q for g in ["hi", "hello", "salam", "assalamu", "hey"]):
        return "Management Agent", WELCOME_GREETING

    return "Management Agent", WELCOME_GREETING


db = load_knowledge()
if "messages" not in st.session_state:
    st.session_state.messages = [{"agent": "Management Agent", "text": WELCOME_GREETING}]

logo_uri = img_to_uri(["supssac.png", "assets/supssac.png", "school_logo.png"]) or fallback_logo_uri()
latest = st.session_state.messages[-1]
active_agent = latest["agent"] if latest["agent"] != "You" else "Management Agent"
desk_uri = img_to_uri(AGENT_ASSETS.get(active_agent, ["management_agent.png.png"])) or fallback_logo_uri()
safe_speech = json.dumps(latest["text"][:260])

# Fixed / Sticky Header + Agent Desk + Sub-Agents
st.markdown('<div class="sticky-top-wrap">', unsafe_allow_html=True)
st.markdown(
    f'<div class="hero-card"><div class="hero-left"><img class="hero-logo" src="{logo_uri}" alt="Logo" /><div><div class="hero-title">Sultan-ul-Uloom High School</div><div class="hero-sub">{html.escape(db["school"])}</div></div></div><div class="hero-pill">130 Student Report Cards Ready</div></div>',
    unsafe_allow_html=True,
)

components.html(
    f"""
<div style="font-family:system-ui,-apple-system,sans-serif;background:linear-gradient(135deg,#1e3a8a 0%,#0f172a 100%);color:#fff;border-radius:16px;padding:10px 16px;display:flex;align-items:center;gap:14px;">
  <img id="desk-img" src="{desk_uri}" style="width:62px;height:62px;border-radius:14px;background:#fff;padding:3px;object-fit:contain;" />
  <div style="flex:1;">
    <div style="font-size:17px;font-weight:800;">{html.escape(active_agent)}</div>
    <div style="margin-top:5px;display:flex;gap:8px;align-items:center;">
      <span id="st-badge" style="font-size:11.5px;padding:3px 10px;border-radius:999px;background:#1d4ed8;color:#fff;font-weight:600;">Idle</span>
      <button onclick="speakNow()" style="font-size:11.5px;padding:4px 12px;border:none;border-radius:8px;background:#22c55e;color:#052e16;font-weight:700;cursor:pointer;">Speak Response</button>
    </div>
  </div>
</div>
<script>
const badge = document.getElementById("st-badge");
const txt = {safe_speech};
function speakNow() {{
  if (!("speechSynthesis" in window)) return;
  window.speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(txt);
  u.onstart = () => {{ badge.textContent = "Speaking..."; }};
  u.onend = u.onerror = () => {{ badge.textContent = "Idle"; }};
  window.speechSynthesis.speak(u);
}}
</script>
""",
    height=96,
)

sub_agents = [
    ("Admission", "Admission Agent", "Class 10 fee"),
    ("Library", "Library Agent", "Class 6 english reader"),
    ("Academic", "Academic Agent", "Class 10 report card"),
    ("Transport", "Transport Agent", "Bus 1 route"),
    ("Principal", "Principal / Staff Agent", "Principal"),
]
cols = st.columns(len(sub_agents))
for col, (short_label, agent_key, q_text) in zip(cols, sub_agents):
    a_uri = img_to_uri(AGENT_ASSETS.get(agent_key, ["management_agent.png.png"])) or fallback_logo_uri()
    with col:
        st.markdown(f'<div class="sub-agent-card"><img src="{a_uri}" /><div class="sub-agent-name">{short_label}</div></div>', unsafe_allow_html=True)
        if st.button(f"Ask {short_label}", key=f"sub_{short_label}", use_container_width=True):
            st.session_state.messages.append({"agent": "You", "text": q_text})
            ag, rep = route_query(q_text, db)
            st.session_state.messages.append({"agent": ag, "text": rep})
            st.session_state.scroll_nonce += 1
            st.rerun()
st.markdown("</div>", unsafe_allow_html=True)

# Chat messages
for msg in st.session_state.messages:
    agent = msg["agent"]
    if agent == "You":
        st.markdown(f'<div class="msg-row user"><div class="user-msg">{html.escape(msg["text"])}</div></div>', unsafe_allow_html=True)
    else:
        uri = img_to_uri(AGENT_ASSETS.get(agent, ["management_agent.png.png"])) or fallback_logo_uri()
        if "| Class |" in msg["text"]:
            st.markdown(f'<div class="msg-row"><div class="avatar-ring"><img src="{uri}" /></div><div class="cloud-msg"><div class="cloud-agent">{html.escape(agent)}</div></div></div>', unsafe_allow_html=True)
            st.markdown(msg["text"])
        else:
            st.markdown(f'<div class="msg-row"><div class="avatar-ring"><img src="{uri}" /></div><div class="cloud-msg"><div class="cloud-agent">{html.escape(agent)}</div><div class="cloud-body">{html.escape(msg["text"])}</div></div></div>', unsafe_allow_html=True)

st.markdown('<div id="chat-bottom"></div>', unsafe_allow_html=True)

# Transport Route Map + Drop-off Log
with st.expander("Transport Route Map, Driver/Incharge & Student Drop-off Log", expanded=False):
    bus_names = list(db["transport"].keys())
    sel_bus = st.selectbox("Select Bus", bus_names)
    b_info = db["transport"][sel_bus]
    gmaps_url = build_gmaps_url(b_info)
    st.markdown(
        f"**Route:** {b_info['route']}  \n"
        f"**Driver:** {b_info['driver_name']} (`{b_info['driver_phone']}`)  \n"
        f"**Incharge Teacher:** {b_info['incharge_name']} (`{b_info['incharge_phone']}`)  \n"
        f"[Open Full Route in Google Maps]({gmaps_url})"
    )
    stop_rows = [
        {
            "Stop / Place": s["place"],
            "Time": s["time"],
            "Students Dropped Here": ", ".join(s["students_dropped"]) if s["students_dropped"] else "Start / Boarding",
        }
        for s in b_info["stops"]
    ]
    st.dataframe(stop_rows, use_container_width=True, hide_index=True)

    stops_json = json.dumps(b_info["stops"])
    components.html(
        f"""
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<div id="bus-map" style="height:310px;width:100%;border-radius:14px;border:1px solid #cbd5e1;"></div>
<script>
const stops = {stops_json};
const map = L.map("bus-map").setView([stops[0].lat, stops[0].lng], 12);
L.tileLayer("https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png", {{
  maxZoom: 19,
  attribution: "&copy; OpenStreetMap"
}}).addTo(map);
const latlngs = stops.map(s => [s.lat, s.lng]);
L.polyline(latlngs, {{ color: "#1d4ed8", weight: 5 }}).addTo(map);
stops.forEach((s, idx) => {{
  const dropped = s.students_dropped.length ? s.students_dropped.join(", ") : "School Start";
  L.marker([s.lat, s.lng]).addTo(map).bindPopup(`<b>${{idx+1}}. ${{s.place}}</b><br/>Time: ${{s.time}}<br/>Dropped: ${{dropped}}`);
}});
map.fitBounds(L.latLngBounds(latlngs).pad(0.15));
</script>
""",
        height=330,
    )

# Class-wise FA1, FA2, FA3 & SA1 Report Cards + Attendance
with st.expander("Class-wise FA1, FA2, FA3 & SA1 Report Cards + Attendance (10 Students / Class)", expanded=False):
    rc_classes = list(db["report_cards"].keys())
    sel_cls = st.selectbox("Select Class", rc_classes, index=len(rc_classes) - 1)
    rows = []
    for s in db["report_cards"][sel_cls]:
        sub_summary = " | ".join([f"{k}: {v['total']}/175" for k, v in s["subjects"].items()])
        rows.append({
            "Roll": s["roll"],
            "Student Name": s["name"],
            "Subjects (FA1+FA2+FA3+SA1)": sub_summary,
            "Total Marks": f"{s['total_obtained']}/{s['total_max']}",
            "Percentage": f"{s['percentage']}%",
            "Attendance %": f"{s['attendance_pct']}%",
            "Final Exam Req %": f"{s['required_final_att_pct']}%",
            "Shortfall %": f"{s['attendance_shortfall_pct']}%",
            "Status": s["attendance_status"],
        })
    st.dataframe(rows, use_container_width=True, hide_index=True)

# Parent Fee Ledger & Leave Approval Desk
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
        dates_str = ", ".join([f"{dt}: Rs.{amt}" for dt, amt in rec["payments"]])
        st.markdown(
            f"| Student | Class | Paid Dates & Amounts | Total Paid | Balance Due | Next Due Date |\n"
            f"| :--- | :--- | :--- | :---: | :---: | :---: |\n"
            f"| {rec['name']} | {rec['class']} | {dates_str} | Rs.{paid_total} | Rs.{balance_due} | {rec['next_due_date']} |"
        )
    with tab_leave:
        with st.form("leave_req_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            lv_student = c1.text_input("Student Name & Class", placeholder="e.g. Hina (3-B)")
            lv_type = c2.selectbox("Leave Type", ["Half-Day", "Full-Day Leave", "Absence"])
            lv_date = c3.text_input("Date", value="2026-12-29")
            lv_reason = st.text_input("Reason", placeholder="e.g. Fever / Family emergency")
            lv_submit = st.form_submit_button("Submit Leave Request")
        if lv_submit and lv_student.strip():
            st.session_state.leave_requests.append({
                "id": f"LV-{101 + len(st.session_state.leave_requests)}",
                "student": lv_student.strip(),
                "type": lv_type,
                "date": lv_date.strip() or "2026-12-29",
                "reason": lv_reason.strip() or "Not specified",
                "status": "Pending",
            })
            st.rerun()
        for idx, req in enumerate(st.session_state.leave_requests):
            rc1, rc2, rc3 = st.columns([6, 2, 2])
            rc1.write(f"**{req['id']}** — {req['student']} | {req['type']} ({req['date']}) | {req['reason']} | Status: **{req['status']}**")
            if rc2.button("Approve", key=f"app_{idx}"):
                st.session_state.leave_requests[idx]["status"] = "Approved"
                st.rerun()
            if rc3.button("Reject", key=f"rej_{idx}"):
                st.session_state.leave_requests[idx]["status"] = "Rejected"
                st.rerun()

# Chat Input + Clear Chat Button
with st.form("chat_form", clear_on_submit=True):
    in_col, av_col, btn_col, clr_col = st.columns([7, 0.9, 1.3, 1.5])
    user_query = in_col.text_input("Question", value="", placeholder="Apna sawal likhein...", label_visibility="collapsed")
    av_col.markdown(f'<div class="input-avatar"><img src="{desk_uri}" /></div>', unsafe_allow_html=True)
    submitted = btn_col.form_submit_button("Send", use_container_width=True)
    clear_clicked = clr_col.form_submit_button("Clear Chat", use_container_width=True)

if clear_clicked:
    st.session_state.messages = [{"agent": "Management Agent", "text": WELCOME_GREETING}]
    st.session_state.scroll_nonce += 1
    st.rerun()

if submitted and user_query.strip():
    st.session_state.messages.append({"agent": "You", "text": user_query.strip()})
    ag, rep = route_query(user_query.strip(), db)
    st.session_state.messages.append({"agent": ag, "text": rep})
    st.session_state.scroll_nonce += 1
    st.rerun()

# Auto-scroll to latest answer after each turn
components.html(
    f"""
<script>
(function() {{
  const nonce = {st.session_state.scroll_nonce};
  function scrollToBottom() {{
    try {{
      const doc = window.parent.document;
      const anchor = doc.getElementById("chat-bottom");
      if (anchor) {{
        anchor.scrollIntoView({{ behavior: "smooth", block: "end" }});
      }}
    }} catch (e) {{}}
  }}
  setTimeout(scrollToBottom, 120);
  setTimeout(scrollToBottom, 350);
}})();
</script>
""",
    height=0,
)
