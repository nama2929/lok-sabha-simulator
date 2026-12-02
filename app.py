from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import json

import streamlit as st
from streamlit.components.v1 import declare_component
from activity import DEBATES, fetch_activity, transcript_excerpt

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Lok Sabha Simulator", page_icon="🏛️", layout="wide")
chamber = declare_component("lok_sabha_chamber", path=str(ROOT / "chamber"))
HOUSE = ("NDA", "Others", "INDIA")
# Selected placements from the November/December 2024 division-number circulars.
# Order follows the front benches from the sides of the dais toward the centre.
BENCHES = (
    ("Uttar_Pradesh-77", 1, 1, "Narendra Modi"),
    ("Uttar_Pradesh-35", 1, 2, "Rajnath Singh"),
    ("Gujarat-6", 1, 3, "Amit Shah"),
    ("Maharashtra-10", 1, 4, "Nitin Gadkari"),
    ("Karnataka-11", 1, 6, "Pralhad Joshi"),
    ("Arunachal_Pradesh-1", 1, 7, "Kiren Rijiju"),
    ("Maharashtra-26", 1, 8, "Piyush Goyal"),
    ("Odisha-3", 1, 9, "Dharmendra Pradhan"),
    ("Assam-13", 1, 10, "Sarbananda Sonowal"),
    ("Uttar_Pradesh-36", 1, 498, "Rahul Gandhi"),
    ("Kerala-15", 1, 497, "K. C. Venugopal"),
    ("West_Bengal-24", 1, 354, "Sudip Bandyopadhyay"),
    ("Uttar_Pradesh-42", 1, 355, "Akhilesh Yadav"),
    ("Tamil_Nadu-5", 1, None, "T. R. Baalu"),
    ("Tamil_Nadu-19", 1, None, "A. Raja"),
    ("Uttar_Pradesh-54", 2, 357, "Awadhesh Prasad"),
    ("Uttar_Pradesh-21", 2, 358, "Dimple Yadav"),
)
BENCH_BY_ID = {sid: (row, division, name) for sid, row, division, name in BENCHES}
FIXED = {"NDA":"#f2a64a", "INDIA":"#67c5de", "Others":"#b9a5cc",
         "BJP":"#f3a143", "INC":"#60bcea", "SP":"#ec6373", "TMC":"#85cf8b",
         "DMK":"#c9708d", "TDP":"#f6d94d", "JD(U)":"#b1cf61", "Independent":"#a9a9a4"}
PALETTE = ("#ad91e8","#52b9a5","#dd8e73","#b8b76e","#d08ddb","#99c0eb",
           "#ecadbd","#89b794","#ecbb78","#7e9fe8","#de6eb7","#67c6c0",
           "#e7d777","#b483b4","#a4d078","#dfa080","#8ba9c6","#fcd1ab")

@st.cache_data
def load_seats():
    seats = json.loads((ROOT / "seats.json").read_text(encoding="utf-8"))
    sizes = Counter(s["party"] for s in seats)
    return sorted(seats, key=lambda s:(HOUSE.index(s["alliance"]), -sizes[s["party"]],
                                      s["party"],s["state"],s["no"]))

@st.cache_data(ttl=3600, max_entries=650, show_spinner=False)
def activity_on_the_hour(name, state, constituency, hour):
    return fetch_activity(name, state, constituency)

@st.cache_data(ttl=3600, max_entries=300, show_spinner=False)
def load_excerpt(url, name):
    return transcript_excerpt(url, name)

def chair_clicked():
    picked = st.session_state.get("chamber_floor")
    if isinstance(picked, dict) and picked.get("id") in by_id:
        st.session_state["directory"] = picked["id"]

def metric(value):
    return "—" if value is None else f"{value:,}"

seats = load_seats()
by_id = {s["id"]:s for s in seats}
parties = Counter(s["party"] for s in seats)
alliances = Counter(s["alliance"] for s in seats)
palette = {party:PALETTE[i % len(PALETTE)] for i,party in enumerate(sorted(parties))}
palette.update(FIXED)

st.caption("18TH LOK SABHA  /  2024 ELECTION SNAPSHOT")
st.title("Lok Sabha Simulator")
st.write("Explore the chamber, open an MP’s profile, and follow what they’ve said inside and outside Parliament.")

