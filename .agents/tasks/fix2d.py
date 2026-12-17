ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards\content\\"
E = [
 ("network-slicing", "A slice instance is a set of network function instances and resources, including control and user plane functions, that together deliver an agreed behaviour.",
  "A slice instance bundles the function instances and resources, on the control and user side, that together give an agreed behaviour."),
 ("nwdaf-network-analytics", "labels for supervised training, and ML model accuracy information. [Federated learning]",
  "labels that state the goal of supervised training, and accuracy figures for models. [Federated learning]"),
 ("network-digital-twin", "is a virtual replica of part of a mobile network. Operators", "is a software copy of one section of a mobile network. Operators"),
 ("network-digital-twin", "An NDT must model network behaviour well enough that its answers approximate the real network.", "A twin has to reproduce behaviour closely enough that its answers stay near what the real network would do."),
 ("network-digital-twin", "Its glossary defines the twin as a virtual replica of part of a mobile network used for emulation or simulation.", "Its terminology clause describes the twin as a stand-in for part of a mobile network, used to emulate or simulate it."),
 ("network-digital-twin", "it only requires that the twin models behaviour well enough for its results to approximate the real network.", "it only expects the twin to follow real behaviour closely enough for its results to be useful."),
 ("network-digital-twin", "- A twin is a managed virtual replica that supports", "- A twin is a managed software copy that supports"),
 ("security-for-new-services", "The report has a single key issue, six candidate solutions and a conclusion, builds on the server authentication already in TS 33.501, and says it shall not be implemented.",
  "The report poses one key issue and weighs six candidate solutions before concluding. It builds on the server authentication already in TS 33.501 and states that it is not meant to be implemented."),
 ("ims-and-api-charging", "and each has use cases, key issues, solutions, an evaluation and a conclusion.", "and each moves from use cases through key issues and proposed solutions to an assessment and a closing conclusion."),
 ("ims-and-api-charging", "the study assesses charging for this multi-provider framework.", "the study looks at how charging should work across such cooperating providers."),
]
for slug, old, new in E:
    p = ROOT + slug + ".md"
    t = open(p, encoding="utf8").read()
    if old not in t:
        print("NOT FOUND", slug, old[:50]); continue
    open(p, "w", encoding="utf8", newline="\n").write(t.replace(old, new, 1))
print("ok")
