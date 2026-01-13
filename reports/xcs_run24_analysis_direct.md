# XCS Run 24 Experiment Closeout Analysis (Direct Database Exploration)

**Method**: Direct SQL queries and keyword analysis on `data/closeout_notes.db`
**Analysis Date**: January 2026

---

## 1. Instrument Discussed

**XCS (X-ray Correlation Spectroscopy)** at LCLS, Run 24.

---

## 2. Experiments Reviewed

- **121 unique experiments** from 123 closeout sheets
- **88 unique spokespersons/POCs**

---

## 3. LCLS POC / Spokesperson for Each Experiment

| Experiment ID | POC/Spokesperson |
|---------------|------------------|
| 1008184 | Dean |
| 1008191 | Bucksbaum |
| 1008236 | Yong |
| 1008275 | Powers-Riggs |
| 1008276 | Cryan |
| 1008306 | Cheng |
| 1008339 | Jahnke |
| 1008362 | Ofori-Okai |
| 1008365 | Chen |
| 1008367 | Castellano |
| 1008369 | Gaffney |
| 1008376 | Schmitt |
| 1008445 | Cordones |
| 1008449 | Xavier |
| 1008454 | Rocca |
| 1008455 | Ros |
| 1008458 | Marangos |
| 1008469 | Cao |
| 1008480 | Seo |
| 1008487 | Orville |
| 1008500 | Guehr |
| 1008519 | Mitrano |
| 1008522 | Bradforth |
| 1008534 | Dauskardt |
| 1008539 | Galtier |
| 1008543 | Coslovich |
| 1008548 | Natan |
| 1008556 | Ihme |
| 1008595 | Lindenberg |
| 1008603 | Hartley |
| 1008615 | Alonso-Mori |
| 1008616 | Zhang |
| 1008628 | Kushel |
| 1008643 | Follmer |
| 1008647 | Kern |
| 1008652 | Gopalan |
| 1008672 | Picon |
| 1008879 | Gee |
| 1008901 | Hansson |
| 1008942 | Dehe |
| 1008951 | Driver |
| 1008953 | Tiwari |
| 1008954 | Aquila |
| 1008961 | Czapla |
| 1008964 | Lee |
| 1008968 | Galtier |
| 1009017 | Gate |
| 1010804 | Yano |
| 1010805 | Follmer |
| 1011629 | Sawada |
| 1011686 | Weber |
| 1011855 | Cadranel |
| 1012048 | Simon |
| 1012049 | Centurion |
| 1012095 | Gericke |
| 1012110 | Lane |
| 1012124 | Oberthuer |
| 1012141 | Lee |
| 1012159 | Wolf |
| 1012169 | Martin |
| 1012203 | Dean |
| 1012212 | Reid |
| 1012310 | Centurion |
| 1012318 | Khalil |
| 1012343 | Poullain |
| 1012351 | Descamps |
| 1012354 | van Thor |
| 1012358 | Worner |
| 1012359 | Young |
| 1012372 | Chen |
| 1012375 | Nibbering |
| 1012390 | Cao |
| 1012467 | Ragsdale |
| 1012471 | Slaughter |
| 1012473 | Pandolfi |
| 1012517 | Teitelbaum |
| 1012581 | Aquila |
| 1012598 | Gaffney |
| 1012602 | Gopalan |
| 1012611 | Ornelas-Skarin |
| 1012616 | Gee |
| 1012622 | Mo |
| 1012624 | Bhowmick |
| 1012627 | Follmer |
| 1012641 | Rittle |
| 1012651 | van Kuiken |
| 1012656 | Smith |
| 1012690 | Bowman |
| 1012692 | Cryan |
| 1012693 | Koutmos |
| 1012695 | Yano |
| 1012696 | McGuire |
| 1012707 | Kern |
| 1012714 | Corea-Baena |
| 1013312 | Khalil |
| 1013377 | Khaghani |
| 1013389 | Gee |
| 1013391 | Gee |
| 1013393 | Gee |
| 1013411 | Chollet |
| 1013414 | Chollet |
| 1013422 | Galtier |
| 1013423 | Galtier |
| 1013424 | Galtier |
| 1013434 | Batyuk |
| 1013436 | Sun |
| 1013445 | Gee |
| 1013448 | Heimann |
| 1013457 | Kunnus |
| 1013471 | Liang |
| 1013473 | Liang |
| 1013474 | Cryan |
| 1013475 | Cryan |
| 1013476 | Cryan |
| 1013477 | Cryan |
| 1013478 | Cryan |
| 1013482 | Dakovski |
| 1014041 | Yano |
| 1016208 | Bradforth |
| 1016213 | Mitrano |
| 1018646 | Rudenko |

