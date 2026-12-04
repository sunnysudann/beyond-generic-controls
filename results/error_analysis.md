## 1. Worked examples (top 5 of the specific list; ✓ = expert answer)

**T1110 Brute Force** — specific answers: AC-7 Unsuccessful Logon Attempts, IA-11 Re-authentication, IA-4 Identifier Management

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | AC-16 Security and Privacy Attributes | ✓ AC-7 Unsuccessful Logon Attempts | ✓ AC-7 Unsuccessful Logon Attempts |
| 2 | SI-15 Information Output Filtering | IA-10 Adaptive Authentication | IA-10 Adaptive Authentication |
| 3 | SA-11 Developer Testing and Evaluation | ✓ IA-4 Identifier Management | MA-4 Nonlocal Maintenance |
| 4 | SC-28 Protection of Information at Rest | AC-10 Concurrent Session Control | IA-13 Identity Providers and Authorization Servers |
| 5 | SA-10 Developer Configuration Management | SI-14 Non-persistence | AC-23 Data Mining Protection |

**T1110.003 Password Spraying** — specific answers: AC-7 Unsuccessful Logon Attempts, IA-11 Re-authentication, IA-4 Identifier Management

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | AC-16 Security and Privacy Attributes | ✓ AC-7 Unsuccessful Logon Attempts | ✓ AC-7 Unsuccessful Logon Attempts |
| 2 | SI-15 Information Output Filtering | IA-10 Adaptive Authentication | IA-10 Adaptive Authentication |
| 3 | SA-11 Developer Testing and Evaluation | IA-3 Device Identification and Authentication | MA-4 Nonlocal Maintenance |
| 4 | SC-28 Protection of Information at Rest | AC-10 Concurrent Session Control | IA-6 Authentication Feedback |
| 5 | SA-10 Developer Configuration Management | ✓ IA-4 Identifier Management | AC-10 Concurrent Session Control |

**T1566.001 Spearphishing Attachment** — specific answers: IA-9 Service Identification and Authentication, SC-20 Secure Name/Address Resolution Service (Authoritative Source), SC-44 Detonation Chambers, SI-8 Spam Protection

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | AC-16 Security and Privacy Attributes | ✓ SC-44 Detonation Chambers | ✓ SC-44 Detonation Chambers |
| 2 | SI-15 Information Output Filtering | ✓ SI-8 Spam Protection | ✓ SI-8 Spam Protection |
| 3 | SA-11 Developer Testing and Evaluation | SC-28 Protection of Information at Rest | SI-20 Tainting |
| 4 | SC-28 Protection of Information at Rest | SA-8 Security and Privacy Engineering Principles | RA-10 Threat Hunting |
| 5 | SA-10 Developer Configuration Management | SI-20 Tainting | AC-16 Security and Privacy Attributes |

**T1078 Valid Accounts** — specific answers: CA-3 Information Exchange, IA-12 Identity Proofing, IA-13 Identity Providers and Authorization Servers, SA-10 Developer Configuration Management, SA-11 Developer Testing and Evaluation, SA-15 Development Process, Standards, and Tools, SA-17 Developer Security and Privacy Architecture and Design, SA-3 System Development Life Cycle, SA-4 Acquisition Process, SA-8 Security and Privacy Engineering Principles, SC-28 Protection of Information at Rest, SC-43 Usage Restrictions

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | SI-16 Memory Protection | IA-10 Adaptive Authentication | IA-4 Identifier Management |
| 2 | IA-4 Identifier Management | IA-11 Re-authentication | IA-10 Adaptive Authentication |
| 3 | CM-3 Configuration Change Control | AC-10 Concurrent Session Control | PE-2 Physical Access Authorizations |
| 4 | CM-11 User-installed Software | AC-14 Permitted Actions Without Identification or Authentication | AC-14 Permitted Actions Without Identification or Authentication |
| 5 | SC-18 Mobile Code | AC-19 Access Control for Mobile Devices | MA-4 Nonlocal Maintenance |

**T1059.001 PowerShell** — specific answers: IA-8 Identification and Authentication (Non-organizational Users), IA-9 Service Identification and Authentication, SI-16 Memory Protection

