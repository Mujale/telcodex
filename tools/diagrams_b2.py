"""BATCH-2 diagrams (core, AI and analytics, management, charging, security).

Original, simplified concept pictures built from the generic layouts of diagrams_b1 (cards, flow,
hub, bars, ring, stack, routes, matrix, converge, timeline) on svgkit primitives. None of them
reproduces or re-lays-out any specification figure; they show roles and relationships only.
"""
from diagrams_b1 import cards, flow, hub, ring, stack, routes, matrix, converge, timeline

DIAGRAMS = {}


def reg(fn, name, *a, **k):
    DIAGRAMS[name] = (lambda fn=fn, name=name, a=a, k=k: fn(name, *a, **k))


# ------------------------------------------------------------------ core
reg(cards, "core-sba-concept.svg", "Service-based core in one picture", "Functions offer services to each other over one request and response model",
    "Six boxes for access, session, user plane, policy, repository and exposure functions of the service-based core.",
    [("Access and mobility", "AMF: registration, reachability, mobility.", "node"), ("Session management", "SMF: sessions and user plane control.", "node"),
     ("User plane", "UPF: forwards user data.", "node"), ("Policy", "PCF: rules for access, sessions and devices.", "emph"),
     ("Repository", "NRF: functions register and find each other.", "node"), ("Exposure", "NEF: safe access for outside applications.", "node")],
    cols=3, bh=84, foot="Study requirements for 6G are listed in the use case study; no 6G core design is in the supplied set.")
reg(cards, "nf-service-catalogue.svg", "A catalogue of stage 3 services", "Small services around the main procedures",
    "Eight tiles for equipment identity, radio capability, application keys, roaming steering, number portability, data storage, spending limits and energy information services.",
    [("N5g-eir", "Equipment identity check."), ("Nucmf", "Radio capability dictionary."), ("Naanf", "Application key anchor."), ("Nsoraf", "Steering of roaming."),
     ("Nmnpf", "Number portability status."), ("Nudsf", "Unstructured data and timers."), ("Nchf spending limit", "Policy counter status.", "emph"), ("Neif", "Energy event exposure.", "emph")],
    cols=4, bh=84, foot="Prefix N plus the producer function name tells you who offers the service.")
reg(flow, "sba-request-response.svg", "Request, response and notify", "The common pattern behind every stage 3 service",
    "A consumer sends a request to a producer, receives a response and may later receive a notification.",
    [("Consumer", "A network function that needs something.", "emph"), ("Request", "HTTP call to a producer resource."), ("Producer", "Applies the operation and checks authorisation."),
     ("Response or notify", "Status and body now, or a callback later.", "ok")], per_row=4, bh=96, foot="Services are described in an OpenAPI file and protected with token based authorisation.")
reg(cards, "nf-services-by-purpose.svg", "Services grouped by purpose", "Four families used on the catalogue page",
    "Four columns grouping services into identity and equipment, roaming and numbers, data and storage, and charging policy and energy.",
    [("Identity and equipment", "Equipment identity, radio capability, application keys, bootstrapping.", "emph"), ("Roaming and numbers", "Steering of roaming, secured packets, number portability."),
     ("Data and storage", "Non-IP and SMS delivery, packet flow descriptions, unstructured data."), ("Policy, charging, energy", "Spending limits, energy information, cause code mapping.")],
    cols=4, bh=130)
reg(cards, "policy-pcf-roles.svg", "What the policy function decides", "Three kinds of policy for three receivers",
    "Three boxes: access and mobility policy for the access function, session policy for the session function and device policy for the device.",
    [("Access and mobility policy", "Goes to the AMF.", "node"), ("Session and charging policy", "Goes to the SMF: rules, quality, gating, usage monitoring.", "emph"),
     ("Device policy", "Goes to the device: route selection and network selection rules.", "node")], cols=3, bh=100,
    foot="Inputs can include subscription data, analytics, spending limits and energy information.")
reg(flow, "ursp-rule-concept.svg", "How a route selection rule is used", "An application starts and the device looks up its rules",
    "Four steps: application starts traffic, the matching rule is found, a session or slice is chosen and the enforcement can be reported.",
    [("Application traffic", "Described by an application or destination.", "emph"), ("Matching rule", "First rule whose descriptor fits."),
     ("Route choice", "Data network, slice, access type."), ("Session used", "Existing or new session; enforcement can be reported.", "ok")], per_row=4, bh=96)
