# Avatars and codecs

An [avatar](glossary.html#g-avatar) is a digital representation of a person that can be animated in a call or a shared virtual space. A codec turns speech, audio or video into a compact signal. This page covers the avatar study (TR 26.813), the study of programming interfaces for the speech and audio codecs (TR 26.858) and where other codec work is covered on this site.

> **Status:** Both documents are informative studies (Release 20). TR 26.858 is thin in the supplied set, so the programming interface part is described briefly. This site does not claim any avatar feature is specified in a normative way.

## Why avatars

An avatar can stand for a user in a call, in a shared workspace or in a game, using much less data than full video and protecting the user's appearance. The study derives its use cases from an earlier metaverse study. Three families are described: avatar communication (calls between two people or many, with spatial audio, animation driven by sensors or voice and sharing of avatars), multi-party shared experiences (workspaces, training, classrooms) and multi-user gaming. Potential requirements include an interoperable format for avatars and animation, real-time transfer of animation and speech, creation and encoding on the device where confidentiality matters, synchronisation with audio, scalability for bandwidth and number of participants, a transition between video and avatar and filtering of expressions per audience.

![A pipeline showing capture of a face and voice, animation data, transport and rendering of an avatar on the far side. This is an original telcodex.io diagram.](images/avatar-pipeline.svg "From capture to rendered avatar")

## Representation and animation

The study reviews formats for representing avatars, including a reference avatar from a media standards group, a general 3D scene format with its scene description extension, an avatar representation format, and commercial-style formats. It also covers advanced avatars based on splats and meshes with machine learning. For animation, it describes morph targets, blend shapes and skinning, and it treats 2D avatars separately. Interoperability work maps between representation formats and animation frameworks, and compression methods are reviewed.

## Architecture and transport

The reference architecture covers avatar scene management, multi-party interactive communication with and without [IMS](glossary.html#g-ims), transport of animation streams through a [data channel](glossary.html#g-ims-data-channel) envelope or RTP, and IMS-based avatar services with a repository of base avatars and its interface. Authentication and content protection for IMS avatar calls and the mapping to real-time services outside IMS are included. The data channel itself is explained on [MMTel and media handling](mmtel-and-media-handling.html), where the application-to-person avatar communication is also noted, and the non-IMS side on [real-time communication](real-time-communication.html).

## Quality, safety and conclusions

The study defines an evaluation framework with objective metrics and a quality-of-experience view, plus security and privacy techniques such as watermarking and feature verification. It ends with a gap analysis and recommendations.

## Codec programming interfaces

TR 26.858 studies a common set of programming interface primitives for 3GPP speech and audio codecs, so applications and platforms can call different codecs in a uniform way. The supplied summary is short, so the page does not list the primitives.

![A diagram of an application calling a common interface that selects one of several speech or audio codecs. This is an original telcodex.io diagram.](images/codec-api-concept.svg "A common interface over several codecs")

## Where other codec topics are covered

The [ultra-low bit rate speech codec](glossary.html#g-ulbc) study for [geostationary](glossary.html#g-geo) satellite voice is covered on [voice, security and charging over satellite](satellite-voice-security-charging.html). New video coding tools for [HEVC](glossary.html#g-hevc) are on [XR and immersive media](xr-and-immersive-media.html). The IMS media handling rules, including codecs for telephony, are on [MMTel and media handling](mmtel-and-media-handling.html). The hub [media, XR and codecs](media-and-xr.html) places them in context.

## In short

- The avatar study covers use cases, representation formats, animation, transport, security and quality.
- Avatars can travel over an IMS data channel or a real-time architecture.
- A separate study looks at a common programming interface for speech and audio codecs.

## Where to look in the specifications

- TR 26.813: avatar representation and communication.
- TR 26.858: study on programming interfaces for speech and audio codecs.
- TR 26.940 and TR 26.966: codec studies covered on other pages.
