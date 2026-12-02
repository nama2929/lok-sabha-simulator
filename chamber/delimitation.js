"use strict";

const DELIMITATION = {
  bulletin: "https://sansad.in/getFile/dms/fetch/27a169a4-bd59-4fcf-b923-4731ba0cc0c8?source=dsp2#page=20",
  bill: "https://egazette.gov.in/WriteReadData/2026/278320.pdf#page=15",
  analysis: "https://prsindia.org/billtrack/the-delimitation-second-bill-2026",
  april: "https://sansad.in/getFile/dms/fetch/2cfd4bea-adce-4e3a-b179-f0f85e425dd5?source=dsp2#page=6",
  reports: {
    indianExpress: "https://indianexpress.com/article/political-pulse/delimitation-women-quota-rollout-bill-two-thirds-support-lok-sabha-10987150/",
    kale: "https://indianexpress.com/article/india/amar-kale-lone-ncp-sp-mp-delimitation-bill-vote-10987831/",
    tmc: "https://indianexpress.com/article/political-pulse/mahua-moitra-2-traitors-tmc-kirti-azad-voted-bjp-sajda-ahmed-abstained-delimitation-bill-10987159/",
    outlook: "https://www.outlookindia.com/national/delimitation-bill-lok-sabha-vote-party-wise-breakdown-who-backed-who-opposed",
    newslaundry: "https://www.newslaundry.com/amp/story/2026%2F12%2F01%2Fhow-delimitation-bill-20-passed-the-inner-voice-the-halted-plane-and-a-depleted-opposition",
    ndtv: "https://ndtv.in/india/delimitation-bill-live-updates-lok-sabha-debate-voting-bjp-congress-reactions-parliament-special-session-news-pm-modi-rahul-gandhi-12399218/amp/1"
  },
  categories: {
    aye: {label:"Reported Aye",colour:"#6ee5a4"},
    no: {label:"Reported No",colour:"#fa8e8d"},
    absent: {label:"Reported absent",colour:"#e9c179"},
    walkout: {label:"Reported walkout",colour:"#d5a1ee"},
    suspended: {label:"Reported suspended",colour:"#a8acf8"},
    vacancy: {label:"Vacancy",colour:"#8fa9b8"}
  },
  members: [
    ["West_Bengal-39","Kirti Azad","aye","Reported to have voted in favour after breaking with his party’s position.","tmc"],
    ["Punjab-11","Harsimrat Kaur Badal","aye","Reported to have voted in favour.","indianExpress"],
    ["Maharashtra-8","Amar Kale","no","Said he voted against the measure despite his party’s whip to support it.","kale"],
    ["Bihar-12","Pappu Yadav","no","The independent MP for Purnia said he voted against the measure.","outlook"],
    ["Maharashtra-11","Prashant Padole","absent","Reported to have missed the vote while in Nagpur.","newslaundry"],
    ["Uttar_Pradesh-38","Ram Bhual Nishad","absent","Reported absent from the vote. His party said he had been detained.","newslaundry"],
    ["West_Bengal-26","Sajda Ahmed","absent","Reported to have been hospitalised during the vote. No formal abstention is attributed here.","tmc"],
    ["West_Bengal-40","Shatrughan Sinha","absent","Reported unavailable to vote.","ndtv"],
    ["Punjab-3","Amritpal Singh","absent","Reported unavailable to vote while in custody.","ndtv"],
    ["Telangana-9","Asaduddin Owaisi","walkout","Reported to have announced a walkout. The reported formal abstention is unattributed here.","ndtv"],
    ["West_Bengal-27","Kalyan Banerjee","suspended","Reported suspended and unable to participate.","ndtv"],
    ["West_Bengal-30","Tamluk","vacancy","The seat’s 2024 winner, Abhijit Gangopadhyay, had died by the time of the vote.","newslaundry"]
  ],
  motions: [
    ["dec-final","1 Dec · Constitution Bill final passage",363,166,"Passed","Bill 158 · Constitution (132nd Amendment) Bill, 2026","Final recorded division"],
    ["dec-consider","1 Dec · Constitution Bill consideration",363,166,"Adopted","Bill 158 · Motion for consideration","Recorded division"],
    ["dec-clauses","1 Dec · Constitution Bill clauses 2–9",361,167,"Adopted","Bill 158 · Clauses 2–9","Recorded division"],
    ["dec-clause","1 Dec · Constitution Bill clause 1",362,166,"Adopted","Bill 158 · Clause 1","Recorded division"],
    ["dec-voice","1 Dec · Delimitation Bill final passage",null,null,"Passed by voice vote","Bill 159 · Delimitation (Second) Bill, 2026","The House adopted the final motion without a recorded headcount."],
    ["dec-amends","1 Dec · Delimitation Bill clause 3 amendments",153,303,"Rejected","Bill 159 · Premachandran’s amendments to clause 3","Recorded division on amendments"],
    ["dec-ut","1 Dec · Union Territories Laws Bill passage",null,null,"Passed by voice vote","Bill 160 · Union Territories Laws (Amendment) Second Bill, 2026","The House adopted the final motion without a recorded headcount."],
    ["apr","17 Apr · Earlier Constitution Bill",298,230,"Failed","Bill 107 · Constitution (131st Amendment) Bill, 2026","The motion for consideration fell short of the required two-thirds majority"]
  ]
};