for column, (label, value) in zip(st.columns(5),
        [("Seats",len(seats)),("Full-house majority",len(seats)//2+1),
         ("NDA",alliances["NDA"]),("INDIA",alliances["INDIA"]),("Others",alliances["Others"])]):
    column.metric(label,value)
st.caption("June 2024 election roster. Selected bench placements follow the late-2024 seating circulars. Other chairs are arranged by bloc.")

left, middle, right = st.columns([1, 1, 1.15])
mode = left.radio("Seat colours",["Party","Alliance"],horizontal=True)
state = middle.selectbox("State or union territory",["All"]+sorted({s["state"] for s in seats}))
filter_key = "party" if mode == "Party" else "alliance"
counts = parties if mode == "Party" else alliances
group = right.selectbox(f"Highlight {mode.lower()}",["All"]+[k for k,_ in counts.most_common()],
                        format_func=lambda k:k if k=="All" else f"{k} · {counts[k]}")
matches = [s["id"] for s in seats if (state=="All" or s["state"]==state)
           and (group=="All" or s[filter_key]==group)]

selection = st.selectbox("MP directory · search by name or constituency",
                         sorted(by_id,key=lambda k:by_id[k]["mp"]),index=None,
                         placeholder="Search 543 election winners",
                         format_func=lambda k:f'{by_id[k]["mp"]} · {by_id[k]["name"]} · {by_id[k]["party"]}',
                         key="directory")
legend = " &ensp; ".join(f'<span style="color:{palette[k]}">●</span> {k} {v}' for k,v in counts.most_common(8))
st.markdown(legend, unsafe_allow_html=True)
st.caption(f"{len(matches)} of {len(seats)} chairs match the chamber filters.")
chamber(seats=seats,benches=BENCHES,mode=mode,colours=palette,visible=matches,selected=selection,
        key="chamber_floor",on_change=chair_clicked,default=None)

with st.expander("Seat breakdown"):
    st.dataframe([{"Party":k,"Seats":v,"Alliance":next(s["alliance"] for s in seats if s["party"]==k)}
                  for k,v in parties.most_common()],hide_index=True)

@st.fragment(run_every=60)
def activity_panel(seat):
    now = datetime.now(ZoneInfo("Asia/Kolkata"))
    hour = now.strftime("%Y-%m-%d %H")
    with st.spinner("Checking parliamentary records and published coverage…"):
        activity = activity_on_the_hour(seat["mp"],seat["state"],seat["name"],hour)
    checked = datetime.fromisoformat(activity["checked"]).astimezone(ZoneInfo("Asia/Kolkata"))
    st.markdown("### Speeches and published coverage")
    st.caption(f"Last checked {checked:%d %b %Y, %H:%M} IST · Rechecks each hour while this profile is open.")
    sources = st.columns(3)
    sources[0].link_button("Digital Sansad", DEBATES)
    sources[1].link_button("Search published articles", activity["news_url"])
    if activity["profile"]:
        sources[2].link_button("PRS MP profile", activity["profile"])
    for error in activity["errors"]:
        st.info(error)
    records = activity["records"]
    if not records:
        st.caption("No entries returned by the connected sources for this profile.")
        return

    kinds = st.radio("Source",["All","Parliament","Published coverage"],horizontal=True,key=f"kind_{seat['id']}")
    topics = sorted({item["topic"] for item in records if kinds=="All" or item["kind"]==kinds})
    chosen = st.selectbox("Issue",["All issues"]+topics,key=f"issues_{seat['id']}_{kinds}")
    filtered = [item for item in records if (kinds=="All" or item["kind"]==kinds)
                and (chosen=="All issues" or item["topic"]==chosen)]
    if not filtered:
        st.caption("No entries in this source and issue combination.")
    for issue in dict.fromkeys(item["topic"] for item in filtered):
        group_records = [item for item in filtered if item["topic"]==issue]
        with st.expander(f"{issue} · {len(group_records)}", expanded=True):
            for i, item in enumerate(group_records[:12]):
                st.write(item["title"])
                label = "Open debate record" if item["kind"]=="Parliament" else "Open published article"
                st.caption(f'{item["date"]} · {item["kind"]} · {item["source"]}')
                st.link_button(label,item["url"])
                if item["kind"]=="Parliament" and "sansad.in/getFile/dms/fetch/" in item["url"]:
                    key = f"excerpt_{seat['id']}_{issue}_{i}_{item['url']}"
                    if st.checkbox("Show a transcript excerpt",key=key):
                        excerpt = load_excerpt(item["url"], seat["mp"])
                        if excerpt:
                            st.write(f"“{excerpt}”")
                        else:
                            st.caption("Open the record to read the full debate and locate the MP’s remarks.")
            if len(group_records)>12:
                st.caption("Showing the 12 newest entries in this issue.")

if selection:
    seat = by_id[selection]
    st.header(seat["mp"], anchor="mp-profile")
    if selection in BENCH_BY_ID:
        row, division, _ = BENCH_BY_ID[selection]
        detail = "Front bench" if row == 1 else f"Row {row}"
        st.caption(f"{detail} · Division seat {division}" if division else detail)
    st.caption(f'{seat["name"]} · {seat["state"]} · Constituency {seat["no"]} · {seat["party"]} · {seat["alliance"]}')
    if seat["votes"] is None:
        st.write("Elected unopposed in 2024.")
    else:
        for col,(label,value) in zip(st.columns(3),[("2024 votes",metric(seat["votes"])),
                ("Vote share",f'{seat["share"]}%' if seat["share"] else "—"),("Winning margin",metric(seat["margin"]))]):
            col.metric(label,value)
    activity_panel(seat)
else:
    st.info("Click a chair or choose an MP in the directory to see their profile and issues.")

st.caption("Coverage displays article headlines and linked parliamentary records. Use the linked sources for exact wording.")