reg(cards, "pcc-4g-vs-5g.svg", "Policy roles in 4G and 5G", "A simplified comparison, not a reference point diagram",
    "Two columns comparing the 4G policy and charging control framework with the 5G policy function and session function roles.",
    [("4G framework", "Policy and charging rules function, a policy enforcement point, spending limit interface, application detection.", "node"),
     ("5G framework", "Policy function for access, session and device policy; session function applies the rules; charging function holds counters.", "emph")],
    cols=2, bh=112, foot="Precedence between URSP and older selection rules is handled in the device policy specification.")
reg(stack, "slice-concept-layers.svg", "Slices over shared resources", "Logical networks with different behaviour",
    "Three slice bars stacked on a shared infrastructure bar, each with a different purpose.",
    [("Slice A: media streaming", "Needs steady throughput", "emph"), ("Slice B: industrial control", "Needs low delay and reliability", "emph"),
     ("Slice C: general data", "Best effort", "emph"), ("Shared infrastructure", "Radio, transport, computing", "zone")],
    foot="A device can use several slices; each is identified by an S-NSSAI.", row_h=48)
reg(flow, "slice-exposure-concept.svg", "Slice capabilities for applications", "An enablement server sits between applications and the network",
    "Application server calls a slice enablement server which uses management services and core exposure services.",
    [("Application server", "Wants slice behaviour.", "emph"), ("Slice enablement server", "Applies trigger and action policies."),
     ("Management and core services", "Management services, exposure, analytics, admission control."), ("Slice", "Adapted within agreed limits.", "ok")], per_row=4, bh=100)
reg(flow, "slice-replacement-flow.svg", "Slice replacement for a media flow", "As studied for media streaming",
    "Five steps: trigger, decision, move flows, check continuity and report.",
    [("Trigger", "Network or application asks for a change.", "emph"), ("Decision", "Policy picks the new slice."), ("Flow migration", "Flows move to the new slice."),
     ("Continuity", "Service keeps running."), ("Report", "Result goes to the requester.", "ok")], per_row=5, bh=100)
reg(flow, "edge-discovery-concept.svg", "Finding a nearby server", "Name resolution helps the device reach the edge",
    "A device asks for an address, a discovery function adds local information, and the device reaches a nearby application server.",
    [("Device", "Asks for the address of an application.", "emph"), ("Name lookup", "Passes through the discovery function."),
     ("Local answer", "Address of a nearby server."), ("Edge server", "Short data path.", "ok")], per_row=4, bh=96)
reg(cards, "edge-deployment-options.svg", "Where anchors and hosting can sit", "Cases covered by the edge specification",
    "Four boxes for non-roaming, local breakout roaming, home routed with breakout and local offloading with an intermediate session function.",
    [("Non-roaming", "Local anchor next to the edge host.", "node"), ("Local breakout", "Visited network offers the edge.", "node"),
     ("Home routed with breakout", "Breakout in the visited network.", "node"), ("Local offloading", "Intermediate session function selects the discovery function.", "emph")],
    cols=4, bh=108)
reg(cards, "edge-enabler-layer.svg", "The edge enabler layer", "Entities that support edge applications",
    "Four boxes: enabler client in the device, enabler server, configuration server and edge application server.",
    [("Enabler client", "In the device; talks to the servers.", "emph"), ("Configuration server", "Provides service provisioning information."),
     ("Enabler server", "Registration, discovery and exposure."), ("Edge application server", "Runs the application near the user.", "ok")], cols=4, bh=100)
reg(hub, "capif-roles.svg", "Roles in the common API framework", "One framework for many northbound interfaces",
    "A core function in the centre connected to the invoker, exposing, publishing, management and authorisation roles.",
    "CAPIF core function", ["API invoker", "API exposing function", "API publishing function", "API management function", "Resource owner function"])
reg(flow, "api-lifecycle-flow.svg", "The life of a northbound API", "From onboarding to logging",
    "Six steps: onboard, publish, discover, authorise, invoke and log.",
    [("Onboard", "Invoker registers.", "emph"), ("Publish", "Provider lists the interface."), ("Discover", "Invoker finds it."),
     ("Authorise", "Security method and token."), ("Invoke", "Call reaches the exposing function."), ("Log and charge", "Record and monitor.", "ok")], per_row=3, bh=88)
reg(stack, "exposure-layers.svg", "Exposure under one framework", "Layers that can use the common framework",
    "A stack: the common framework on top of core exposure, edge enabler layer, application enablers and management exposure.",
    [("Common API framework", "Onboarding, publishing, authorisation, logging", "emph"), ("Core exposure", "Network exposure function", "node"),
     ("Edge enabler layer", "Edge application support", "node"), ("Application enablers", "Service enabler architecture layer", "node"),
     ("Management exposure", "Management services for external consumers", "node")], row_h=44)
