ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards\content\\"
G = "glossary.html#g-"
E = [
 ("6g-ai-agents-and-services",
  "The consolidated requirements for a network AI agent include 13 items. They cover intent-based service provisioning from subscribers or authorised third parties, authentication and authorisation of whoever sends an intent, association of an intent source with subscription information and translating intents into services and performance needs. They add feasibility evaluation and negotiation with the user, providing service at a given time and place, invoking third-party capabilities, analytics, monitoring and adaptation of the service, recovery from degradation and informing devices about service availability.",
  "The consolidated requirements for a network AI agent come as a table of 13 items. In plain terms, a subscriber or an approved outside party can hand the agent an intent. The agent has to know who is asking, tie the request to a subscription, and turn it into concrete services and performance needs. It then judges whether the request can be met and talks it over with the user. Further items ask the agent to deliver service for a chosen time and place, call on outside capabilities, watch how the service performs, adapt it, recover it after degradation and tell devices when the service is available."),
 ("6g-ai-agents-and-services",
  "Ten requirements cover third-party AI agents: registration and update of AI application information, association with subscribers, hosting several AI applications in the network or on a device, requesting network services, authentication, exposure of network information for collaborative tasks, discovery between AI applications, communication among them (including multi-modal data), resource allocation to groups, for example a slice, and coordination within and across groups.",
  "Ten requirements cover agents that belong to outside parties. An agent's application details can be recorded and changed, and the agent can be linked to subscribers for a long or short time. One network or device may host several such applications. The agents may ask for network services, must be authenticated, can receive network information that helps joint tasks, and need ways to find and talk to each other, including with mixed media data. Resources, such as a slice, can be assigned to a group of agents, and the groups need coordination inside and between them."),
 ("6g-ai-agents-and-services",
  "A group of 15 requirements is about IMS-based AI services: an assistant provided in the operator network and customisable per user, interaction between assistants, assistants invoking network capabilities mid-session (such as messaging, voice, quality or sensing), invoking third-party capabilities, secure exchange of personal data, registration and discovery of AI services, AI answering of incoming calls with customised answers and post-call summaries, and audio and video enhancement for disability support including emergency communication.",
  "A group of 15 requirements concerns AI services built on IMS. An assistant can live in the operator network and be tailored to each user, and assistants may interact with one another. During a session an assistant could use network capabilities such as messaging, voice, quality changes or sensing, or reach outside capabilities. Other items cover the safe handling of personal data, a way to register and find AI services, answering calls for an unavailable user with tailored replies and a summary afterwards, and improving audio and video for people with disabilities, including in emergency communication."),
 ("6g-ai-agents-and-services", "and the study notes that whether IMS is involved is to be clarified at the normative stage.", "and the study leaves open whether IMS takes part until the normative stage."),
 ("network-slicing", "A slice instance is a set of NF instances and resources, including control and user plane functions, that together deliver an agreed behaviour.", "A slice instance groups the function instances and resources, on both control and user plane, that together give an agreed behaviour."),
 ("network-slicing", "A network slice is a logical network with its own capabilities, built on shared infrastructure.", "A network slice is a separate logical network, with capabilities of its own, built on shared infrastructure."),
 ("edge-computing", "TS 23.548 builds on the edge enablers in TS 23.501, namely local routing, traffic steering, session and service continuity and application-influenced routing.", "TS 23.548 builds on enabling mechanisms from TS 23.501: routing locally, steering traffic, keeping sessions and services continuous, and letting an application influence the route."),
 ("nwdaf-network-analytics", "and labels for supervised training, and ML model accuracy information.", "and labels for supervised training, as well as accuracy information for models."),
 ("aiml-enablement-layer", "on-network, off-network, multi-operator and roaming architectures,", "architectures for use inside a network, outside it, across several operators and while roaming,"),
 ("network-digital-twin", "A [network digital twin]", "A [network digital twin]"),
 ("provisioning-slices-onboarding", "Plug and connect is the procedure by which a newly powered-up network element gets basic connectivity information and connects to its management system.", "Plug and connect describes how a network element that has just been switched on obtains basic connectivity details and reaches its management system."),
 ("5g-security-architecture", "handling of state transitions and mobility, key change on the fly,", "handling of state changes and movement, changing keys while a session continues,"),
 ("pqc-and-6g-security", "the effect of larger keys, signatures and messages,", "how bigger keys, signatures and messages affect procedures,"),
 ("security-for-new-services", "It defines one key issue, six candidate solutions and a conclusion,", "The report has a single key issue, six candidate solutions and a conclusion,"),
 ("ims-and-api-charging", "Roaming architectures for voice over IMS, local breakout and home routed.", "Roaming set-ups for voice on IMS, both with breakout in the visited network and routed home."),
 ("ims-and-api-charging", "It is organised in three topics, each with use cases, key issues, solutions, evaluation and conclusion.", "Its work is split into three topics, and each has use cases, key issues, solutions, an evaluation and a conclusion."),
]
for slug, old, new in E:
    p = ROOT + slug + ".md"
    t = open(p, encoding="utf8").read()
    if old == new:
        continue
    if old not in t:
        print("NOT FOUND", slug, old[:50])
        continue
    open(p, "w", encoding="utf8", newline="\n").write(t.replace(old, new, 1))
print("ok")
