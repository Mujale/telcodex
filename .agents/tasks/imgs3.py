import re, os, sys
S = """ntn-3gpp tn-ntn-integration ntn-radio-requirements gnss-resilient-ntn satellite-service-scenarios satellite-voice-security-charging
isac isac-explained isac-service-requirements isac-architecture isac-security-privacy-charging positioning-and-location
ambient-iot aiot-architecture aiot-radio-study aiot-security-and-data small-data-and-personal-iot
ims-voice-messaging ims-architecture-and-security ims-restoration mmtel-and-media-handling sms-and-messaging
verticals mission-critical-services v2x-services prose-and-relays uas-and-drones seal-and-application-enablement
media-and-xr 5g-media-streaming real-time-communication xr-and-immersive-media avatars-and-codecs""".split()
need = {}
for s in S:
    t = open('content/%s.md' % s, encoding='utf8').read()
    n = len(re.findall(r'\w+', t))
    imgs = re.findall(r'!\[([^\]]*)\]\(images/([^ )]+)\s+"([^"]*)"\)', t)
    print(s, n, len(imgs), 'Status' if '> **Status:**' in t else 'NOSTATUS')
    for a, f, c in imgs:
        need[f] = (s, a, c)
have = set(os.listdir('images'))
miss = [f for f in need if f not in have]
print('missing', len(miss))
for f in miss:
    print(f, '|', need[f][2])