reg(cards, "mbs-delivery-modes.svg", "Broadcast and multicast", "Two ways to send once and reach many",
    "Two boxes: broadcast reaches all devices in an area and multicast reaches only devices that joined.",
    [("Broadcast", "No join needed. Everyone in the area who can receive gets the content.", "node"),
     ("Multicast", "Devices join a group. The network knows who is listening.", "emph")], cols=2, bh=104,
    foot="Content can also move between shared and individual delivery for a device.")
reg(flow, "mbs-session-states.svg", "A multicast session over time", "State model in outline",
    "Five states: created, announced, joined, active and released.",
    [("Created", "Session defined.", "emph"), ("Announced", "Service announcement."), ("Joined", "Devices join the group."), ("Active", "Content is delivered."), ("Released", "Session ends.", "ok")],
    per_row=5, bh=84)
# ------------------------------------------------------------------ ai
reg(ring, "ai-where-it-appears.svg", "Where AI appears", "Five places in the system",
    "A ring of five boxes around AI in 3GPP: radio, core analytics, application layer, management and services.",
    "AI in 3GPP", ["Radio", "Core analytics", "Application layer", "Management", "6G AI services"])
reg(cards, "ai-native-vs-5g-ai.svg", "AI in 5G and the 6G study view", "Add-on versus studied built-in",
    "Two boxes: in 5G AI is added to specific functions and services; the 6G studies list AI services and agents as requirement areas.",
    [("5G today", "Analytics service, enablement layer, lifecycle management and radio studies are added to functions.", "node"),
     ("6G study view", "AI services, agents, AI traffic and AI for the network are listed as requirements. No architecture is defined.", "emph")], cols=2, bh=112)
reg(converge, "ai-for-network-network-for-ai.svg", "Two directions", "AI for the network and the network for AI",
    "Two boxes feeding a centre box: AI for the network and the network for AI.",
    [("AI for the network", "Models run radio, mobility and operations."), ("Network for AI", "Connectivity and compute carry AI workloads.")],
    ("AI-native direction in the studies", "Requirement areas, not a design"))
reg(flow, "analytics-loop.svg", "The analytics loop", "From data to action",
    "Network functions feed an analytics function whose output goes to policy and management consumers.",
    [("Network functions", "Provide data.", "emph"), ("Collection", "Coordinated data collection."), ("Analytics function", "Statistics, predictions, accuracy."),
     ("Consumers", "Policy, management, applications.", "ok")], per_row=4, bh=92)
reg(flow, "ml-model-lifecycle.svg", "A model lifecycle", "Stages a model passes through",
    "Five stages: data, training, deployment, monitoring and update.",
    [("Data", "Collected under operator control.", "emph"), ("Training", "Central or federated."), ("Deployment", "Provisioned to consumers."), ("Monitoring", "Accuracy and feedback."), ("Update", "Retrain or retire.", "ok")],
    per_row=5, bh=92)
reg(flow, "ue-data-collection-concept.svg", "Device data collection", "Studied for model training on the device",
    "Device data goes over the user plane to a collection function under operator control and may be exposed to external servers.",
    [("Device data", "Measurements and reports.", "emph"), ("User plane path", "Over a data session."), ("Collection function", "Operator controls start, stop and content."), ("Exposure", "Authorised external servers.", "warn")],
    per_row=4, bh=100, foot="Study only. Roaming is not supported in the studied release.")
reg(cards, "aimle-architecture-concept.svg", "The AIMLE concept", "A shared enablement service for applications",
    "Four boxes: application client, AIMLE client, AIMLE server and ML model repository.",
    [("Application client", "Uses AI/ML features.", "node"), ("AIMLE client", "Registers, takes part in training or inference.", "emph"),
     ("AIMLE server", "Model, training and inference services.", "emph"), ("Model repository", "Stores and shares models.", "node")], cols=4, bh=100)
reg(flow, "federated-learning-concept.svg", "Federated learning", "Train where the data is, share only updates",
    "Clients train locally, send updates to a server, the server combines them and sends the improved model back.",
    [("Local training", "Each client uses its own data.", "emph"), ("Updates", "Only model updates are sent."), ("Combine", "Server aggregates."), ("New model", "Sent back to clients.", "ok")], per_row=4, bh=92)
