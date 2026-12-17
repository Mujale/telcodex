ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
p = ROOT + r"\tools\manifest\batch2.py"
t = open(p, encoding="utf8").read()
rep = {
 "A guided catalogue of stage 3 core services grouped by purpose: equipment identity, radio capability, roaming steering, data storage, spending limits and energy.":
 "A catalogue of stage 3 core services grouped by purpose: equipment identity, radio capability, roaming steering, data storage, spending limits and energy.",
 "How the 5G policy function steers access, sessions and devices, how URSP route selection rules work and how 4G policy control maps to 5G.":
 "How the 5G policy function steers access, sessions and devices, how URSP route selection rules work and how 4G policy and charging control maps to 5G roles.",
 "The AI clause of the 6G use case study: AI and computing services, network and third-party AI agents, AI traffic and AI features in IMS, as potential requirements.":
 "The AI clause of the 6G use case study: AI and computing services, network and third-party AI agents, AI traffic and IMS AI features, as potential requirements.",
 "How intents are expressed and handled in 3GPP management: content model, translation, negotiation, lifecycle states and a phase 4 study.":
 "How intents are expressed and handled in 3GPP management: the content model, translation, negotiation, lifecycle states and a phase 4 study of enhancements.",
 "The automation building blocks in 3GPP: closed control loops, SON, analytics, intent and digital twins, and what the 6G study requires.":
 "The automation building blocks in 3GPP: closed control loops, SON, analytics, intent and digital twins, and what the 6G use case study asks for in autonomy.",
 "Closed control loops, self-organising network functions and management data analytics: concepts, features and related studies.":
 "Closed control loops, self-organising network functions and management data analytics: how they work, how they combine and which studies extend them.",
 "Performance assurance, 5G measurements and KPIs, fault management and subscriber trace in the 3GPP management specifications.":
 "Performance assurance, 5G measurements and KPIs, fault management, alarms and subscriber trace as defined in the 3GPP management specifications, explained.",
 "How network products are tested against security requirements: the SECAM scheme, SCAS structure, the general catalogue and a map of product class specifications.":
 "How network products are tested against security requirements: the SECAM scheme, SCAS structure, the general catalogue and a map of product classes.",
 "Security study reports for AI/ML data collection, AI/ML enablement, multipath transport, wireless backhaul nodes and NR femto.":
 "Security study reports for AI/ML data collection, AI/ML enablement, multipath transport, wireless backhaul nodes and NR femto, with key issues summarised.",
 "Charging for IMS sessions and for exposure function northbound APIs, plus a short study on charging for the common API framework.":
 "Charging for IMS sessions and for exposure function northbound APIs, plus a short study on charging for the common API framework, explained for orientation.",
 "Three Release 20 charging studies: integrated sensing and communication, satellite access phase 4 and roaming charging reliability.":
 "Three Release 20 charging studies: integrated sensing and communication, satellite access phase 4 and roaming charging reliability, with their findings.",
}
for a, b in rep.items():
    assert a in t, a[:40]
    t = t.replace(a, b)
open(p, "w", encoding="utf8", newline="\n").write(t)
print("ok")
