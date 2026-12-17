import io
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
G = "glossary.html#g-"
edits = [
 ("network-slicing", "and the policy function can apply slice-related limits", f"and the [policy function]({G}pcf) can apply slice-related limits"),
 ("edge-computing", "including quality of service monitoring and a local exposure function,", f"including quality of service monitoring and a local exposure function ([NEF]({G}nef)),"),
 ("multicast-broadcast-services", "the [5G system architecture](5g-system-architecture.html) for how the user plane carries it.",
  f"the [5G system architecture](5g-system-architecture.html) for how the [UPF]({G}upf) carries it under control of the [SMF]({G}smf)."),
 ("ai-and-analytics", "In the core, through analytics services that collect data and produce predictions.", f"In the core, through analytics services ([NWDAF]({G}nwdaf)) that collect data and produce predictions."),
 ("ai-and-analytics", "The [AI-native 6G](ai-native-6g.html) page explains", f"The [AI-native]({G}ai-native) idea is explained on the [AI-native 6G](ai-native-6g.html) page, which explains"),
 ("ai-and-analytics", "Intent expresses expectations without saying how to meet them (see [intent management](intent-management.html)).", f"[Intent]({G}intent) expresses expectations without saying how to meet them (see [intent management](intent-management.html)). A [Network Digital Twin]({G}network-digital-twin-ndt) is covered on its own page."),
 ("ai-native-6g", "In the 5G core, analytics is a service. The analytics function", f"In the 5G core, analytics is a service. The analytics function ([NWDAF]({G}nwdaf))"),
 ("ai-native-6g", "\"AI-native\" is a popular description of 6G,", f"\"[AI-native]({G}ai-native)\" is a popular description of 6G,"),
 ("ai-native-6g", "At the application layer, an enablement service supports ML model retrieval, training and inference", f"At the application layer, an enablement service supports ML model retrieval, training (including [federated learning]({G}federated-learning)) and inference"),
 ("nwdaf-network-analytics", "A prominent consumer is the policy function,", f"A prominent consumer is the policy function ([PCF]({G}pcf)),"),
 ("nwdaf-network-analytics", "Federated learning and its horizontal and vertical forms are also defined.", f"[Federated learning]({G}federated-learning) and its horizontal and vertical forms are also defined."),
 ("aiml-enablement-layer", "and the exposure functions", f"and the exposure functions ([NEF]({G}nef))"),
 ("ai-ml-management", "and 5G core (such as", "and 5G core (such as"),
 ("ai-ml-management", "The core side has corresponding variants for analytics.", f"The core side has corresponding variants for analytics ([NWDAF]({G}nwdaf))."),
 ("ai-ml-management", "management of vertical federated learning;", f"management of vertical [federated learning]({G}federated-learning);"),
 ("ai-ml-management", "the use of analytics in the management plane", "the use of analytics in the management plane"),
 ("ai-ml-management", "## Where this fits", f"## Where this fits\n\nManagement-plane analytics ([MDA]({G}mda)) supply data to the same lifecycle."),
 ("6g-ai-agents-and-services", "- An AI agent is an automated entity that works toward a goal for someone else.", f"- An [AI agent]({G}ai-agent) is an automated entity that works toward a goal for someone else."),
 ("6g-ai-agents-and-services", "- An intent states expectations", f"- An [intent]({G}intent) states expectations"),
 ("6g-ai-agents-and-services", "See [intent management](intent-management.html) for the existing management-side intent model.", f"See [intent management](intent-management.html) for the existing management-side intent model, and the [Network Digital Twin]({G}network-digital-twin-ndt) entry for the twin idea."),
 ("management", "A producer offers a management capability, such as provisioning or performance reporting, and a consumer uses it.", f"A producer offers a management capability, such as provisioning or performance reporting, and a consumer uses it. Automation uses the [closed control loop]({G}closed-control-loop), [intent]({G}intent) and the [Network Digital Twin]({G}network-digital-twin-ndt)."),
 ("intent-management", "An intent describes what someone wants from the network,", f"An [intent]({G}intent) describes what someone wants from the network,"),
 ("intent-management", "Intents relate to closed loops,", f"Intents relate to the [closed control loop]({G}closed-control-loop),"),
 ("intent-management", "network AI agents.", f"network [AI agents]({G}ai-agent)."),
 ("autonomous-networks", "- A closed control loop monitors,", f"- A [closed control loop]({G}closed-control-loop) monitors,"),
 ("autonomous-networks", "- Self-organising network functions handle", f"- [Self-organising network]({G}son) functions handle"),
 ("autonomous-networks", "- Management data analytics provides", f"- Management data analytics ([MDA]({G}mda)) provides"),
 ("network-digital-twin", "A network digital twin (NDT) is a virtual replica", f"A [network digital twin]({G}network-digital-twin-ndt) (NDT) is a virtual replica"),
 ("network-digital-twin", "A twin is managed through a management service,", f"A twin is managed through a management service ([MnS]({G}mns)),"),
 ("network-digital-twin", "The 6G requirements come", "The 6G requirements come"),
 ("network-digital-twin", "One use case has the twin helping an intent handling function", f"One use case has the twin helping an [intent]({G}intent) handling function"),
 ("sbma-management-architecture", "A management service (MnS) offers a management capability", f"A management service ([MnS]({G}mns)) offers a management capability"),
 ("sbma-management-architecture", "interaction with the analytics function and scenarios", f"interaction with the analytics function ([NWDAF]({G}nwdaf)) and scenarios"),
 ("sbma-management-architecture", "Stage 2 solutions build on generic provisioning (TS 28.532) and the generic network resource model,", f"Stage 2 solutions build on generic provisioning (TS 28.532) and the generic network resource model ([NRM]({G}nrm)),"),
 ("network-resource-models", "written together as", "written together as"),
 ("network-resource-models", "Provisioning of these objects is in [provisioning, slices and onboarding](provisioning-slices-onboarding.html),", f"Slice objects are the [NSI and NSSI]({G}nsi-nssi). Provisioning of these objects is in [provisioning, slices and onboarding](provisioning-slices-onboarding.html), measurement jobs are in [performance, fault and trace](performance-fault-and-trace.html),"),
 ("provisioning-slices-onboarding", "Provisioning is how a management system creates,", f"Provisioning is how a management system (offering a [management service]({G}mns)) creates,"),
 ("performance-fault-and-trace", "TS 28.554 builds end-to-end key performance indicators", f"TS 28.554 builds end-to-end key performance indicators ([KPI]({G}kpi))"),
 ("performance-fault-and-trace", "minimisation of drive tests,", f"minimisation of drive tests ([MDT]({G}mdt)),"),
 ("performance-fault-and-trace", "Analytics is part of the picture (see", f"Analytics ([MDA]({G}mda)) is part of the picture (see"),
 ("security", "Security in 3GPP covers who may connect,", f"Security in 3GPP (for example [5G AKA]({G}5g-aka) authentication and [SUCI]({G}suci) identifier privacy) covers who may connect,"),
 ("security", "- The 256-bit algorithm sets in TS 35.240 to TS 35.248.", f"- The 256-bit algorithm sets in TS 35.240 to TS 35.248, including authenticated encryption ([AEAD]({G}aead)) constructions."),
 ("security-assurance-scas", "## Where it fits", "## Where it fits\n\nFor the overview of this section see [security and privacy](security.html)."),
 ("crypto-256bit-algorithms", "## How this connects", "## How this connects\n\nThe section overview is on [security and privacy](security.html)."),
 ("security-for-new-services", "Wireless access backhaul nodes\n\nTR 33.724 studies security for wireless access backhaul nodes", f"Wireless access backhaul nodes\n\nTR 33.724 studies security for wireless access backhaul ([WAB]({G}wab)) nodes"),
 ("security-for-new-services", "## NR femto\n\nTS 33.545 defines the security architecture of NR femto:", f"## NR femto\n\nTS 33.545 defines the security architecture of NR [femto]({G}femto):"),
 ("security-for-new-services", "solutions are grouped for the device connection and for exposure.", "solutions are grouped for the device connection and for exposure."),
 ("security-for-new-services", "and authorisation of clients as federated learning members,", f"authorisation of clients as [federated learning]({G}federated-learning) members,"),
 ("5g-converged-charging", "one charging function handles both real-time credit control and records for later billing.", f"one charging function ([CHF]({G}chf)) handles both real-time credit control and records for later billing, which is called [converged charging]({G}converged-charging)."),
 ("5g-converged-charging", "where the session function includes a charging trigger", f"where the session function includes a charging trigger ([CTF]({G}ctf))"),
 ("5g-converged-charging", "how rating groups apply to multi-access sessions.", f"how [rating groups]({G}rating-group) apply to multi-access sessions."),
 ("ims-and-api-charging", "for the IP multimedia subsystem (see", f"for the IP multimedia subsystem ([IMS]({G}ims)) (see"),
 ("ims-and-api-charging", "and for the common framework core function (CAPIF) over Nchf,", f"and for the common framework ([CAPIF]({G}capif)) core function over Nchf,"),
 ("ims-and-api-charging", "## Where these fit\n\nBoth topics rely on", f"## Where these fit\n\nBoth topics rely on the [CHF]({G}chf) and"),
 ("charging-for-new-services", "TR 28.893 studies charging for sensing.", f"TR 28.893 studies charging for sensing ([ISAC]({G}isac))."),
 ("charging-for-new-services", "See [satellite voice, security and charging](satellite-voice-security-charging.html) and [NTN](ntn-3gpp.html).", f"See [satellite voice, security and charging](satellite-voice-security-charging.html) and [NTN](ntn-3gpp.html) (see also the [NTN]({G}ntn) entry)."),
 ("charging-for-new-services", "Background on roaming charging is in", f"The charging functions involved are described under [CHF]({G}chf). Background on roaming charging is in"),
]
done = 0
for slug, old, new in edits:
    p = ROOT + "\\content\\" + slug + ".md"
    t = open(p, encoding="utf8").read()
    if old == new:
        continue
    if old not in t:
        print("NOT FOUND", slug, repr(old[:60]))
        continue
    open(p, "w", encoding="utf8", newline="\n").write(t.replace(old, new, 1))
    done += 1
print("edits applied", done)