reg(flow, "split-ai-pipeline.svg", "A split pipeline", "Parts of a model on different nodes",
    "A model split across the device, an edge relay and a server.",
    [("Device part", "First layers.", "emph"), ("Edge relay", "Middle part or relay."), ("Server part", "Final layers and result.", "ok")], per_row=3, bh=92)
reg(ring, "aiml-lifecycle-wheel.svg", "Lifecycle of a managed model", "Capabilities of the management system",
    "A ring of six lifecycle stages: train, test, emulate, deploy, infer and monitor.",
    "Model lifecycle", ["Train", "Test", "Emulate inference", "Deploy", "Infer", "Monitor"])
reg(cards, "training-locations.svg", "Where a model can be trained", "Four options covered by the studies",
    "Four boxes: the device, the radio node, the management system and an external server.",
    [("Device", "Device-side training with data collection."), ("Radio node", "Training and inference in the node."),
     ("Management system", "Training in management, inference in the node.", "emph"), ("External server", "Application-layer training.")], cols=4, bh=96)
reg(cards, "ai-service-agent-concept.svg", "Agents, AI services and computing services", "Terms from the use case study",
    "Boxes for an AI agent, an AI service, a computing service and the operator-controlled hosting environment.",
    [("AI agent", "Acts for someone to reach a goal.", "emph"), ("6G AI service", "Training, management or inference offered by the system."),
     ("6G computing service", "Uses computing resources."), ("Service hosting environment", "Operator-controlled place for hosted services.", "zone")],
    cols=4, bh=108, foot="Mentioning an AI agent does not imply an architecture.")
reg(flow, "intent-negotiation-flow.svg", "Intent negotiation", "A requirement area for network AI agents",
    "Five steps: intent sent, sender authorised, intent translated, feasibility checked and negotiated.",
    [("Intent sent", "From a subscriber or third party.", "emph"), ("Authorise", "Check the sender."), ("Translate", "Into services and performance needs."),
     ("Feasibility", "Can it be met?"), ("Negotiate", "Agree with the user.", "ok")], per_row=5, bh=100)
reg(cards, "ims-ai-services.svg", "AI features in IMS", "Examples listed in the use case study",
    "Three boxes: assistant, AI call answering and accessibility enhancement.",
    [("Assistant", "Customisable per user; can invoke network capabilities.", "emph"), ("AI call answering", "Answers when the user is unavailable and summarises.", "node"),
     ("Accessibility", "Audio and video enhancement, including emergency communication.", "node")], cols=3, bh=104, foot="Whether IMS is involved is open until the normative stage.")
# ------------------------------------------------------------------ management
reg(hub, "management-map.svg", "Management topics around the service building block", "Where each page fits",
    "A centre box for management services connected to intent, loops, digital twin, models, provisioning and measurements.",
    "Management services", ["Intent", "Closed loops and SON", "Digital twin", "Resource models", "Provisioning", "Performance, fault, trace"])
reg(flow, "intent-lifecycle.svg", "Intent lifecycle", "Create, handle and report",
    "Five steps: express, translate, fulfil, report and adjust.",
    [("Express", "Goal and limits.", "emph"), ("Translate", "Into management actions."), ("Fulfil", "Loop applies and checks."), ("Report", "Status to the owner."), ("Adjust or end", "Update or remove.", "ok")],
    per_row=5, bh=92)
reg(cards, "intent-structure.svg", "Parts of an intent", "Content model in plain words",
    "Four boxes: expectation, targets, objects and context.",
    [("Expectation", "The outcome that is wanted.", "emph"), ("Targets", "Measurable values to reach."), ("Objects", "What it applies to."), ("Context", "Situation in which it holds.")], cols=4, bh=96)
reg(flow, "intent-decomposition.svg", "Decomposing an intent", "Handling pieces separately",
    "An intent is split into smaller intents, handled and traced back.",
    [("Intent", "Received by a handler.", "emph"), ("Decompose", "Smaller intents."), ("Handle", "Own or other handlers."), ("Trace", "Link results back.", "ok")], per_row=4, bh=92)
reg(ring, "autonomy-building-blocks.svg", "Building blocks of automation", "These exist in 3GPP specifications",
    "A ring of five blocks around a loop: analytics, intent, closed loops, SON and digital twin.",
    "Control loop", ["Analytics (MDA)", "Intent", "Closed control loops", "SON functions", "Digital twin"])
reg(flow, "control-loop-concept.svg", "A control loop", "Monitor, analyse, decide, execute",
    "Four steps in a loop, with an optional check on a digital twin before execution.",
    [("Monitor", "Collect data.", "emph"), ("Analyse", "Find the situation."), ("Decide", "Choose an action."), ("Execute", "Apply it; optionally test on a twin first.", "ok")], per_row=4, bh=96)
