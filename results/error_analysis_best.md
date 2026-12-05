## 1. Worked examples (top 5 of the specific list; ✓ = expert answer)

**T1110 Brute Force** — specific answers: AC-7 Unsuccessful Logon Attempts, IA-11 Re-authentication, IA-4 Identifier Management

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | AC-16 Security and Privacy Attributes | ✓ AC-7 Unsuccessful Logon Attempts | SC-28 Protection of Information at Rest |
| 2 | SI-15 Information Output Filtering | IA-10 Adaptive Authentication | SA-11 Developer Testing and Evaluation |
| 3 | SA-11 Developer Testing and Evaluation | ✓ IA-4 Identifier Management | SA-10 Developer Configuration Management |
| 4 | SC-28 Protection of Information at Rest | AC-10 Concurrent Session Control | SA-15 Development Process, Standards, and Tools |
| 5 | SA-10 Developer Configuration Management | SI-14 Non-persistence | IA-13 Identity Providers and Authorization Servers |

**T1110.003 Password Spraying** — specific answers: AC-7 Unsuccessful Logon Attempts, IA-11 Re-authentication, IA-4 Identifier Management

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | AC-16 Security and Privacy Attributes | ✓ AC-7 Unsuccessful Logon Attempts | SC-28 Protection of Information at Rest |
| 2 | SI-15 Information Output Filtering | IA-10 Adaptive Authentication | SA-11 Developer Testing and Evaluation |
| 3 | SA-11 Developer Testing and Evaluation | IA-3 Device Identification and Authentication | SA-10 Developer Configuration Management |
| 4 | SC-28 Protection of Information at Rest | AC-10 Concurrent Session Control | SA-15 Development Process, Standards, and Tools |
| 5 | SA-10 Developer Configuration Management | ✓ IA-4 Identifier Management | IA-13 Identity Providers and Authorization Servers |

**T1566.001 Spearphishing Attachment** — specific answers: IA-9 Service Identification and Authentication, SC-20 Secure Name/Address Resolution Service (Authoritative Source), SC-44 Detonation Chambers, SI-8 Spam Protection

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | AC-16 Security and Privacy Attributes | ✓ SC-44 Detonation Chambers | ✓ SC-44 Detonation Chambers |
| 2 | SI-15 Information Output Filtering | ✓ SI-8 Spam Protection | ✓ SI-8 Spam Protection |
| 3 | SA-11 Developer Testing and Evaluation | SC-28 Protection of Information at Rest | ✓ IA-9 Service Identification and Authentication |
| 4 | SC-28 Protection of Information at Rest | SA-8 Security and Privacy Engineering Principles | ✓ SC-20 Secure Name/Address Resolution Service (Authoritative Source) |
| 5 | SA-10 Developer Configuration Management | SI-20 Tainting | IA-8 Identification and Authentication (Non-organizational Users) |

**T1078 Valid Accounts** — specific answers: CA-3 Information Exchange, IA-12 Identity Proofing, IA-13 Identity Providers and Authorization Servers, SA-10 Developer Configuration Management, SA-11 Developer Testing and Evaluation, SA-15 Development Process, Standards, and Tools, SA-17 Developer Security and Privacy Architecture and Design, SA-3 System Development Life Cycle, SA-4 Acquisition Process, SA-8 Security and Privacy Engineering Principles, SC-28 Protection of Information at Rest, SC-43 Usage Restrictions

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | SI-16 Memory Protection | IA-10 Adaptive Authentication | AC-7 Unsuccessful Logon Attempts |
| 2 | IA-4 Identifier Management | IA-11 Re-authentication | IA-4 Identifier Management |
| 3 | CM-3 Configuration Change Control | AC-10 Concurrent Session Control | ✓ IA-13 Identity Providers and Authorization Servers |
| 4 | CM-11 User-installed Software | AC-14 Permitted Actions Without Identification or Authentication | ✓ SA-11 Developer Testing and Evaluation |
| 5 | SC-18 Mobile Code | AC-19 Access Control for Mobile Devices | SI-12 Information Management and Retention |

**T1059.001 PowerShell** — specific answers: IA-8 Identification and Authentication (Non-organizational Users), IA-9 Service Identification and Authentication, SI-16 Memory Protection

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | CM-11 User-installed Software | ✓ SI-16 Memory Protection | CM-11 User-installed Software |
| 2 | SI-15 Information Output Filtering | SC-18 Mobile Code | ✓ SI-16 Memory Protection |
| 3 | SC-18 Mobile Code | SC-34 Non-modifiable Executable Programs | ✓ IA-9 Service Identification and Authentication |
| 4 | CM-3 Configuration Change Control | SC-44 Detonation Chambers | SR-11 Component Authenticity |
| 5 | SA-10 Developer Configuration Management | SC-27 Platform-independent Applications | SR-5 Acquisition Strategies, Tools, and Methods |

