# Lok Sabha Simulator

Explore the 18th Lok Sabha through an animated chamber and a searchable directory of all 543 winners from the June 2024 general election.

- Drag to orbit or tilt, zoom, and click a chair. Switch between party and alliance colours, or spotlight a state, party, or alliance.
- Each seat opens the 2024 winner, party, constituency and election metrics. Choose Full screen for an immersive view with an in-chamber MP card. Try Front benches, Overhead, or Replay fly-in. Government and opposition sit on opposing sides. Selected leaders use verified row and division assignments in a schematic layout. The Wayanad chair represents the June election result. The map is a counting-day snapshot and excludes subsequent by-elections, resignations and realignments.
- MP profiles show issue-grouped debate records from PRS Legislative Research, links to Digital Sansad and recent published coverage indexed by Google News. Results are sorted by date. Supported Digital Sansad PDFs can show a short excerpt when the speaker is explicitly identified. Open the source for the full wording and context. Keyword-based labels can be imperfect, and news results may mention the MP without quoting them.
- The selected profile checks public sources on opening and rechecks on the hour while the app is open. Checks are shared across active visitors. A sleeping Streamlit instance or a closed profile does not run background checks. Feeds may publish with a lag.

## Deploy to Streamlit Community Cloud

Create an app from this repository, select branch `main` and set the main file path to `app.py`. Use Python 3.12 or later. No API keys or secrets are required.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Data and attribution

- [ECI 2024 statistical results in TCPD layout](https://github.com/in-rolls/eci_results), with [Surat’s uncontested result](https://egazette.gov.in/WriteReadData/2025/264339.pdf#page=260) added separately.
- [Counting-day alliance classification](https://chunaav.cloud/lok-sabha), using three display blocs, NDA, INDIA and Others.
- [PRS MP Track](https://prsindia.org/mptrack/18-lok-sabha), CC BY 4.0, for the parliamentary activity index. [Digital Sansad](https://sansad.in/ls/debates/digitized) provides official debate records.
- [Google News](https://news.google.com/) indexes news headlines and source links. The article publishers provide the underlying reporting.

- [Lok Sabha Secretariat circular, 29 November 2024](https://akm-img-a-in.tosshub.com/aajtak/inline-images/any/122024/_loksabha_writereaddata_updates_30112024_190139_101742898_eng_0.pdf) and [revised placements reported on 2 December 2024](https://www.indiatoday.in/india/story/lok-sabha-seating-arrangement-pm-modi-seat-priyanka-gandhi-rahul-gandhi-congress-position-2643850-2024-12-02). [PTI reporting](https://www.ndtv.com/india-news/union-minister-nitin-gadkari-gets-back-seat-next-to-amit-shah-in-lok-sabha-7156812) confirms more opposition front-bench placements.