reg(flow, "ccl-steps.svg", "Steps of a closed control loop", "As described in the loop specification",
    "Four steps and five supporting topics: composition, monitoring, usage, conflict management and escalation.",
    [("Monitoring", "Data collection.", "emph"), ("Analysis", "Interpret data."), ("Decision", "Select action."), ("Execution", "Apply change.", "ok")], per_row=4, bh=92,
    foot="Also defined: dynamic composition, performance monitoring, conflict management and escalation.")
reg(cards, "son-use-cases.svg", "Examples of automated radio tasks", "From the SON specification",
    "Eight boxes: self-establishment, random access, mobility robustness, neighbour relations, cell identity, load balancing, capacity and coverage, slice resources.",
    [("Self-establishment", "New radio node."), ("Random access", "Optimisation."), ("Mobility robustness", "Handover tuning."), ("Neighbour relations", "Automatic management."),
     ("Cell identity", "Configuration."), ("Load balancing", "Spread traffic."), ("Capacity and coverage", "Centralised tuning."), ("Slice resources", "Radio resource share.", "emph")], cols=4, bh=84)
reg(flow, "mda-in-loop.svg", "Analytics inside a management loop", "Output feeds the decision step",
    "Management data goes to analytics, whose output goes to the decision step and the loop.",
    [("Management data", "Alarms, measurements.", "emph"), ("MDA", "Analyses and recommends."), ("Decision", "Consumer chooses."), ("Action", "Executed by the loop.", "ok")], per_row=4, bh=92)
reg(flow, "ndt-concept.svg", "A network and its twin", "Test before you touch the live network",
    "A live network is synchronised with a digital twin; the twin runs what-if jobs and returns reports.",
    [("Live network", "Real behaviour.", "emph"), ("Synchronise", "Twin follows the network."), ("Twin job", "What-if run."), ("Report", "Result for the consumer.", "ok")], per_row=4, bh=92)
reg(flow, "ndt-job-states.svg", "States of a twin job", "Life of one job",
    "Five states: created, configured, active, reporting and ended.",
    [("Created", "Job defined.", "emph"), ("Configured", "Parameters set."), ("Active", "Twin runs."), ("Reporting", "Results delivered."), ("Ended", "Job stopped.", "ok")], per_row=5, bh=84)
reg(cards, "ndt-use-cases.svg", "What twins support", "Named in the management specification",
    "Three boxes: automation, verification and data generation.",
    [("Network automation", "Test a decision first.", "emph"), ("Verification", "Check a planned change."), ("Data generation", "Create data when real data is scarce.")], cols=3, bh=96)
reg(flow, "mns-producer-consumer.svg", "Producers and consumers", "Management services in outline",
    "A consumer discovers a producer through a registry, calls a service and receives notifications.",
    [("Consumer", "Needs a management capability.", "emph"), ("Registry", "Finds the producer."), ("Producer", "Offers the service."), ("Notifications", "Reliable events back.", "ok")], per_row=4, bh=92)
reg(cards, "sbma-building-blocks.svg", "SBMA building blocks", "Five capabilities",
    "Five boxes: heartbeat, discovery, management data, file management and notifications.",
    [("Heartbeat", "Detect failure."), ("Discovery", "Registry of services."), ("Management data", "Produce, store, discover."), ("File management", "Transfer and retrieval."), ("Notifications", "Reliable transfer.", "emph")],
    cols=5, bh=96)
reg(flow, "message-bus-concept.svg", "A message bus for management data", "Studied for streaming and events",
    "Producers publish data, alarms and inventory to a bus and consumers subscribe.",
    [("Producers", "Network elements, functions.", "emph"), ("Message bus", "Streaming data, alarms, inventory."), ("Consumers", "Analytics and management.", "ok")], per_row=3, bh=92)
reg(cards, "is-vs-solution-set.svg", "Model levels", "One model, several encodings",
    "Three boxes: stage 1 requirements, stage 2 information service and stage 3 solution sets.",
    [("Requirements", "What must be managed.", "node"), ("Information service", "Abstract model of objects.", "emph"), ("Solution sets", "OpenAPI, YANG and legacy encodings.", "node")], cols=3, bh=100)