---

## 4. Five Most Commonly Reported Technical Problems

Based on keyword frequency analysis across 1,513 substantive comments (XCS Run 24 only):

### 1. Sample Delivery Problems (95 mentions)
Most common topic:
- Pump failures and leaking
- Nozzle clogging
- Sample contamination
- Jetting incompatibilities
- Temperature control issues

### 2. Beam Delivery Issues (83 mentions)
FEL and machine-related problems:
- Beam drops and instabilities
- Machine trips
- Extended tune-up times (XLEAP, two-color modes)
- Photon energy delivery challenges

### 3. Laser-Related Issues (82 mentions)
Close third:
- Laser alignment and spatial overlap challenges
- Laser power/damage concerns
- Outcoupling difficulties
- Wavelength availability issues
- Laser-X-ray timing synchronization

### 4. DAQ System Problems (76 mentions + 24 AMI-specific)
Data acquisition instabilities:
- Server crashes requiring reboots
- AMI monitoring failures
- S3DF issues (17 mentions)
- Data mover problems
- Detector integration challenges

### 5. Timing System Issues (39 mentions)
Synchronization problems:
- Timing drifts compromising data quality
- TPR drifts
- Need to re-find time zero
- Timetool correction failures

**Additional Notable Issues:**
- Detector problems (32 mentions)
- Alignment challenges (27 mentions)
- Motor/motion issues (25 mentions)
- Downtime (18 mentions)

---

## 5. Safety Issues Reported

**207 substantive safety responses** across two main topics:

### Most Common: Biggest Risks Identified (106 responses)

**1. Fatigue and Overwork** (most frequently raised theme)
- Long shifts (overnight, 24-hour, 6 consecutive nights)
- "Alex driving home after shift"
- "Driving to and from work" cited as biggest risk
- "This was long shift, and fatigue could certainly create issues"
- "Small # of users, some stayed very long (+18hrs)"

**2. Sample/Chemical Handling**
- Chemical exposure during jet startup
- Sample contamination risks
- "Rushed the nozzle change leading to a vent"
- Particulate safety (nanoscale materials)

**3. Equipment and Procedure Risks**
- High laser power risks ("damaging pinholes", "damaged O1")
- Moving detectors with hutch searched
- Ladder usage concerns ("Two people were found on the ladder!")
- Trip hazards from shielding and cables

**4. Certification/Paperwork Issues**
- "The RP operation paperwork was not signed in time"
- Equipment used without full certification (6 responses)

### General Safety Issues (94 responses)
- Cable management creating hazards
- Space constraints in hutch
- Ear protection difficulties with cryo equipment
- Slippery catwalks
- Emergency handle broken

---

## 6. Five Most Commonly Reported Engineering Concerns

Based on 242 substantive engineering-related responses:

### 1. What To Do Differently Next Time (93 responses)
Top themes:
- Better pre-experiment preparation
- Stricter deadlines on user requests
- More buffer time between experiments
- Improved communication with users

### 2. Engineering Changes Requested (87 responses)
Specific hardware needs:
- Diffractometer modifications
- Spectrometer improvements
- Chamber and detector shield upgrades
- Motor stack improvements
- Mirror mount replacements

### 3. Process Automation Requests (62 responses)
Strong demand for automating:
- Beamline/spatio-temporal alignment
- Timing procedures
- Scripting integration into DAQ2
- Gas flow control
- Standard position configurations

---

## 7. Messages to Management (Direct Quotes)

Key themes from staff messages to management:

**Infrastructure Stability:**
- "Fix timing drifts and jitter"
- "Stability. Minor changes to working configuration can cause lots of headaches"
- "S3DF needs more support"
- "Network issue not fully solved"

**Staffing and Workload:**
- "More staff/sleeping pods/location, Stability!"
- "People have a divided attention"
- "MFX needs a controls engineer"
- "More RAs promoted to scientist position"

**Scheduling:**
- "Schedule certainty"
- "Is 6am-6am still the best option"
- "Scheduling- more space in between experiments"
- "Have experiments start at the beginning of the week"
- "More contingency shifts in case things go bad"

**Process Improvements:**
- "Proposal changes hard cutoff"
- "Stricter deadlines on exp changes on repeat offenders"
- "More thorough proposal, (laser section is not specific enough)"

**Resources:**
- "More photons"
- "More time and more money"
- "tested spares (detectors, cables)"

---

## 8. SWOT Analysis

### Strengths

1. **High Publication Success**: ~60 experiments expect publications (60 "Yes" responses), average success rating 7.04/10 across 116 rated experiments

2. **Versatile Capabilities**: Successfully ran XLEAP, two-color FEL, THz experiments, attosecond science, protein crystallography

3. **Adaptive Problem-Solving**: Staff consistently found workarounds; "Great flexibility to get bonus beamtime. Coming out of power outage and everything more or less working is remarkable"

4. **Sample Delivery Innovation**: "roadrunner was an extremely successful sample delivery method"

### Weaknesses

1. **Sample Delivery Challenges**: Most mentioned technical topic (95 keyword occurrences) - pump failures, nozzle issues, contamination

2. **DAQ/Infrastructure Instability**: "daq2 is not stable, requires constant support, really really difficult to run user experiments in evenings or on weekends"

3. **Beam and Laser Issues**: 83 beam mentions, 82 laser mentions - alignment, timing, power issues

4. **S3DF Dependencies**: 17 mentions; "S3DF - completely down, makes it impossible to take data. Communication for SD3F team was difficult (took 6-8h to get response)"

5. **Staff Burnout Risk**: Overwork theme in safety responses; "overworking lcls staff to maximum... Extremely unsafe and resulting in a loss of instrument team morale"

### Opportunities

1. **Automation Investment**: 62 requests for process automation could significantly reduce repetitive workload

2. **Scheduling Optimization**: Multiple suggestions for better experiment timing (weekday starts, buffer time)

3. **User Preparation**: Enforcing stricter proposal requirements and deadlines could reduce last-minute chaos

4. **Documentation**: Creating troubleshooting guides for common issues (timing, DAQ, S3DF)

5. **Single-Person Search**: Requested multiple times as efficiency improvement

### Threats

1. **Reputation Risk**: "user feels we are unstable compared to other facilities, word of mouth spreads in scientific community, not a good look"

2. **Staff Retention**: Burnout from instability and off-hours support demands

3. **Multiplexing Conflicts**: "We should be careful about multiplexing" - resource contention between hutches

4. **International User Logistics**: "border control messed up document that prevented a user from coming on site"

5. **Downtime Cascade**: Major system failures (DAQ, S3DF, timing) can consume entire shifts

---

## Statistical Summary

| Metric | Value |
|--------|-------|
| Total experiments | 121 |
| Unique POCs | 88 |
| Substantive comments analyzed | 1,513 (XCS Run 24 only) |
| Average success rating | 7.04/10 (n=116) |
| Expecting publication | ~60 (Yes) + ~15 (Maybe/Likely) |

---

## Correction Note

**This report was corrected on 2026-01-12.** The original version incorrectly included keyword counts from ALL instruments in the database (387 sheets), not just XCS Run 24 (123 sheets). The corrected analysis filters to `experiment_id IS NOT NULL` to include only XCS Run 24 data.

---

## Comparison Notes

This direct exploration surfaced **sample delivery issues** as the #1 technical concern by keyword frequency, followed closely by beam and laser issues. The direct approach also captured "message to management" feedback about scheduling, international user challenges, and multiplexing concerns that don't fit neatly into standard categories.
