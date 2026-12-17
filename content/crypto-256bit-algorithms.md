# 256-bit algorithms

3GPP's security algorithms protect confidentiality and integrity of signalling and data. The supplied set contains three 256-bit algorithm sets and a study that asks how to use authenticated encryption in a future system. This page explains how the sets are organised and what the study examines.

> **Status:** The algorithm specifications (TS 35.240 to TS 35.248, versions 20.0.0 to 20.1.0) are normative Release 20 texts. TR 33.771 (version 20.0.0) is a study about the "6G System" and is informative. Test vectors and reference code exist in the documents but are not reproduced or summarised here.

## Three sets, three cores

Each set defines three functions named by the pattern 256-NEA (confidentiality), 256-NIA (integrity) and 256-NCA (combined authenticated encryption), with a number that identifies the core:

| Set | Core keystream generator | Function names |
|---|---|---|
| Snow 5G based | Snow 5G | 256-NEA4, 256-NIA4, 256-NCA4 |
| AES based | AES-256 | 256-NEA5, 256-NIA5, 256-NCA5 |
| ZUC based | ZUC-256 | 256-NEA6, 256-NIA6, 256-NCA6 |

Each core takes a 256-bit key and a 128-bit initial value. The algorithm family overview in each algorithm document lists the three cores together. See [NEA, NIA and NCA](glossary.html#g-nea-nia-nca) in the glossary.

![Three algorithm sets built on three different keystream generators. This is an original telcodex.io diagram.](images/crypto-three-sets.svg "The three 256-bit algorithm sets")

## Three documents per set

Every set is published as three documents: the algorithm specification, implementation test data and design conformance test data. For the first set these are TS 35.240, TS 35.241 and TS 35.242; for the AES set TS 35.243, TS 35.244 and TS 35.245; for the ZUC set TS 35.246, TS 35.247 and TS 35.248. The test data documents help implementers check their work and consist largely of data tables.

![A three by three grid: three sets, each with algorithm, implementation data and conformance data documents. This is an original telcodex.io diagram.](images/document-structure-3x3.svg "Three documents for each of three sets")

## What the algorithm documents contain

The algorithm specification covers notation and bit ordering, construction of the initial value, the interface of the keystream generator, how a 128-bit key is used with the 256-bit functions, the generic authenticated encryption construction (256-AEAD1) with a message authentication function named Mac5G, details of the stream cipher or block cipher core, and the three function families. Annexes give background and reference code. The ZUC specification adds a configurable number of initialisation rounds.

## Authenticated encryption

Authenticated encryption with associated data ([AEAD](glossary.html#g-aead)) combines encryption and integrity in one operation. The combined functions (NCA) use it. Older mobile systems applied encryption and integrity as separate steps.

![A message and associated data entering one operation that outputs ciphertext and a tag. This is an original telcodex.io diagram.](images/aead-concept.svg "Authenticated encryption in outline")

## The AEAD study for a future system

TR 33.771 sets out to find what is hard, and what is needed, when the three AEAD algorithm sets are used to protect both NAS and access stratum signalling and traffic in a 6G System. Topics include the effect on both layers, the key hierarchy and management, negotiation of encryption or integrity when AEAD is used, creation of inputs such as nonce and associated data, and coexistence with legacy systems. It has four key issues: algorithm selection and negotiation, the algorithm interface, keys and key derivation, and authenticated encryption and integrity protection of the user plane. It also covers operating modes and use in the non-access stratum and the packet data convergence protocol. Procedures that depend on architecture are out of scope. Because the study is informative, none of this is a design decision.

## How this connects

The section overview is on [security and privacy](security.html).

Today's authentication ([AKA](glossary.html#g-aka)) and key hierarchy are in [5G security architecture](5g-security-architecture.html). Identifier privacy and the quantum topic are on [post-quantum and 6G security](pqc-and-6g-security.html). For more on how studies lead to specifications see [standardization work](standardization.html).

## In short

- Three 256-bit sets use Snow 5G, AES-256 and ZUC-256 cores.
- Each set has an algorithm, an implementation data and a conformance data document.
- A study examines how to use authenticated encryption in a future system.

## Where to look in the specifications

- TS 35.240, 35.243, 35.246 - algorithm specifications of the three sets.
- TS 35.241, 35.242, 35.244, 35.245, 35.247, 35.248 - test data documents.
- TR 33.771 - study on authenticated encryption algorithms.
