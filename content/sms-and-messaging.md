# SMS and messaging

Text messages are one of the oldest mobile services, and they still have to work in a service-based 5G core. This page explains how short messages are carried over the service-based interfaces, how characters are packed, how [IMS](glossary.html#g-ims) handles messaging and [USSD](glossary.html#g-ussd), and a study on sending a short message to an emergency centre.

> **Status:** Release 20 specifications (TS 23.540, TS 29.577, TS 29.579, TS 23.038, TS 24.247, TS 24.390) and one study (TR 23.700-65). Titles for TS 23.540 and TS 24.247 were not captured in the supplied summaries, so their roles are described from their content.

## SMS over the service-based core

TS 23.540 is the stage 2 description of the service-based realisation of the short message service. It replaces older signalling with service-based interfaces, so the functions that handle messages offer services to each other like the other core functions do. The cast includes the SMS function in the core, the unified data management function, an SMS router, an IP-based short message gateway, an interworking function toward the legacy network and the network exposure function. It covers mobile-terminated and mobile-originated messages, successful and unsuccessful transfers, resolving a subscriber identifier to the subscription network, a direct routing mechanism, an alert procedure and messages from a subscriber without a phone number.

![A flow of a mobile-originated short message: the device, the SMS function, the interworking function and the message centre, with service interfaces between them. This is an original telcodex.io diagram.](images/sms-sbi-flow.svg "A mobile-originated message over service interfaces")

The stage 3 specifications define the interfaces:

- TS 29.577: the IP-based gateway and the SMS router offer services that provide routing information and forward a message towards the device. Multipart payload transport, priority handling for messaging and the usual error handling and redirection are included.
- TS 29.579: the interworking function offers a single service to the SMS function with one operation for forwarding a mobile-originated message. Authorisation uses OAuth 2.0.

These interfaces follow the same style as the catalogue on [NF service APIs](nf-service-apis.html).

## Character sets and packing

TS 23.038 defines how message text is coded. The data coding scheme says which alphabet is used, and the options are the 7-bit default alphabet (up to 160 characters in a message), 8-bit data (up to 140 octets) and a 16-bit set (up to 70 characters). A message class can say how the message is handled, and there are groups for messages marked for automatic deletion and for message waiting indications. The same packing rules apply to cell broadcast and USSD. For languages other than the default, single shift and locking shift tables extend the alphabet, with national tables in annexes such as Turkish, Spanish and Portuguese.

![A comparison of the three character sets with their maximum sizes and the idea of shift tables for national languages. This is an original telcodex.io diagram.](images/character-sets-concept.svg "Character sets and maximum sizes")

## Messaging with IMS

TS 24.247 specifies the protocol for messaging in IMS. It covers immediate messaging (single messages sent with [SIP](glossary.html#g-sip)), session-based messaging (a session using the message session relay protocol) and session-based conferences. It describes the user equipment, application server, media resource function and list server roles, procedures for sending and receiving, and how messages to several recipients are expanded by a list server. A typing indication, called IsComposing, is part of the vocabulary. See [IMS architecture and security](ims-architecture-and-security.html) for the functions involved.

## USSD over IMS

Unstructured supplementary service data is the menu-style service entered through codes. TS 24.390 describes carrying it over IMS in two modes. In the mobile-initiated mode the user enters a string that is transported unchanged to an application server and a text comes back for display. In the network-initiated mode the network sends information or a request to the device. The procedures use a SIP session, session description negotiation and a SIP INFO package, with a dedicated content type, and cover activation conditions and domain selection. Support is optional and applies to a public network.

![A diagram showing a USSD string leaving the device in a SIP session and reaching an application server, with the answer returning in the same session. This is an original telcodex.io diagram.](images/ussd-over-ims.svg "USSD carried in an IMS session")

## A study: SMS to the emergency centre

TR 23.700-65 studies how 4G and 5G can deliver a text message addressed to an emergency response centre, for roaming and non-roaming users. It has three key issues: identifying that a message is for the centre and what emergency service type is meant, delivering it over NAS signalling and delivering it over IP. It evaluates 20 candidate solutions and concludes per key issue. It is informative. The related emergency call architecture is on [IMS architecture and security](ims-architecture-and-security.html).

## In short

- SMS in the 5G core uses service-based interfaces for the SMS function, router, IP gateway and interworking function.
- Character coding supports 7-bit, 8-bit and 16-bit alphabets with national shift tables.
- IMS messaging and USSD over IMS are separate stage 3 specifications; the emergency SMS study is informative.

## Where to look in the specifications

- TS 23.540, TS 29.577 and TS 29.579: stage 2 and stage 3 for SMS over service interfaces.
- TS 23.038: alphabets and language information.
- TS 24.247 and TS 24.390: IMS messaging and USSD.
- TR 23.700-65: SMS to emergency response centre study.