reg(stack, "nrm-containment-concept.svg", "Containment and naming", "Objects sit in a tree",
    "A stack showing a network, a managed element, a function and a cell nested one inside the other.",
    [("Subnetwork", "Top of the tree", "node"), ("Managed element", "A node or function", "node"), ("Function", "Radio or core function", "emph"), ("Cell or session object", "Leaf with attributes", "node")],
    foot="Each object has a unique name made from its path.", row_h=46)
reg(matrix, "spec-family-map-management.svg", "Which model covers what", "Specification families",
    "A matrix of model families against radio, core, slices and generic scope.",
    ["Generic model", "5G model", "4G radio model", "Modelling rules"], ["Radio", "Core", "Slices", "Common"],
    [["", "", "", "yes"], ["yes", "yes", "yes", ""], ["yes", "", "", ""], ["", "", "", "yes"]], label_w=240)
reg(flow, "nsi-lifecycle.svg", "Slice instance lifecycle", "Provisioning steps",
    "Six states: feasibility, allocated, active, modified, inactive and deallocated.",
    [("Feasibility", "Check and reserve.", "emph"), ("Allocate", "Create instance."), ("Activate", "In service."), ("Modify", "Change settings."), ("Deactivate", "Out of service."), ("Deallocate", "Remove.", "ok")],
    per_row=3, bh=84)
reg(flow, "plug-and-connect-flow.svg", "Plug and connect", "A new element gets into service",
    "Four steps: obtain IP configuration, enrol a certificate, secure connection and fetch software and configuration.",
    [("Power up", "Element obtains IP configuration.", "emph"), ("Certificate", "Enrolment."), ("Secure link", "To the operator network."), ("Software", "Configuration is fetched.", "ok")], per_row=4, bh=96)
reg(flow, "rbac-concept.svg", "Role-based access control", "Identity, role and rule",
    "Identities map to roles and roles map to access rules for management services.",
    [("Identity", "Person or machine.", "emph"), ("Role", "Set of permissions."), ("Access rule", "Which service, which operation."), ("Decision", "Allow or deny.", "ok")], per_row=4, bh=92)
reg(flow, "pm-measurement-flow.svg", "Performance measurement flow", "From job to threshold",
    "Create a job, collect data, report by file or stream and monitor thresholds.",
    [("Create job", "Consumer sets scope.", "emph"), ("Collect", "Measurements gathered."), ("Report", "File or stream."), ("Thresholds", "Alert on crossing.", "ok")], per_row=4, bh=92)
reg(stack, "kpi-hierarchy.svg", "From counters to KPIs", "Measurements build indicators",
    "A stack: KPIs on top of measurements on top of counters.",
    [("End-to-end KPIs", "For network and slices", "emph"), ("Measurements", "By function and family", "node"), ("Counters", "Raw events and values", "node")],
    foot="Per-device measurements add detail to counters aggregated by cell.", row_h=52)
reg(flow, "trace-activation-concept.svg", "Trace activation", "Management-based or signalling-based",
    "Activation reaches the elements, which record, and records are delivered with a level of detail.",
    [("Activate", "From management or signalling.", "emph"), ("Elements record", "Core and radio functions."), ("Detail level", "Minimum, medium or maximum."), ("Deliver", "File or stream.", "ok")], per_row=4, bh=96)
# ------------------------------------------------------------------ charging
reg(cards, "charging-modes.svg", "Three charging modes", "Offline, online and converged",
    "Three boxes: offline charging, online charging and converged charging with their main functions.",
    [("Offline", "Records after use. Trigger, data function, gateway function.", "node"), ("Online", "Credit checked in real time. Credit control, balance management, rating.", "node"),
     ("Converged", "One charging system does both. CHF with balance, rating and gateway.", "emph")], cols=3, bh=112)
reg(flow, "chf-in-sba.svg", "The charging function in the core", "Consumers send requests",
    "Network functions with a charging trigger send requests to the charging function and receive grants.",
    [("Network function", "Contains a trigger.", "emph"), ("Charging request", "Over Nchf."), ("CHF", "Grants quota and records usage."), ("Record", "Charging data record to billing.", "ok")], per_row=4, bh=92)
reg(flow, "charging-triggers.svg", "Triggers in a data session", "Events that lead to charging",
    "Session events trigger charging requests that carry usage per rating group.",
    [("Session event", "Start, change, end.", "emph"), ("Trigger", "Defined by rules and profile."), ("Request", "Usage per rating group."), ("Quota or record", "Grant or record created.", "ok")], per_row=4, bh=96)
