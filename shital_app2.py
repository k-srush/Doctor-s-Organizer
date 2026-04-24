import streamlit as st
from datetime import date, datetime
import json, os

st.set_page_config(
    page_title="Dr. Shital's Organizer",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;500;600&family=Nunito+Sans:wght@300;400;600&display=swap');

*, html, body, [class*="css"] { font-family: 'Nunito Sans', sans-serif; color: #6b7fa3; }
.stApp { background: #f7f5f2; color: #6b7fa3; }
header[data-testid="stHeader"] { display: none; }
section[data-testid="stSidebar"] { display: none; }

h1,h2,h3,h4 { font-family: 'Nunito', sans-serif !important; color: #6b7fa3 !important; font-weight: 600 !important; }
p, span, label, div, li, td, th, caption { color: #6b7fa3 !important; }

.stButton > button {
    background: #e8e4de !important; color: #6b7fa3 !important;
    border: 1px solid #d5d0c9 !important; border-radius: 10px !important;
    font-family: 'Nunito Sans', sans-serif !important; font-weight: 600 !important;
    font-size: 16px !important; padding: 12px 20px !important;
    width: 100% !important; transition: background 0.2s !important;
}
.stButton > button:hover { background: #ddd8d0 !important; }

div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea,
div[data-testid="stSelectbox"] div {
    background: #f0ede8 !important; border: 1px solid #ddd9d3 !important;
    border-radius: 10px !important; color: #6b7fa3 !important;
    font-family: 'Nunito Sans', sans-serif !important; font-size: 15px !important;
}

.stTabs [data-baseweb="tab-list"] {
    background: #edeae5 !important; border-radius: 10px !important;
    padding: 4px !important; gap: 2px !important; border: 1px solid #ddd9d3 !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important; color: #6b7fa3 !important;
    border-radius: 7px !important; font-size: 13px !important;
}
.stTabs [aria-selected="true"] {
    background: #f7f5f2 !important; color: #5a6e96 !important;
    font-weight: 600 !important; box-shadow: 0 1px 3px rgba(0,0,0,0.08) !important;
}

.stExpander { background: #f0ede8 !important; border: 1px solid #ddd9d3 !important; border-radius: 10px !important; }
.stExpander * { color: #6b7fa3 !important; }

.xp-bar-wrap { background: #e2ddd7; border-radius: 999px; height: 8px; width: 100%; margin: 6px 0 10px 0; }
.xp-bar-fill { background: #b5c9a8; border-radius: 999px; height: 8px; }

hr { border-color: #ddd9d3 !important; }
.stSuccess { background: #eaf3e8 !important; border: none !important; color: #6b7fa3 !important; border-radius: 8px !important; }
.stInfo    { background: #e8edf5 !important; border: none !important; color: #6b7fa3 !important; border-radius: 8px !important; }
.stWarning { background: #f5f0e8 !important; border: none !important; color: #6b7fa3 !important; border-radius: 8px !important; }

div[data-testid="metric-container"] { background: #f0ede8; border: 1px solid #ddd9d3; border-radius: 10px; padding: 12px 16px; }
</style>
""", unsafe_allow_html=True)

# ── Data ──────────────────────────────────────────────────────────────────────
DATA_FILE = "shital_data.json"

def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return {
        "xp": 0, "streak": 0, "last_active": "",
        "job": {"daily_logs": []},
        "food": {"meal_plan": {}, "grocery": [], "daily_logs": []},
        "workout": {"weekly_plan": {}, "daily_logs": []},
        "studies": {"subjects": [], "daily_logs": []},
        "entertainment": {"movies": [], "dance": [], "music": [], "other": []},
        "mental": {"blog": [], "sleep": [], "social": [], "outings": []},
        "misc": {"calendar": [], "notes": ""},
    }

def save(d):
    with open(DATA_FILE, "w") as f:
        json.dump(d, f, indent=2, default=str)

if "d" not in st.session_state:
    st.session_state.d = load()
if "overwhelmed" not in st.session_state:
    st.session_state.overwhelmed = False

D = st.session_state.d

def add_xp(pts):
    D["xp"] = D.get("xp", 0) + pts
    save(D)

today_str = date.today().isoformat()

# ── Streak ────────────────────────────────────────────────────────────────────
if D.get("last_active") == today_str:
    pass
elif D.get("last_active") == str(date.fromordinal(date.today().toordinal() - 1)):
    D["streak"] = D.get("streak", 0) + 1
    D["last_active"] = today_str
    save(D)
else:
    D["streak"] = 1
    D["last_active"] = today_str
    save(D)

# ── Overwhelmed ───────────────────────────────────────────────────────────────
if st.session_state.overwhelmed:
    st.markdown("## 🌿 Take a breath, Doctor.")
    st.markdown("You've been taking care of others all day. Take a moment for yourself.")
    st.info("💡 Try: 4 counts in · 4 hold · 4 out · 4 hold")
    if st.button("✓ I'm okay now"):
        st.session_state.overwhelmed = False
        st.rerun()
    st.stop()

# ── Top navigation ────────────────────────────────────────────────────────────
st.markdown("### 🌿 Dr. Shital's Organizer")
st.markdown(f"*{date.today().strftime('%A, %B %d %Y')}*")

xp   = D.get("xp", 0)
lvl  = xp // 100 + 1
prog = xp % 100

c1, c2, c3 = st.columns(3)
c1.markdown(f"🔥 **{D.get('streak',1)}** days")
c2.markdown(f"⭐ **Lvl {lvl}**")
c3.markdown(f"✨ **{xp} XP**")
st.markdown(f'<div class="xp-bar-wrap"><div class="xp-bar-fill" style="width:{prog}%"></div></div>', unsafe_allow_html=True)

page = st.selectbox("", [
    "🏠 Dashboard", "💼 Job", "🥗 Food Health", "💪 Workout",
    "📚 Studies", "🎬 Entertainment", "🧠 Mental Health", "📅 Misc & Calendar",
], label_visibility="collapsed")

if st.button("😮‍💨 I'm overwhelmed"):
    st.session_state.overwhelmed = True
    st.rerun()

st.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════════
# PAGES
# ═══════════════════════════════════════════════════════════════════════════════

if page == "🏠 Dashboard":
    st.markdown("# Good day, Doctor 🌿")
    st.markdown("---")
    today_job   = [l for l in D["job"]["daily_logs"] if l.get("date") == today_str]
    today_food  = [l for l in D["food"]["daily_logs"] if l.get("date") == today_str]
    today_wo    = [l for l in D["workout"]["daily_logs"] if l.get("date") == today_str]
    today_blog  = [l for l in D["mental"]["blog"] if l.get("date") == today_str]
    today_study = [l for l in D["studies"]["daily_logs"] if l.get("date") == today_str]
    total_mins  = sum(l.get("minutes", 0) for l in today_study)
    st.markdown("### Today at a glance")
    st.markdown(f"**💼 Job** — {f'{len(today_job)} log(s)' if today_job else 'Nothing logged yet'}")
    st.markdown(f"**🥗 Food** — {f'{len(today_food)} meal(s)' if today_food else 'Nothing logged yet'}")
    st.markdown(f"**💪 Workout** — {f'{len(today_wo)} session(s)' if today_wo else 'Rest day or not logged'}")
    st.markdown(f"**📚 Study** — {f'{total_mins} minutes' if total_mins else 'Nothing logged yet'}")
    st.markdown(f"**🧠 Journal** — {'Written ✓' if today_blog else 'No entry yet'}")
    st.markdown("---")
    st.info("✨ No guilt here — missed days are okay. You're doing great, Doctor!")

elif page == "💼 Job":
    st.markdown("# 💼 Job")
    st.markdown("---")
    tab1, tab2 = st.tabs(["📋 Log Today", "📖 Past Logs"])
    with tab1:
        job_date     = st.date_input("Date", value=date.today(), key="job_date")
        job_location = st.text_input("Where was the job today?", placeholder="e.g. City Hospital, OPD...")
        job_day      = st.text_area("How was today's job day?", placeholder="e.g. Busy but rewarding...")
        job_patients = st.number_input("How many patients today?", min_value=0, max_value=500, step=1)
        job_type     = st.text_area("What kind of patients?", placeholder="e.g. Fever, post-op, emergency...")
        if st.button("✓ Log Work Day"):
            if job_day.strip():
                D["job"]["daily_logs"].append({
                    "date": str(job_date), "location": job_location,
                    "day": job_day, "patients": int(job_patients), "type": job_type
                })
                save(D); add_xp(10); st.success("Logged! +10 XP 💼"); st.rerun()
    with tab2:
        logs = D["job"]["daily_logs"]
        if not logs:
            st.caption("No logs yet.")
        for l in reversed(logs):
            with st.expander(f"💼 {l['date']} · {l.get('location','')}"):
                st.markdown(f"👥 **Patients:** {l.get('patients',0)}")
                st.markdown(f"🏥 **Type:** {l.get('type','')}")
                st.markdown(f"💭 *{l.get('day','')}*")

elif page == "🥗 Food Health":
    st.markdown("# 🥗 Food Health")
    st.markdown("---")
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Meal Plan", "🛒 Grocery", "🍽️ Log", "📖 Past"])
    with tab1:
        days  = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
        meals = ["Breakfast","Lunch","Dinner","Snack"]
        plan  = D["food"].setdefault("meal_plan", {})
        for day in days:
            with st.expander(f"📅 {day}"):
                day_plan = plan.setdefault(day, {})
                for meal in meals:
                    val = st.text_input(meal, value=day_plan.get(meal,""), key=f"mp_{day}_{meal}")
                    day_plan[meal] = val
        if st.button("💾 Save Meal Plan"):
            save(D); add_xp(5); st.success("Saved! +5 XP")
    with tab2:
        grocery  = D["food"].setdefault("grocery", [])
        new_item = st.text_input("Add item", placeholder="e.g. Spinach, 200g")
        category = st.selectbox("Category", ["🥦 Veggies","🍎 Fruits","🥛 Dairy","🌾 Grains","🥩 Protein","🧂 Other"])
        if st.button("＋ Add to list"):
            if new_item.strip():
                grocery.append({"item": new_item.strip(), "cat": category, "done": False})
                save(D); st.rerun()
        for i, g in enumerate(grocery):
            c1, c2 = st.columns([0.85, 0.15])
            with c1:
                checked = st.checkbox(f"{g['cat']} {g['item']}", key=f"groc_{i}", value=g["done"])
                if checked != g["done"]:
                    grocery[i]["done"] = checked; save(D); st.rerun()
            with c2:
                if st.button("🗑", key=f"groc_del_{i}"):
                    grocery.pop(i); save(D); st.rerun()
    with tab3:
        log_date  = st.date_input("Date", value=date.today(), key="food_log_date")
        meal_name = st.selectbox("Meal", ["Breakfast","Lunch","Dinner","Snack","Other"])
        what_ate  = st.text_area("What did you eat?")
        how_made  = st.text_area("How was it made?")
        how_felt  = st.text_area("How did you feel?")
        if st.button("✓ Log Meal"):
            if what_ate.strip():
                D["food"]["daily_logs"].append({
                    "date": str(log_date), "meal": meal_name,
                    "ate": what_ate, "made": how_made, "felt": how_felt,
                    "logged_at": datetime.now().strftime("%H:%M")
                })
                save(D); add_xp(10); st.success("Logged! +10 XP 🌿"); st.rerun()
    with tab4:
        logs = D["food"]["daily_logs"]
        if not logs:
            st.caption("No logs yet.")
        for d_str in sorted(set(l["date"] for l in logs), reverse=True):
            with st.expander(f"📅 {d_str}"):
                for l in [x for x in logs if x["date"] == d_str]:
                    st.markdown(f"**{l['meal']}** · {l.get('logged_at','')}")
                    st.markdown(f"🍽️ {l['ate']}")
                    if l.get("made"): st.markdown(f"👩‍🍳 {l['made']}")
                    if l.get("felt"): st.markdown(f"💭 *{l['felt']}*")
                    st.markdown("---")

elif page == "💪 Workout":
    st.markdown("# 💪 Workout")
    st.markdown("---")
    tab1, tab2, tab3 = st.tabs(["📋 Plan", "🏋️ Log", "📖 Past"])
    with tab1:
        days    = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
        wo_plan = D["workout"].setdefault("weekly_plan", {})
        for day in days:
            with st.expander(f"📅 {day}"):
                val = st.text_area("Plan", value=wo_plan.get(day,""), key=f"wo_{day}")
                wo_plan[day] = val
        if st.button("💾 Save Plan"):
            save(D); add_xp(5); st.success("Saved! +5 XP")
    with tab2:
        wo_date   = st.date_input("Date", value=date.today(), key="wo_date")
        exercises = st.text_area("What did you do?")
        duration  = st.number_input("Duration (minutes)", min_value=0, max_value=300, step=5)
        wo_felt   = st.text_area("How did you feel?")
        if st.button("✓ Log Workout"):
            if exercises.strip():
                D["workout"]["daily_logs"].append({
                    "date": str(wo_date), "exercises": exercises,
                    "duration": duration, "felt": wo_felt
                })
                save(D); add_xp(15); st.success("Logged! +15 XP 💪"); st.rerun()
    with tab3:
        logs = D["workout"]["daily_logs"]
        if not logs:
            st.caption("No sessions yet.")
        for l in reversed(logs):
            with st.expander(f"📅 {l['date']} · {l.get('duration',0)} min"):
                st.markdown(f"**{l['exercises']}**")
                if l.get("felt"): st.markdown(f"💭 *{l['felt']}*")

elif page == "📚 Studies":
    st.markdown("# 📚 Studies")
    st.markdown("---")
    tab1, tab2, tab3 = st.tabs(["📖 Subjects", "⏱️ Log", "📊 Past"])
    with tab1:
        subjects = D["studies"].setdefault("subjects", [])
        new_sub  = st.text_input("Add a subject", placeholder="e.g. Cardiology...")
        sub_tag  = st.selectbox("Tag", ["📘 Core","📗 Elective","📙 Extra","📕 Exam prep"])
        if st.button("＋ Add Subject"):
            if new_sub.strip() and new_sub.strip() not in [s["name"] for s in subjects]:
                subjects.append({"name": new_sub.strip(), "tag": sub_tag, "notes": ""})
                save(D); add_xp(5); st.success("Added! +5 XP"); st.rerun()
        if not subjects:
            st.caption("No subjects yet!")
        for i, sub in enumerate(subjects):
            with st.expander(f"{sub['tag']} {sub['name']}"):
                notes = st.text_area("Notes", value=sub.get("notes",""), key=f"sub_notes_{i}")
                subjects[i]["notes"] = notes
                if st.button("💾 Save", key=f"sub_save_{i}"):
                    save(D); st.success("Saved!")
                if st.button("🗑 Remove", key=f"sub_del_{i}"):
                    subjects.pop(i); save(D); st.rerun()
    with tab2:
        subjects = D["studies"].get("subjects", [])
        if not subjects:
            st.warning("Add subjects first!")
        else:
            study_date   = st.date_input("Date", value=date.today(), key="study_date")
            subject      = st.selectbox("Subject", [s["name"] for s in subjects])
            what_studied = st.text_area("What did you study?")
            study_mins   = st.number_input("How long? (minutes)", min_value=0, max_value=600, step=5)
            total_note   = st.text_input("Overall note for today?")
            if st.button("✓ Log Session"):
                if what_studied.strip():
                    D["studies"]["daily_logs"].append({
                        "date": str(study_date), "subject": subject,
                        "what": what_studied, "minutes": study_mins, "total_note": total_note
                    })
                    save(D); add_xp(10); st.success("Logged! +10 XP 📚"); st.rerun()
    with tab3:
        logs = D["studies"]["daily_logs"]
        if not logs:
            st.caption("No logs yet.")
        for d_str in sorted(set(l["date"] for l in logs), reverse=True):
            day_logs   = [l for l in logs if l["date"] == d_str]
            total_mins = sum(l.get("minutes",0) for l in day_logs)
            with st.expander(f"📅 {d_str} · {total_mins} min total"):
                for l in day_logs:
                    st.markdown(f"**{l['subject']}** · {l.get('minutes',0)} min")
                    st.markdown(f"📝 {l['what']}")
                    if l.get("total_note"): st.caption(f"Note: {l['total_note']}")
                    st.markdown("---")

elif page == "🎬 Entertainment":
    st.markdown("# 🎬 Entertainment")
    st.markdown("---")
    tab1, tab2, tab3, tab4 = st.tabs(["🎥 Movies", "💃 Dance", "🎵 Music", "🎉 Other"])
    with tab1:
        mv_title   = st.text_input("Title", placeholder="e.g. Interstellar")
        mv_type    = st.selectbox("Type", ["🎬 Movie","📺 Series"])
        mv_started = st.date_input("When did you start?", key="mv_start")
        mv_status  = st.selectbox("Status", ["Watching","Finished","Dropped","Wishlist"])
        mv_felt    = st.text_area("How did you feel about it?")
        if st.button("＋ Add"):
            if mv_title.strip():
                D["entertainment"]["movies"].append({
                    "title": mv_title, "type": mv_type, "started": str(mv_started),
                    "status": mv_status, "felt": mv_felt
                })
                save(D); add_xp(5); st.success("Added! +5 XP"); st.rerun()
        for m in reversed(D["entertainment"]["movies"]):
            with st.expander(f"{m['type']} {m['title']} · {m['status']}"):
                st.caption(f"Started: {m['started']}")
                if m.get("felt"): st.markdown(f"💭 *{m['felt']}*")
    with tab2:
        dance_song    = st.text_input("Song / Choreo")
        dance_started = st.date_input("Started learning", key="dance_start")
        dance_note    = st.text_area("Notes")
        dance_felt    = st.text_area("How did you feel?", key="dance_felt")
        dance_vid     = st.text_input("Video path/note")
        if st.button("＋ Log Dance"):
            if dance_song.strip():
                D["entertainment"]["dance"].append({
                    "song": dance_song, "started": str(dance_started),
                    "note": dance_note, "felt": dance_felt, "video": dance_vid
                })
                save(D); add_xp(10); st.success("Logged! +10 XP 💃"); st.rerun()
        for d in reversed(D["entertainment"]["dance"]):
            with st.expander(f"💃 {d['song']}"):
                if d.get("note"): st.markdown(d["note"])
                if d.get("felt"): st.markdown(f"💭 *{d['felt']}*")
    with tab3:
        music_date = st.date_input("Date", key="music_date")
        music_what = st.text_area("What did you listen to?")
        music_mins = st.number_input("For how long? (minutes)", min_value=0, max_value=600, step=5)
        music_felt = st.text_area("How did you feel?", key="music_felt")
        if st.button("＋ Log Music"):
            if music_what.strip():
                D["entertainment"]["music"].append({
                    "date": str(music_date), "what": music_what,
                    "minutes": music_mins, "felt": music_felt
                })
                save(D); add_xp(5); st.success("Logged! +5 XP 🎵"); st.rerun()
        for m in reversed(D["entertainment"]["music"]):
            with st.expander(f"🎵 {m['date']} · {m.get('minutes',0)} min"):
                st.markdown(m["what"])
                if m.get("felt"): st.markdown(f"💭 *{m['felt']}*")
    with tab4:
        fun_date    = st.date_input("Date", key="fun_date")
        fun_what    = st.text_input("What did you do?")
        fun_details = st.text_area("Tell me more")
        fun_felt    = st.text_area("How did it feel?", key="fun_felt")
        if st.button("＋ Add"):
            if fun_what.strip():
                D["entertainment"]["other"].append({
                    "date": str(fun_date), "what": fun_what,
                    "details": fun_details, "felt": fun_felt
                })
                save(D); add_xp(5); st.success("Added! +5 XP 🎉"); st.rerun()
        for a in reversed(D["entertainment"]["other"]):
            with st.expander(f"🎉 {a['what']} · {a['date']}"):
                if a.get("details"): st.markdown(a["details"])
                if a.get("felt"): st.markdown(f"💭 *{a['felt']}*")

elif page == "🧠 Mental Health":
    st.markdown("# 🧠 Mental Health")
    st.markdown("---")
    tab1, tab2, tab3, tab4 = st.tabs(["📓 Journal", "😴 Sleep", "🗣️ Social", "🌳 Outings"])
    with tab1:
        blog_date  = st.date_input("Date", value=date.today(), key="blog_date")
        blog_title = st.text_input("Title (optional)")
        blog_body  = st.text_area("How was your day?", height=200, placeholder="Write freely...")
        blog_mood  = st.select_slider("Mood today", options=["😞 Low","😕 Meh","😐 Okay","🙂 Good","😊 Great"])
        if st.button("✓ Save Journal"):
            if blog_body.strip():
                D["mental"]["blog"].append({
                    "date": str(blog_date), "title": blog_title,
                    "body": blog_body, "mood": blog_mood
                })
                save(D); add_xp(15); st.success("Saved! +15 XP 📓"); st.rerun()
        for e in reversed(D["mental"]["blog"]):
            with st.expander(f"📅 {e['date']} · {e.get('mood','')} {e.get('title','No title')}"):
                st.markdown(e["body"])
    with tab2:
        sleep_date = st.date_input("Night of", key="sleep_date")
        sleep_bed  = st.time_input("Bedtime")
        sleep_wake = st.time_input("Wake time")
        sleep_qual = st.select_slider("Quality", options=["😴 Terrible","😕 Poor","😐 Okay","🙂 Good","✨ Great"])
        sleep_note = st.text_area("Notes?")
        if st.button("✓ Log Sleep"):
            D["mental"]["sleep"].append({
                "date": str(sleep_date), "bed": str(sleep_bed),
                "wake": str(sleep_wake), "quality": sleep_qual, "note": sleep_note
            })
            save(D); add_xp(5); st.success("Logged! +5 XP 😴"); st.rerun()
        for s in reversed(D["mental"]["sleep"]):
            with st.expander(f"😴 {s['date']} · {s.get('quality','')}"):
                st.caption(f"Bed: {s['bed']} → Wake: {s['wake']}")
                if s.get("note"): st.markdown(s["note"])
    with tab3:
        soc_date   = st.date_input("Date", key="soc_date")
        soc_what   = st.text_area("What happened?")
        soc_energy = st.select_slider("Energy after?", options=["😩 Drained","😕 Tired","😐 Neutral","🙂 Okay","✨ Energised"])
        soc_note   = st.text_area("Notes?", key="soc_note")
        if st.button("✓ Log"):
            if soc_what.strip():
                D["mental"]["social"].append({
                    "date": str(soc_date), "what": soc_what,
                    "energy": soc_energy, "note": soc_note
                })
                save(D); add_xp(5); st.success("Logged! +5 XP"); st.rerun()
        for s in reversed(D["mental"]["social"]):
            with st.expander(f"🗣️ {s['date']} · {s.get('energy','')}"):
                st.markdown(s["what"])
                if s.get("note"): st.markdown(f"💭 *{s['note']}*")
    with tab4:
        out_date  = st.date_input("Date", key="out_date")
        out_where = st.text_input("Where / What?")
        out_who   = st.text_input("Who was there?")
        out_felt  = st.text_area("How did it feel?", key="out_felt")
        if st.button("✓ Log Outing"):
            if out_where.strip():
                D["mental"]["outings"].append({
                    "date": str(out_date), "where": out_where,
                    "who": out_who, "felt": out_felt
                })
                save(D); add_xp(10); st.success("Logged! +10 XP 🌳"); st.rerun()
        for o in reversed(D["mental"]["outings"]):
            with st.expander(f"🌳 {o['where']} · {o['date']}"):
                if o.get("who"): st.caption(f"With: {o['who']}")
                if o.get("felt"): st.markdown(f"💭 *{o['felt']}*")

elif page == "📅 Misc & Calendar":
    st.markdown("# 📅 Misc & Calendar")
    st.markdown("---")
    tab1, tab2 = st.tabs(["📅 Events", "📌 Notes"])
    with tab1:
        ev_date  = st.date_input("Date", key="ev_date")
        ev_title = st.text_input("Event title", placeholder="e.g. Hospital meeting...")
        ev_time  = st.time_input("Time", key="ev_time")
        ev_cat   = st.selectbox("Category", ["🏥 Medical","📚 Study","💼 Work","🎉 Social","💪 Fitness","🌀 Other"])
        ev_note  = st.text_input("Note")
        if st.button("＋ Add Event"):
            if ev_title.strip():
                D["misc"]["calendar"].append({
                    "date": str(ev_date), "time": str(ev_time),
                    "title": ev_title, "cat": ev_cat, "note": ev_note
                })
                save(D); add_xp(3); st.success("Added! +3 XP"); st.rerun()
        st.markdown("---")
        events   = sorted(D["misc"]["calendar"], key=lambda x: x["date"])
        upcoming = [e for e in events if e["date"] >= today_str]
        past     = [e for e in events if e["date"] < today_str]
        if not upcoming:
            st.caption("No upcoming events.")
        for e in upcoming:
            with st.expander(f"{e['cat']} {e['title']} · {e['date']}"):
                st.caption(f"Time: {e['time']}")
                if e.get("note"): st.markdown(e["note"])
                if st.button("🗑 Delete", key=f"ev_del_{e['date']}_{e['title']}"):
                    D["misc"]["calendar"].remove(e); save(D); st.rerun()
        if past:
            with st.expander(f"📁 Past events ({len(past)})"):
                for e in reversed(past):
                    st.markdown(f"**{e['cat']} {e['title']}** · {e['date']}")
    with tab2:
        notes = st.text_area("Write anything", value=D["misc"].get("notes",""), height=300)
        if st.button("💾 Save Notes"):
            D["misc"]["notes"] = notes
            save(D); st.success("Saved!")
