import re
B2 = ("core ai-and-analytics ai-native-6g nf-service-apis policy-control-and-ursp network-slicing edge-computing "
      "capif-and-exposure multicast-broadcast-services nwdaf-network-analytics aiml-enablement-layer ai-ml-management "
      "6g-ai-agents-and-services management intent-management autonomous-networks closed-loops-sons-and-analytics "
      "network-digital-twin sbma-management-architecture network-resource-models provisioning-slices-onboarding "
      "performance-fault-and-trace charging-architecture 5g-converged-charging ims-and-api-charging "
      "charging-for-new-services security 5g-security-architecture security-assurance-scas crypto-256bit-algorithms "
      "pqc-and-6g-security security-for-new-services").split()
n = 0
for s in B2:
    t = open("content/" + s + ".md", encoding="utf8").read()
    im = re.findall(r"\]\(images/([^ )]+)", t)
    n += len(im)
    print(s, " ".join(im))
print(n)