reg(flow, "slice-charging-concept.svg", "Slice charging", "Consumer and business charging functions",
    "A consumer charging function reports slice usage to a business charging function.",
    [("Slice usage", "Seen by the mobility function.", "emph"), ("Consumer CHF", "Collects usage."), ("Business CHF", "Charges the slice customer.", "ok")], per_row=3, bh=92)
reg(flow, "ims-charging-concept.svg", "IMS charging", "Correlation joins records",
    "IMS nodes send charging requests with identifiers so records can be joined.",
    [("IMS nodes", "Call control, servers, gateways.", "emph"), ("Identifiers", "Charging identifier, related identifier."), ("Charging function", "Online or offline."), ("Joined records", "One view of the session.", "ok")], per_row=4, bh=100)
reg(flow, "api-charging-concept.svg", "API charging", "Exposure function and framework core function",
    "An application calls an exposed API and the exposure function sends charging requests to the charging function.",
    [("Application", "Calls an API.", "emph"), ("Exposure function", "Serves the call."), ("Charging request", "Over Nchf or older interface."), ("Record", "API usage recorded.", "ok")], per_row=4, bh=96)
reg(flow, "sensing-charging-concept.svg", "Charging for sensing", "Studied events",
    "A sensing request, result and cancellation each lead to charging events.",
    [("Request", "Sensing service asked.", "emph"), ("Performance", "Quality targets."), ("Result and data", "Delivered to consumer."), ("Cancel", "Request withdrawn.", "warn")], per_row=4, bh=92, foot="Study only. Requirements and solutions are alternatives.")
reg(flow, "roaming-charging-failure.svg", "Roaming charging failure", "Store and deliver later",
    "A failure between charging functions causes the request to be stored and delivered later, with an unknown session indication when needed.",
    [("Visited side", "Sends a charging request.", "emph"), ("Failure", "Link or function down.", "warn"), ("Store", "Request kept."), ("Deliver later", "Home side replies or flags unknown session.", "ok")], per_row=4, bh=100)
# ------------------------------------------------------------------ security
reg(cards, "security-spec-map.svg", "Security specification families", "As found in the supplied set",
    "Four boxes: architecture and procedures, assurance specifications, algorithm sets and study reports.",
    [("Architecture", "TS 33.501, events handling, network domain security.", "emph"), ("Assurance", "General catalogue and product class specifications."),
     ("Algorithms", "Three 256-bit sets in TS 35.240 to 35.248."), ("Studies", "Best practice, AEAD, post-quantum, new services.")], cols=4, bh=110)
reg(cards, "security-domains.svg", "Entities with security requirements", "Listed in the architecture specification",
    "Boxes for the device, base stations, access function, subscriber data function, authentication server and slice authentication function.",
    [("Device", "Credentials and algorithms."), ("Base station", "Radio protection."), ("Access and mobility function", "Security anchor role.", "emph"),
     ("Subscriber data function", "Identifier deconcealment."), ("Authentication server", "Primary authentication."), ("Slice authentication function", "Per-slice checks.")], cols=3, bh=76)
reg(flow, "key-hierarchy-concept.svg", "A key hierarchy", "Keys derived step by step",
    "A long-term credential leads to anchor keys, then to keys for signalling and user data.",
    [("Long-term credential", "In device and home network.", "emph"), ("Anchor keys", "Derived after authentication."), ("Access keys", "Radio and non-access signalling."), ("User data keys", "Protect the user plane.", "ok")], per_row=4, bh=100)
reg(flow, "sba-token-flow.svg", "Token flow in the core", "Authorised service calls",
    "A consumer asks the repository for a token and presents it to the producer over a protected connection.",
    [("Consumer", "Needs a service.", "emph"), ("Repository", "Issues a token."), ("Producer", "Checks token and audience."), ("Protected call", "TLS and token.", "ok")], per_row=4, bh=92)
reg(flow, "secam-flow.svg", "The assurance scheme", "Roles and steps",
    "A specification defines tests, an evaluation checks a product, and an operator accepts the output.",
    [("SCAS", "Requirements and tests for a class.", "emph"), ("Evaluation", "Product tested by an accredited party."), ("Output", "Evidence and results."), ("Acceptance", "Operator decides.", "ok")], per_row=4, bh=100)
reg(cards, "scas-structure.svg", "Structure of a SCAS", "Written as three parts",
    "Three boxes: product class description, security problem definition and security requirements with tests.",
    [("Product class description", "Which network product and its critical assets."), ("Security problem", "Threats and security objectives.", "emph"), ("Requirements and tests", "Functional, hardening, vulnerability testing.")], cols=3, bh=100)