| Rank | Popularity | TF-IDF (Q-bridge) | Stacked ranker |
| --- | --- | --- | --- |
| 1 | CM-11 User-installed Software | ✓ SI-16 Memory Protection | ✓ SI-16 Memory Protection |
| 2 | SI-15 Information Output Filtering | SC-18 Mobile Code | SC-44 Detonation Chambers |
| 3 | SC-18 Mobile Code | SC-34 Non-modifiable Executable Programs | SC-18 Mobile Code |
| 4 | CM-3 Configuration Change Control | SC-44 Detonation Chambers | SC-34 Non-modifiable Executable Programs |
| 5 | SA-10 Developer Configuration Management | SC-27 Platform-independent Applications | CM-11 User-installed Software |

## 2. Outcome distribution (stacked ranker, specific list)

- Techniques with at least one specific answer: 310
- No specific answer in the top 10: 76 (25%)
- At least one in the top 10: 234 (75%)
- All specific answers in the top 10: 76 (25%)
- For comparison, popularity puts none in the top 10 for 128 techniques (41%)

## 3. Controls most often missed and most often wrongly suggested

| Most-missed specific answer | Missed / times it was an answer |
| --- | --- |
| SI-12 Information Management and Retention | 33 / 34 |
| SI-15 Information Output Filtering | 33 / 42 |
| CM-3 Configuration Change Control | 30 / 35 |
| SC-46 Cross Domain Policy Enforcement | 25 / 27 |
| SA-11 Developer Testing and Evaluation | 23 / 34 |
| SR-4 Provenance | 22 / 22 |
| AC-18 Wireless Access | 21 / 25 |
| SA-8 Security and Privacy Engineering Principles | 20 / 20 |

| Most frequent false positive in the specific top 10 | Times |
| --- | --- |
| SI-14 Non-persistence | 102 |
| SC-28 Protection of Information at Rest | 77 |
| SC-39 Process Isolation | 75 |
| SA-10 Developer Configuration Management | 74 |
| IA-4 Identifier Management | 70 |
| SA-11 Developer Testing and Evaluation | 66 |
| IA-10 Adaptive Authentication | 65 |
| CM-11 User-installed Software | 63 |

## 4. What makes a technique hard (specific nDCG@10, stacked ranker)

| Group | Mean nDCG@10 | Techniques |
| --- | --- | --- |
| parent technique | 0.316 | 106 |
| sub-technique | 0.356 | 204 |
| 1 specific answer(s) | 0.293 | 93 |
| 2–3 specific answer(s) | 0.443 | 92 |
| 4+ specific answer(s) | 0.305 | 125 |
| 0–1 mitigations | 0.313 | 62 |
| 2–3 mitigations | 0.335 | 140 |
| 4+ mitigations | 0.369 | 108 |

Spearman correlation with nDCG@10: description length ρ = 0.07 (p = 0.2); number of mitigations ρ = 0.06 (p = 0.33).

## 5. Confusable controls

567 of 2665 false positives in the specific top 10 (21%) are in the same control family as an answer the ranker missed. Most frequent pairs:

| Suggested (wrong) | Missed (right) | Times |
| --- | --- | --- |
| SC-39 Process Isolation | SC-18 Mobile Code | 10 |
| SI-20 Tainting | SI-12 Information Management and Retention | 9 |
| AC-23 Data Mining Protection | AC-18 Wireless Access | 9 |
| SI-20 Tainting | SI-15 Information Output Filtering | 8 |
| SC-3 Security Function Isolation | SC-18 Mobile Code | 8 |
| SC-35 External Malicious Code Identification | SC-18 Mobile Code | 8 |
| SC-34 Non-modifiable Executable Programs | SC-18 Mobile Code | 7 |
| CM-14 Signed Components | CM-3 Configuration Change Control | 7 |

## 6. Possible gaps in the expert answers

93 of 1284 false positives in the specific top 5 (7%) are controls that experts mapped to the same technique's parent or a sibling sub-technique, so some 'errors' may be missing answers. Examples:

| Technique | Suggested control | Mapped by experts to a relative |
| --- | --- | --- |
| T1003.002 Security Account Manager | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.003 NTDS | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.004 LSA Secrets | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.007 Proc Filesystem | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.008 /etc/passwd and /etc/shadow | IA-4 Identifier Management | T1003, T1003.005, T1003.006 |
| T1003.008 /etc/passwd and /etc/shadow | SC-3 Security Function Isolation | T1003.001 |
