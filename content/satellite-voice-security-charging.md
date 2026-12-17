# Voice, security and charging over satellite

Making a phone call over a very narrow satellite link tests every part of the system at once. The call must be set up with few and small messages, the voice codec must fit a tiny data rate, and the signalling must stay safe even when the network nodes are on satellites that store messages and forward them later. This page brings together three Release 20 studies on exactly those problems and points to the charging study.

> **Status:** All three are study reports (TR 23.700-19, TR 26.940, TR 33.700-30) and the charging report (TR 28.894) is a study as well. They contain candidate solutions and recommendations, not finished specifications.

## Voice over narrowband satellite access

TR 23.700-19 studies [IMS](glossary.html#g-ims) voice for devices that use [NB-IoT](glossary.html#g-nb-iot) over [geostationary](glossary.html#g-geo) access, connected to the EPC. The study assumes an EPC-based architecture, no mobility enhancements and as little change as possible to the radio, the core and IMS. It lists five key issues:

1. System enhancements for IMS voice over the narrowband satellite link, including quality of service.
2. IMS enhancements so that calls fit the data rate limits and the allowed setup delay.
3. Emergency calls over the same link.
4. Location service for emergency and regulatory purposes.
5. Device-to-device communication through the satellite with a user plane function only on board, for non-IMS use.

![A path for a voice call from a device over a satellite to a ground station, the EPC and IMS. This is an original telcodex.io diagram.](images/satellite-ims-voice-path.svg "The voice path studied for narrowband satellite access")

For the first issue, the solutions reuse the default bearer for both signalling and voice, pre-establish a dedicated voice bearer, or send voice as non-IP data. Overhead comparisons show that the less header a voice packet carries, the better the fit with an extremely low bit rate. For the second issue, solutions shrink or reduce the [SIP](glossary.html#g-sip) messages, simplify headers and session descriptions, pre-configure them, compress them or encode them in binary. The emergency and location solutions cover skipping emergency registration, deriving emergency numbers from location and a location service for emergency calls. Background on IMS is in [IMS architecture and security](ims-architecture-and-security.html), and the baseline 4G core is on [EPC and 4G baseline](epc-4g-baseline.html).

## An ultra-low bit rate codec

TR 26.940 asks whether a new speech codec at very low bit rates is needed for IMS voice over geostationary access. It estimates the mouth-to-ear delay, which is dominated by about 250 to 280 ms of propagation and by a bundling period of 80, 160 or 320 ms in the air interface. It then simulates what bit rates the narrowband link can carry, with transport block sizes giving roughly one to five kilobits per second. Four scenarios are discussed: a call over geostationary access, multi-party voice, use on other accesses and an automatic vehicle emergency call.

![A diagram showing delay and bit rate as the two limits that shape a codec for satellite voice. This is an original telcodex.io diagram.](images/ulbc-concept.svg "Delay and bit rate limit the codec")

The study also surveys existing codecs, tests packet loss concealment, looks at noise suppression with AI-based coders and lists performance requirements, test methods and a recommendation. Related media specifications are covered on [MMTel and media handling](mmtel-and-media-handling.html) and [avatars and codecs](avatars-and-codecs.html).

## Security with store-and-forward satellites

TR 33.700-30 covers narrowband satellite access where several satellites hold a part of the mobility management function and hold messages until they see a ground station. Because a device may exchange NAS messages with several satellites, the study asks how to stop replay and key reuse without making the device authenticate with every satellite. Its candidate solutions fall into groups:

- key and counter separation: satellite-specific keys, satellite identity inside the counter, or separate counter pairs per satellite;
- moving the device context between satellites with a security token;
- counter synchronisation and checks, including relaxed synchronisation and letting the device report its latest counters.

![A diagram of a device exchanging messages with two satellites that each keep separate counters and a ground node that synchronises them. This is an original telcodex.io diagram.](images/saf-nas-security.svg "Separate counters per satellite")

Several of the solutions are noted as not backward compatible with older devices. Wider security is on [security for new services](security-for-new-services.html).

## Charging

TR 28.894 studies how to charge for the two cases above. The first topic is charging for IMS voice over narrowband geostationary access connected to the EPC, where solutions are a trigger when the access type changes, charging based on IP packets, and charging when the optional UDP/IP header removal and restoration is used. The second topic is charging for device-to-device communication through the satellite for non-IMS services over non-geostationary access, with solutions that add a satellite identifier to the session charging information, a trigger when the satellite changes and new chargeable events. Both topics end with conclusions and recommendations. The wider charging picture is explained on [charging for new services](charging-for-new-services.html).

## In short

- Narrowband satellite voice needs smaller messages, smaller headers and a codec that fits a kilobit-scale link.
- Store-and-forward satellites make NAS security hard because counters can fall out of step.
- All the material here is study level, and several solutions would affect existing devices.

## Where to look in the specifications

- TR 23.700-19: key issues and solutions for IMS voice, emergency and location over narrowband geostationary access.
- TR 26.940: [ultra-low bit rate speech codec](glossary.html#g-ulbc) study.
- TR 33.700-30: NAS security for [store-and-forward](glossary.html#g-store-and-forward) operation.
- TR 28.894: charging study referenced for satellite integration.
