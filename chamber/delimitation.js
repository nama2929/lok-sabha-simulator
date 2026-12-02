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
    htlok: "https://www.hindustantimes.com/india-news/3-mamata-banerjee-camp-tmc-mps-did-not-vote-1-voted-in-favour-of-delimitation-linked-bills-101796182007340.html",
    htsp: "https://www.hindustantimes.com/cities/lucknow-news/two-sp-mps-miss-delimitation-vote-party-calls-them-traitors-101796153148789.html",
    rjd: "https://indianexpress.com/article/political-pulse/rjd-delimitation-vote-tejashwi-prasad-lalu-family-rohini-acharya-10987307/",
    rjdVote: "https://indianexpress.com/article/political-pulse/rjd-delimitation-vote-tejashwi-prasad-lalu-family-rohini-acharya-10987307/lite/",
    indiaToday: "https://www.indiatoday.in/india/story/delimitation-bills-eight-opposition-including-two-rjd-who-tore-copies-cross-vote-lok-sabha-misa-bharti-kirti-azad-chandrashekhar-3051555-2026-12-01",
    indiaTodayLive: "https://www.indiatoday.in/india/story/delimitation-bill-2026-live-updates-parliament-special-session-india-lok-sabha-rajya-sabha-3050810-2026-12-01",
    kang: "https://indianexpress.com/article/cities/chandigarh/aap-to-issue-notice-to-terminate-malvinder-kangs-primary-membership-over-cross-voting-10987722/",
    paperSlip: "https://www.freepressjournal.in/india/my-vote-was-no-pappu-yadav-shows-proof-threatens-legal-action-over-cross-voting-claims",
    denial: "https://ndtv.in/india/lok-sabha-delimitation-bill-passed-cross-voting-allegation-pappu-yadav-misa-bharti-chandrashekhar-azad-12405099",
    earlyClaim: "https://www.indiatoday.in/amp/india/story/delimitation-bills-eight-opposition-including-two-rjd-who-tore-copies-cross-vote-lok-sabha-misa-bharti-kirti-azad-chandrashekhar-3051555-2026-12-01",
    newslaundry: "https://www.newslaundry.com/amp/story/2026%2F12%2F01%2Fhow-delimitation-bill-20-passed-the-inner-voice-the-halted-plane-and-a-depleted-opposition",
    ndtv: "https://ndtv.in/india/delimitation-bill-live-updates-lok-sabha-debate-voting-bjp-congress-reactions-parliament-special-session-news-pm-modi-rahul-gandhi-12399218/amp/1"
  },
  categories: {
    aye: {label:"Reported Aye",colour:"#6ee5a4"},
    selfAye: {label:"Self-reported Aye",colour:"#b0f7a0"},
    no: {label:"Reported No",colour:"#fa8e8d"},
    selfNo: {label:"Self-reported No",colour:"#ffb3a7"},
    disputed: {label:"Disputed vote",colour:"#79c3f0"},
    absent: {label:"Reported absent",colour:"#e9c179"},
    walkout: {label:"Reported walkout",colour:"#d5a1ee"},
    suspended: {label:"Reported suspended",colour:"#a8acf8"},
    vacancy: {label:"Vacancy",colour:"#8fa9b8"}
  },
  members: [
    ["West_Bengal-39","Kirti Azad","selfAye","Azad said he backed the measure in his public response. Moitra also described his Yes vote.","htlok","tmc"],
    ["Punjab-11","Harsimrat Kaur Badal","aye","The Indian Express reported that she voted Aye.","indianExpress"],
    ["Punjab-6","Malvinder Singh Kang","aye","The Indian Express reported an Aye. AAP’s Punjab president publicly accused him of breaching the party whip.","kang","indiaToday"],
    ["Bihar-37","Abhay Kumar Sinha (Abhay Kushwaha)","aye","India Today reported an Aye, citing sources. Sinha’s earlier floor protest establishes his debate position only.","indiaToday","rjd"],
    ["Bihar-36","Surendra Prasad Yadav","aye","India Today reported an Aye, citing sources. Yadav’s earlier floor protest establishes his debate position only.","indiaToday","rjd"],
    ["Ladakh-1","Mohmad Haneefa","aye","India Today reported an Aye for the independent MP from Ladakh.","indiaToday"],
    ["Dadra_&_Nagar_Haveli_&_Daman_&_Diu-1","Umeshbhai Babubhai Patel","aye","India Today’s live coverage reported an Aye, citing sources.","indiaTodayLive"],
    ["Bihar-33","Sudhakar Singh","no","Reported to have voted against the constitutional amendment.","rjdVote"],
    ["Maharashtra-8","Amar Kale","selfNo","Kale said he voted against the measure despite his party’s whip to support it.","kale"],
    ["Bihar-12","Pappu Yadav","selfNo","Yadav shared a video on X showing what appeared to be his No slip. Earlier coverage had reported an Aye.","paperSlip","indiaTodayLive"],
    ["Bihar-31","Misa Bharti","selfNo","Bharti denied the Aye reports and posted a photo of what appeared to be her No slip. The official roll call would resolve the discrepancy.","rjd","earlyClaim"],
    ["Uttar_Pradesh-5","Chandrashekhar Azad","disputed","Early coverage attributed an Aye to Azad. He denied cross-voting. No ballot direction assigned here.","denial","earlyClaim"],
    ["Maharashtra-11","Prashant Padole","absent","Reported to have missed the vote while in Nagpur.","newslaundry","indianExpress"],
    ["Uttar_Pradesh-38","Ram Bhual Nishad","absent","SP chief whip Dharmendra Yadav named him as one of two MPs who missed the vote.","htsp","newslaundry"],
    ["Uttar_Pradesh-24","Neeraj Maurya","absent","SP chief whip Dharmendra Yadav named him as absent for the vote. He had reportedly been in the House earlier.","htsp"],
    ["West_Bengal-26","Sajda Ahmed","absent","Reported to have been hospitalised during the vote. The formal abstention is unattributed here.","htlok","tmc"],
    ["West_Bengal-40","Shatrughan Sinha","absent","Reported to have told the Speaker that he could not attend.","htlok","ndtv"],
    ["Punjab-3","Amritpal Singh","absent","Reported unavailable to vote while in custody.","ndtv"],
    ["Telangana-9","Asaduddin Owaisi","walkout","Reported to have announced a walkout. The reported formal abstention is unattributed here.","ndtv","newslaundry"],
    ["West_Bengal-27","Kalyan Banerjee","suspended","Reported suspended and unable to participate.","htlok","ndtv"],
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
