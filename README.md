# Lok Sabha Simulator

Explore the 18th Lok Sabha through an animated chamber and a searchable directory of all 543 winners from the June 2024 general election.

- Drag to orbit or tilt, zoom, and click a chair. Switch between party and alliance colours, or spotlight a state, party, or alliance.
- Each seat opens the 2024 winner, party, constituency and election metrics. The illustrated bench positions are arranged by bloc. The map is a counting-day snapshot and excludes subsequent by-elections, resignations and realignments.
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
