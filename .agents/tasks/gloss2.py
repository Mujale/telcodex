import re
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
p = ROOT + r"\glossary.md"
t = open(p, encoding="utf8").read()
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
have = {slug(m) for m in re.findall(r"^- \*\*(.+?)\*\*", t, re.M)}
TERMS = [
 ("Core, exposure and edge", [
  ("SCP", "Service communication proxy: a core function that helps network functions reach each other through indirect communication."),
  ("SEPP", "Security edge protection proxy: the function at the edge of an operator network that protects signalling exchanged with other operators."),
  ("UDSF", "Unstructured data storage function: a core function where other functions can store data of their own format and run timers."),
  ("NSSF", "Network slice selection function: the core function that helps choose which slices serve a device."),
  ("AUSF", "Authentication server function: the core function that carries out primary authentication with the home network."),
  ("5G-EIR", "5G equipment identity register: an optional core function that checks whether a device identity is allowed."),
  ("UCMF", "UE radio capability management function: stores a dictionary that maps radio capability identifiers to the capabilities themselves."),
  ("AAnF", "AKMA anchor function: stores key material for authentication and key management for applications and provides application keys."),
  ("BSF", "Binding support function: helps find which policy function serves a given session."),
  ("PFD", "Packet flow description: a description of an application's traffic that the session side can use to recognise it."),
  ("NIDD", "Non-IP data delivery: sending data that is not IP packets between a device and an application through the core."),
  ("EASDF", "Edge application server discovery function: takes part in name resolution so that a device is directed to a nearby edge server."),
  ("EES / ECS / EEC", "Edge enabler server, edge configuration server and edge enabler client: the entities of the application-layer edge enabler architecture."),
  ("CAPIF", "Common API framework: a shared way to publish, discover and authorise northbound service interfaces."),
  ("API invoker", "The application or function that calls a northbound service interface in the common API framework."),
  ("AEF", "API exposing function: hosts service interfaces and enforces access rules when they are called."),
  ("MBS", "Multicast and broadcast services: sending the same content once so that many devices can receive it."),
  ("TMGI", "Temporary mobile group identity: an identifier for a multicast or broadcast session."),
  ("URSP", "UE route selection policy: rules in the device that map traffic to a session, slice or access type."),
  ("PCC", "Policy and charging control: the rules that tie traffic to quality and charging treatment."),
  ("Network slice", "A logical network with its own capabilities, built on shared infrastructure."),
  ("S-NSSAI", "Single network slice selection assistance information: the identifier of a slice."),
  ("NSI / NSSI", "Network slice instance and network slice subnet instance: the deployed slice and its parts."),
 ]),
 ("AI, analytics and management", [
  ("Intent", "A statement of expectations, goals and constraints that does not say how to achieve them."),
  ("AI agent", "An automated intelligent entity that works toward a goal on behalf of another entity, as the use case study defines it."),
  ("AIMLE", "AI/ML enablement service: an application-layer service for model handling, training and inference."),
  ("ADAE", "Application data analytics enablement: an application-layer service that produces analytics about applications."),
  ("Federated learning", "Training a model on several clients that keep their data locally and share only model updates."),
  ("HFL", "Horizontal federated learning: federated learning where clients hold different samples of the same kind of data."),
  ("MnS", "Management service: a management capability that a producer offers to authorised consumers."),
  ("SBMA", "Service-based management architecture: management organised as services offered by producers to consumers."),
  ("NRM", "Network resource model: the information model that describes managed objects and their attributes."),
  ("Solution set", "A concrete encoding of an information model, such as OpenAPI or YANG."),
  ("CCL", "Closed control loop: a management function that monitors, analyses, decides and executes without human involvement."),
  ("SON", "Self-organising network: automated functions that configure and optimise the radio network."),
  ("MRO", "Mobility robustness optimisation: automatic tuning of handover settings to reduce failures."),
  ("ANR", "Automatic neighbour relation: automatic management of the list of neighbouring cells."),
  ("MDA", "Management data analytics: analysis of management data that produces recommendations for a management consumer."),
  ("RBAC", "Role-based access control: permissions are given to roles, and roles are assigned to identities."),
  ("Plug and connect", "The procedure by which a newly powered-up network element obtains connectivity and connects to its management system."),
  ("MDT", "Minimisation of drive tests: collecting measurements from ordinary devices instead of dedicated test drives."),
  ("Trace", "Recording the activity of a particular subscriber or piece of equipment across network elements."),
 ]),
 ("Charging", [
  ("CHF", "Charging function: the service-based function that handles online and offline charging in the 5G core."),
  ("CTF", "Charging trigger function: the part of a network function that generates charging requests."),
  ("CDR", "Charging data record: a record of usage produced for billing."),
  ("Offline charging", "Charging in which usage records are collected and processed after the service was used."),
  ("Converged charging", "Charging in which one system handles both real-time credit control and records."),
  ("Rating group", "An identifier that groups traffic so that it is charged in the same way."),
 ]),
 ("Security", [
  ("SECAM", "Security assurance methodology: the scheme for evaluating the security of 3GPP network products."),
  ("SCAS", "Security assurance specification: requirements and test cases for one class of network product."),
  ("NPCD", "Network product class description: the part of a security assurance specification that describes the product class."),
  ("STRIDE", "A threat classification approach used for the threat catalogue of security assurance."),
  ("AKA", "Authentication and key agreement: the procedure by which a device and the network authenticate each other and derive keys."),
  ("5G AKA", "One of the two primary authentication methods of the 5G system."),
  ("SUPI", "Subscription permanent identifier: the permanent identity of a subscriber."),
  ("SUCI", "Subscription concealed identifier: the concealed form of the permanent identifier sent over the radio."),
  ("IPUPS", "Inter-PLMN user plane security: protection of user plane traffic between networks of different operators."),
  ("NDS/IP", "Network domain security for IP: protection of signalling between network elements using IP security."),
  ("TEID", "Tunnel endpoint identifier: identifies one end of a user plane tunnel."),
  ("NEA / NIA / NCA", "Naming of encryption, integrity and combined authenticated encryption algorithms."),
  ("AEAD", "Authenticated encryption with associated data: one operation that provides confidentiality and integrity."),
  ("PQC", "Post-quantum cryptography: methods intended to remain secure against quantum computers."),
  ("MIKEY-SAKKE", "A key management method that uses identity-based cryptography; examined in the post-quantum study."),
  ("WAB", "Wireless access backhaul: using a wireless node to provide backhaul for radio access."),
  ("Femto", "A small radio node installed at customer premises that connects over broadband backhaul."),
  ("SeGW", "Security gateway: terminates protected tunnels between a network and nodes outside the operator domain."),
 ]),
]
out = ["", "## Core, AI, management, charging and security terms", ""]
skipped = []
for cat, items in TERMS:
    for term, d in items:
        if slug(term) in have:
            skipped.append(term)
            continue
        have.add(slug(term))
        out.append(f"- **{term}** — {d}")
open(p, "a", encoding="utf8", newline="\n").write("\n".join(out) + "\n")
print("added", sum(len(i) for _, i in TERMS) - len(skipped), "skipped", skipped)
