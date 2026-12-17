import re, os, io
ROOT = r"c:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards"
G = "glossary.html#g-"
R = {
 "start-here": [("A study report explores options and records targets.", f"A study report ([TR]({G}tr-ts)) explores options and records targets.")],
 "foundations": [("sets the global framework for IMT-2030.", f"sets the global framework for [IMT-2030]({G}itu-r-imt-2030)."),
                 ("a report on 6G radio scenarios", f"a report on [6G radio]({G}6gr) scenarios")],
 "3gpp-releases-and-specs": [("Technical Specification Groups. In the supplied", f"[Technical Specification Groups]({G}tsg). In the supplied"),
                 ("describes features in three stages.", f"describes features in three [stages]({G}stage-1-2-3)."),
                 ("A Technical Report, shown as TR,", f"A Technical Report, shown as [TR]({G}tr-ts),")],
 "6g-timeline": [("A leading 20 means Release 20", f"A leading 20 means [Release]({G}release-rel-nn) 20"),
                 ("The radio study, TR 38.914, started", f"The radio study, [TR]({G}tr-ts) 38.914, started"),
                 ("Several stage 1 service specifications", f"Several [stage 1]({G}stage-1-2-3) service specifications")],
 "standardization": [("The radio group (TSG RAN)", f"The radio group ([TSG]({G}tsg) RAN)"),
                 ("ends in a technical report.", f"ends in a technical report ([TR]({G}tr-ts)).")],
 "6g-usage-scenarios": [("a Network Digital Twin is a virtual replica", f"a [Network Digital Twin]({G}network-digital-twin-ndt) is a virtual replica"),
                 ("integrated sensing and communication has 27", f"[integrated sensing and communication]({G}isac) has 27")],
 "6g-kpis-and-targets": [("User plane latency has two classes", f"User plane [latency]({G}latency) has two classes"),
                 ("Horizontal positioning accuracy at", f"Horizontal [positioning accuracy]({G}positioning-accuracy) at"),
                 ("For energy, the study measures", "For [energy](energy-and-sustainability.html), the study measures")],
 "6g-deployment-scenarios": [("and non-terrestrial networks.", f"and [non-terrestrial networks]({G}ntn)."),
                 ("When you read a target on the", f"When you read a [KPI]({G}kpi) target on the")],
 "6g-migration-and-interworking": [("IMS multimedia telephony,", f"[IMS]({G}ims) multimedia telephony,"),
                 ("emergency services, public warning,", f"emergency services, [public warning]({G}pws),")],
 "service-requirements-baseline": [("Stage 1 specifications describe services", f"[Stage 1]({G}stage-1-2-3) specifications describe services")],
 "architecture": [("The user plane forwards and anchors data.", f"The user plane (the [UPF]({G}upf) role) forwards and anchors data.")],
 "6g-architecture-requirements": [("exposure of 6G System Data must not", f"exposure of [6G System Data]({G}6g-system-data) must not")],
 "epc-4g-baseline": [("shows the modern counterparts.", f"shows the modern counterparts such as the [AMF]({G}amf).")],
 "nr-ue-rf": [("Receiver chapters set the weakest", f"Receiver chapters (see [OTA]({G}ota) for over-the-air measurement) set the weakest")],
 "nr-radio-feature-families": [("A device connected to two nodes:", f"A device connected to two nodes (see [EN-DC]({G}en-dc)):")],
 "lte-radio-baseline": [("coexist with narrowband IoT, eMTC and LTE carriers up to 20 MHz", f"coexist with [narrowband IoT]({G}nb-iot), eMTC and LTE carriers up to 20 MHz"),
                 ("## Terms\n", "## Terms\n\nBecause LTE is the 4G radio, readers coming from the 5G side can map each section here to its NR counterpart on the linked pages. ")],
 "ue-conformance-testing": [("The RRM requirements the tests check", f"The [RRM]({G}rrm) requirements the tests check"),
                 ("it applies equally to base stations; see [base station radio requirements](nr-base-station-rf.html).", "it applies equally to base stations; see [base station radio requirements](nr-base-station-rf.html) and the [radio feature families](nr-radio-feature-families.html) map.")],
 "energy-saving-architecture": [("builds on the energy information function in the core", f"builds on the energy information function ([EIF]({G}eif)) in the core"),
                 ("defines an energy efficiency KPI framework", f"defines an [energy efficiency]({G}energy-efficiency) KPI framework")],
 "nr-rrm": [("# NR radio resource management requirements", "# NR radio resource management")],
}
errs = []
for slug, reps in R.items():
    p = ROOT + "\\content\\" + slug + ".md"
    t = open(p, encoding="utf8").read()
    for old, new in reps:
        if old not in t:
            errs.append((slug, old))
        else:
            t = t.replace(old, new, 1)
    open(p, "w", encoding="utf8", newline="\n").write(t)
# lengthen short alt texts using the svg title
cont = ROOT + "\\content\\"
pat = re.compile(r'!\[([^\]]*)\]\(images/([^ )]+)( "[^"]*")?\)')
for fn in os.listdir(cont):
    p = cont + fn
    t = open(p, encoding="utf8").read()
    def sub(m):
        alt, img, cap = m.group(1), m.group(2), m.group(3) or ""
        if len(alt) >= 80:
            return m.group(0)
        svg = open(ROOT + "\\images\\" + img, encoding="utf8").read()
        ti = re.search(r'<title id="t">([^<]*)</title>', svg).group(1)
        alt2 = alt.rstrip(".") + ". This is an original telcodex.io diagram titled " + ti + "."
        if len(alt2) > 200:
            alt2 = alt2[:197] + "..."
        return f"![{alt2}](images/{img}{cap})"
    t2 = pat.sub(sub, t)
    if t2 != t:
        open(p, "w", encoding="utf8", newline="\n").write(t2)
print("errors:", errs)