reg(cards, "product-class-map.svg", "Product classes", "Grouped as in the assurance family",
    "Boxes for radio, core functions, interconnect, IMS and femto product classes.",
    [("Radio", "4G base station, 5G base station, split base station."), ("Core functions", "Access, session, user plane, data, repository, exposure, analytics."),
     ("Interconnect", "Edge protection proxy."), ("IMS", "IMS product classes."), ("Femto", "Femto and its gateway."), ("4G core", "Control node (MME).")], cols=3, bh=84)
reg(cards, "crypto-three-sets.svg", "Three 256-bit algorithm sets", "One naming pattern, three cores",
    "Three boxes for the Snow 5G, AES and ZUC based sets with their function names.",
    [("Snow 5G based", "256-NEA4, 256-NIA4, 256-NCA4.", "node"), ("AES based", "256-NEA5, 256-NIA5, 256-NCA5.", "node"), ("ZUC based", "256-NEA6, 256-NIA6, 256-NCA6.", "node")],
    cols=3, bh=96, foot="Each uses a 256-bit key and a 128-bit initial value.")
reg(matrix, "document-structure-3x3.svg", "Three sets, three documents", "Document structure",
    "A grid of three algorithm sets against algorithm, implementation test data and conformance test data documents.",
    ["Snow 5G set", "AES set", "ZUC set"], ["Algorithm", "Implementation data", "Conformance data"],
    [["35.240", "35.241", "35.242"], ["35.243", "35.244", "35.245"], ["35.246", "35.247", "35.248"]], label_w=240)
reg(flow, "aead-concept.svg", "Authenticated encryption", "One operation, two protections",
    "Message and associated data enter one operation that produces ciphertext and a tag.",
    [("Message", "Data to protect.", "emph"), ("Associated data", "Headers, not encrypted."), ("AEAD operation", "Key and nonce."), ("Ciphertext and tag", "Confidential and verified.", "ok")], per_row=4, bh=96)
reg(flow, "pqc-transition-concept.svg", "A post-quantum transition", "From classic to post-quantum",
    "Three stages: classic algorithms, hybrid use of classic and post-quantum, and standalone post-quantum.",
    [("Classic", "Today's public-key methods.", "emph"), ("Hybrid", "Classic and post-quantum together."), ("Standalone", "Post-quantum only.", "ok")], per_row=3, bh=96,
    foot="Study only. No dates or algorithm choices are in the supplied set.")
reg(flow, "suci-concept.svg", "Concealed identifier", "Hide the permanent identifier",
    "The device conceals its permanent identifier, the network passes the concealed identifier and the home network reveals it.",
    [("Device", "Conceals the permanent identifier.", "emph"), ("Serving network", "Sees only the concealed form."), ("Home network", "Deconceals it.", "ok")], per_row=3, bh=96)
reg(cards, "security-cprs-map.svg", "Security requirement themes", "From the use case study",
    "Six boxes: identity privacy, quantum protection, cryptographic agility, false base station, flexible per-subscriber security and digital identity anchor.",
    [("Identity privacy", ""), ("Quantum protection", ""), ("Cryptographic agility", ""), ("False base station", ""), ("Flexible security per subscriber", ""), ("Digital identity anchor", "")],
    cols=3, bh=70, foot="Potential requirements in a study; not a design.")
reg(cards, "new-service-threat-map.svg", "Threat areas for new services", "From the study reports",
    "Four boxes: AI/ML data collection, AI/ML model access, multipath transport and new node types.",
    [("AI/ML data collection", "Device connection and exposure."), ("Model access", "Authorisation of clients."), ("Multipath transport", "Pre-shared key option."), ("New nodes", "Backhaul nodes and femto.")], cols=4, bh=96)
reg(flow, "wab-security-concept.svg", "Wireless backhaul node security", "Four key issues",
    "A mobile backhaul node linked to a donor with threats on the management link, compromised nodes, interfaces and control plane.",
    [("Management link", "Protect configuration data.", "warn"), ("Compromised node", "Limit the impact."), ("Interfaces", "Secure N2, N3, Xn."), ("Control plane", "Over backhaul sessions.")], per_row=4, bh=96)
reg(flow, "femto-security-concept.svg", "NR femto security", "Elements of the architecture",
    "A femto device authenticates to a security gateway, with hosting party authentication and a local user plane function.",
    [("Femto device", "Certificate authentication.", "emph"), ("Security gateway", "Protects backhaul."), ("Hosting party", "Authenticated."), ("Local user plane", "Local access protected.")], per_row=4, bh=96)