## 2. Outcome distribution (stacked ranker, specific list)

- Techniques with at least one specific answer: 310
- No specific answer in the top 10: 35 (11%)
- At least one in the top 10: 275 (89%)
- All specific answers in the top 10: 143 (46%)
- For comparison, popularity puts none in the top 10 for 128 techniques (41%)

## 3. Controls most often missed and most often wrongly suggested

| Most-missed specific answer | Missed / times it was an answer |
| --- | --- |
| IA-8 Identification and Authentication (Non-organizational Users) | 14 / 22 |
| CM-11 User-installed Software | 13 / 33 |
| SC-8 Transmission Confidentiality and Integrity | 12 / 20 |
| SA-15 Development Process, Standards, and Tools | 12 / 14 |
| SC-12 Cryptographic Key Establishment and Management | 10 / 10 |
| SC-39 Process Isolation | 9 / 22 |
| SA-8 Security and Privacy Engineering Principles | 9 / 20 |
| SA-10 Developer Configuration Management | 9 / 27 |

| Most frequent false positive in the specific top 10 | Times |
| --- | --- |
| IA-4 Identifier Management | 171 |
| SC-28 Protection of Information at Rest | 143 |
| CM-3 Configuration Change Control | 115 |
| SA-11 Developer Testing and Evaluation | 106 |
| CM-11 User-installed Software | 105 |
| IA-8 Identification and Authentication (Non-organizational Users) | 103 |
| SA-10 Developer Configuration Management | 93 |
| SC-46 Cross Domain Policy Enforcement | 88 |

## 4. What makes a technique hard (specific nDCG@10, stacked ranker)

| Group | Mean nDCG@10 | Techniques |
| --- | --- | --- |
| parent technique | 0.601 | 106 |
| sub-technique | 0.591 | 204 |
| 1 specific answer(s) | 0.578 | 93 |
| 2–3 specific answer(s) | 0.537 | 92 |
| 4+ specific answer(s) | 0.650 | 125 |
| 0–1 mitigations | 0.689 | 62 |
| 2–3 mitigations | 0.542 | 140 |
| 4+ mitigations | 0.608 | 108 |

Spearman correlation with nDCG@10: description length ρ = 0.13 (p = 0.027); number of mitigations ρ = -0.05 (p = 0.34).

## 5. Confusable controls

356 of 2343 false positives in the specific top 10 (15%) are in the same control family as an answer the ranker missed. Most frequent pairs:

| Suggested (wrong) | Missed (right) | Times |
| --- | --- | --- |
| SC-46 Cross Domain Policy Enforcement | SC-21 Secure Name/Address Resolution Service (Recursive or Caching Resolver) | 7 |
| SC-8 Transmission Confidentiality and Integrity | SC-21 Secure Name/Address Resolution Service (Recursive or Caching Resolver) | 7 |
| SC-28 Protection of Information at Rest | SC-21 Secure Name/Address Resolution Service (Recursive or Caching Resolver) | 7 |
| SC-12 Cryptographic Key Establishment and Management | SC-39 Process Isolation | 6 |
| IA-8 Identification and Authentication (Non-organizational Users) | IA-6 Authentication Feedback | 6 |
| SC-28 Protection of Information at Rest | SC-44 Detonation Chambers | 6 |
| SC-28 Protection of Information at Rest | SC-23 Session Authenticity | 6 |
| SC-46 Cross Domain Policy Enforcement | SC-39 Process Isolation | 5 |

## 6. Possible gaps in the expert answers

137 of 1003 false positives in the specific top 5 (14%) are controls that experts mapped to the same technique's parent or a sibling sub-technique, so some 'errors' may be missing answers. Examples:

| Technique | Suggested control | Mapped by experts to a relative |
| --- | --- | --- |
| T1003.001 LSASS Memory | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.002 Security Account Manager | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.004 LSA Secrets | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.007 Proc Filesystem | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.008 /etc/passwd and /etc/shadow | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1021 Remote Services | SC-46 Cross Domain Policy Enforcement | T1021.001, T1021.003, T1021.006 |
