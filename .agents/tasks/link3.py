import re
S = """ntn-3gpp tn-ntn-integration ntn-radio-requirements gnss-resilient-ntn satellite-service-scenarios satellite-voice-security-charging
isac isac-explained isac-service-requirements isac-architecture isac-security-privacy-charging positioning-and-location
ambient-iot aiot-architecture aiot-radio-study aiot-security-and-data small-data-and-personal-iot
ims-voice-messaging ims-architecture-and-security ims-restoration mmtel-and-media-handling sms-and-messaging
verticals mission-critical-services v2x-services prose-and-relays uas-and-drones seal-and-application-enablement
media-and-xr 5g-media-streaming real-time-communication xr-and-immersive-media avatars-and-codecs""".split()
PAT = [
 (r'\bgNB\b', 'gnb'), (r'\bAMF\b', 'amf'), (r'\bNEF\b', 'nef'), (r'\bNRF\b', 'nrf'), (r'\bUPF\b', 'upf'), (r'\bSMF\b', 'smf'),
 (r'\bIMS\b', 'ims'), (r'\bNB-IoT\b', 'nb-iot'), (r'\bNTN\b', 'ntn'), (r'\bISAC\b', 'isac'), (r'\bCAPIF\b', 'capif'),
 (r'\bSAN\b', 'san'), (r'\bGEO\b|geostationary', 'geo'), (r'\bLEO\b|[Ll]ow Earth orbit', 'leo'), (r'\bVSAT\b', 'vsat'),
 (r'\bHAPS\b|high-altitude platforms', 'haps'), (r'transparent payload', 'transparent-payload'), (r'regenerative payload', 'regenerative-payload'),
 (r'feeder link', 'feeder-link'), (r'service link', 'service-link'), (r'\bGNSS\b', 'gnss'), (r'timing advance', 'timing-advance'),
 (r'store-and-forward|store and forward', 'store-and-forward'), (r'\bULBC\b|ultra-low bit rate (?:speech )?codec', 'ulbc'), (r'\bMBSR\b', 'mbsr'),
 (r'[Mm]onostatic', 'monostatic'), (r'[Bb]istatic', 'bistatic'), (r'[Mm]ultistatic', 'multistatic'), (r'\bSenF\b|sensing function', 'senf'),
 (r'sensing entit(?:y|ies)', 'sene'), (r'sensing result', 'sensing-result'), (r'\bLCS-UPP\b', 'lcs-upp'), (r'\bSLPKMF\b', 'slpkmf'),
 (r'\bAIOTF\b', 'aiotf'), (r'\bADM\b', 'adm'), (r'\bDO-A\b', 'do-a'), (r'[Bb]ackscatter', 'backscatter'), (r'energy harvest\w*', 'energy-harvesting'),
 (r'ambient IoT', 'ambient-iot'), (r'\bMSGin5G\b', 'msgin5g'), (r'personal IoT network', 'pin'), (r'\bPEMC\b', 'pemc'), (r'\bPEGC\b', 'pegc'),
 (r'\bP-CSCF\b|\bS-CSCF\b|\bI-CSCF\b', 'cscf'), (r'\bHSS\b', 'hss'), (r'\bSIP\b', 'sip'), (r'\bMMTel\b', 'mmtel'), (r'data channel', 'ims-data-channel'),
 (r'\bUSSD\b', 'ussd'), (r'\bIP-SM-GW\b', 'ip-sm-gw'), (r'\bMSRP\b', 'msrp'),
 (r'\bMCPTT\b', 'mcptt'), (r'\bMCVideo\b', 'mcvideo'), (r'\bMCData\b', 'mcdata'), (r'land mobile radio', 'lmr'), (r'\bV2X\b', 'v2x'), (r'\bPC5\b', 'pc5'),
 (r'\bProSe\b', 'prose'), (r'\bUAS\b', 'uas'), (r'\bUAV\b', 'uav'), (r'\bUSS\b', 'uss'), (r'\bSEAL\b', 'seal'), (r'\bSEALDD\b', 'sealdd'),
 (r'spatial anchor', 'spatial-anchor'), (r'\b5GMS\b', '5gms'), (r'\bDASH\b', 'dash'), (r'\bXR\b', 'xr'), (r'\bRTC\b', 'rtc'), (r'WebRTC', 'webrtc'),
 (r'\bHEVC\b', 'hevc'), (r'\bavatars?\b', 'avatar'), (r'\bAKA\b', 'aka'), (r'\bNIDD\b|non-IP data delivery', 'nidd'), (r'\bMBS\b', 'mbs'),
 (r'\bURSP\b', 'ursp'), (r'RedCap|reduced-capability', 'redcap'),
 (r'network domain security', 'nds-ip'), (r'converged charging', 'converged-charging'), (r'positioning accuracy', 'positioning-accuracy'),
 (r'location management function', 'lmf'), (r'\bMCLoc\b', 'mcloc'), (r'[Ss]idelink', 'sidelink'), (r'Bloom filter', 'bloom-filter'),
 (r'concealed subscription identifiers?', 'suci'), (r'unified access control', 'uac'), (r'\bPCRF\b', 'pcrf'), (r'permanent subscriber identifier', 'supi'),
 (r'network slicing', 'network-slice'), (r'multicast and broadcast', 'mbs'), (r'\bKPIs?\b', 'kpi'), (r'unified data repository', 'udm-udr'),
]
tok = re.compile(r'(\[[^\]]*\]\([^)]*\)|`[^`]*`)')
MAXL = 6
gl = open('glossary.md', encoding='utf8').read()
ids = {re.sub(r'[^a-z0-9]+', '-', m.lower()).strip('-') for m in re.findall(r'^- \*\*(.+?)\*\*', gl, re.M)}
tot = 0
for s in S:
    p = 'content/%s.md' % s
    lines = open(p, encoding='utf8').read().split('\n')
    cnt = len(re.findall(r'glossary\.html#g-', '\n'.join(lines)))
    used = set(re.findall(r'glossary\.html#g-([a-z0-9-]+)', '\n'.join(lines)))
    added = 0
    for rx, gid in PAT:
        if cnt >= MAXL:
            break
        if gid in used or gid not in ids:
            continue
        done = False
        for i, l in enumerate(lines):
            if l.startswith('#') or l.startswith('>') or l.startswith('!') or l.startswith('|') or l.startswith('- **Status'):
                continue
            parts = tok.split(l)
            for k in range(0, len(parts), 2):
                m = re.search(rx, parts[k])
                if m:
                    parts[k] = parts[k][:m.start()] + '[' + m.group(0) + '](glossary.html#g-' + gid + ')' + parts[k][m.end():]
                    lines[i] = ''.join(parts)
                    done = True
                    break
            if done:
                break
        if done:
            used.add(gid)
            cnt += 1
            added += 1
    open(p, 'w', encoding='utf8', newline='\n').write('\n'.join(lines))
    tot += added
    print(s, 'glossary links', cnt)
print('added', tot)
