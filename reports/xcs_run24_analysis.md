# XCS Run 24 Experiment Closeout Analysis

**Source Data**: `artifacts/xcs_run24_closeout_data.dat`
**Analysis Date**: January 2026

---

## 1. Instrument Discussed

The instrument discussed in these reports is **XCS (X-ray Correlation Spectroscopy)** at LCLS.

---

## 2. Experiments Reviewed

A total of **121 unique experiments** were reviewed from Run 24. The experiments span a wide range of scientific disciplines including ultrafast dynamics, protein crystallography, combustion studies, and attosecond science.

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

Based on analysis of technical issues reported across all experiments:

### 1. DAQ Issues (reported ~40+ times)
The most frequent problem category, including:
- DAQ crashes and instabilities requiring restarts
- AMI monitoring node failures
- Server failures requiring power cycling
- Data mover issues
- Jungfrau detector issues (gain switching, visualization problems)
- HSD issues
- S3DF outages and slowness

**Representative comments:**
- "wave8s and HR_mono_encoder failing the DAQ"
- "DAQ issue related to a failing node, data mover issue"
- "issues with crashing every 30 minutes"
- "Lots of server failures. Server resets stopped working and we needed to start power cycling"

### 2. Controls and Motion Issues (reported ~25+ times)
Problems with motor controls and IOCs:
- Slit motor failures and position loss
- Unresponsive motors requiring restarts
- Attenuator position errors
- Undulator move failures
- PMPS issues
- IOC restarts needed

**Representative comments:**
- "Lost center of the slit due to slit motor issue"
- "Undulator moves failing unpredictably"
- "Pegasus X motor moves very slowly"
- "MPOD needed to be restarted"

### 3. Machine/Beam Delivery Issues (reported ~20+ times)
FEL and accelerator-related problems:
- Beam drops and fluctuations
- Machine trips
- Klystron failures
- Extended tune-up times for advanced modes (XLEAP, two-color)
- Beam instabilities

**Representative comments:**
- "Beam drops and fluctuations frequently due to construction"
- "FEL down time due to Klystron failure"
- "Extended tuning time for the two-color FEL. Most of the first three shifts were spent tuning"

### 4. Timing System Issues (reported ~15+ times)
Timing drift and synchronization problems:
- Timing drifts compromising data quality
- TPR drifts
- Timetool correction issues
- Need to re-find time zero
- Laser-X-ray timing synchronization

**Representative comments:**
- "Timing drift sometimes better and worse"
- "Timing drifts were a constant challenge"
- "Timing jump, timetool correction not behaving properly"

### 5. Sample Delivery Issues (reported ~15+ times)
Problems with sample delivery systems:
- Nozzle clogging
- Pump failures and leaking
- Needle valve issues
- Sample contamination
- Jetting incompatibilities

**Representative comments:**
- "The cryostat exhaust had too much condensation and created water dripping"
- "Needle valve was not opening"
- "Acetonitrile delivery didn't work"
- "micro-bubbles that killed pump"

---

## 5. Safety Issues Reported

Safety concerns identified across experiments:

### Personnel/Fatigue Issues (most common)
- **Overworking/long shifts**: Multiple reports of staff working excessive hours, 24-hour shifts, 6 night shifts in a row
- "overworking lcls staff to maximum for daq2, detectors... Extremely unsafe and resulting in a loss of instrument team morale"
- "Probably running long shifts"
- "24 hour shift + metal stairs is a bad combination"
- "People needed to work late and come early the next morning"

### Equipment/Infrastructure Hazards
- **Cable management**: "Messy cables for detector equipment" creating hazards; cables blocking TC entry
- **Slippery surfaces**: "catwalk is slippery during quick transitions"
- **Space constraints**: "too many setup components, which made space in the hutch limited"
- **Ladder safety**: "Users needed a reminder on correct ladder use"; "insufficient height on the ladder"
- **Head bump hazard**: "Ezra bumped his head, will pad"

### Sample/Chemical Handling
- **Sample spill**: "sample spilled, but secondary container contained leak" (1008556)
- **Combustion reaction risk**: Listed as biggest risk during experiment (1008534)
- **Chemical concerns**: "chemicals could have been more thought out"
- **Contamination risk**: "Removing clogged sample lines could have contaminated beamline"
- **Solvent handling**: "too much solvents, no off shift to pump off"

### Equipment Damage Risks
- **Laser damage**: "High peak power laser, risking damaging the pinholes"
- **Turbo pump risk**: "Blowing up the turbos with too much gas load"
- **Compressor swaps**: "swap to flow compressor mid experiment"

### Other Notable Issues
- Emergency handle broken preventing hutch search (1012517)
- RP issue with DG2 lens (1008951)
- Hearing protection difficulties with cryo equipment (1008480)
- Laser bridge hitting TV screen (1008480)

---

## 6. Five Most Commonly Reported Engineering Concerns

### 1. Automation of Repetitive Processes (reported ~20+ times)
Strong demand to automate manual tasks:
- Timing and alignment procedures
- Beamline alignment
- Spatio-temporal alignment
- Gas flow control (He flow, PLC integration)
- Knife edge scans
- Fixed target scripting
- Delay scan implementations

**Representative requests:**
- "beamline alignment, spatio temporal alignment"
- "autorun should be auto again"
- "Knife edge scan would be nice if automated"
- "scripts into DAQ2 for use, took up a lot of time"

### 2. Hardware Modifications and Repairs (reported ~15+ times)
Specific equipment improvements needed:
- Diffractometer modifications
- Spectrometer improvements (XLJ, von Hamos)
- Chamber extensions and modifications
- Detector shields for high-temperature experiments
- Motor stack improvements for fixed target
- Mirror mount improvements
- Periscope overhaul

**Representative requests:**
- "diffractometer modifications"
- "the chip for fixed target at xlj needs work"
- "mirror mount isn't amazing"
- "periscope overhaul"

### 3. Documentation and Procedures (reported ~10+ times)
Need for better documentation:
- Split & Delay alignment documentation
- Troubleshooting guides for common failures
- cVMI drawings need updating
- Better communication with engineering

**Representative requests:**
- "Split & Delay documentation for alignment"
- "need to improve shielding of XTCS, need a better way to diagnose and estimate the source of noise"

### 4. Sample Delivery and Environment Improvements (reported ~10+ times)
Sample handling infrastructure:
- Better detector shields
- Improved sample chambers (vacuum operation)
- Better nozzle options
- Prior pump testing with larger samples
- More reservoirs

**Representative requests:**
- "run sample at hotter temps, which would require better detector shields"
- "run in vacuum chamber to clear up background"
- "drop in demand, prior pump testing with larger protein samples"

### 5. Hutch and Infrastructure (reported ~8+ times)
Facility improvements:
- 1-person search capability requests
- Better cable management
- Temperature control (hutch temperature fluctuations affecting laser)
- More set positions for standard configurations
- Space optimization

**Representative requests:**
- "can we make a 1-person search?"
- "temperature fluctuations in hutch are not good for the laser"
- "more set positions so we don't have to change the standard configuration every time"

---

## 7. SWOT Analysis

### Strengths

1. **High Scientific Success Rate**: The majority of experiments achieved their goals (ratings typically 6-9 out of 10), with many expected to result in publications. Several experiments reported ratings of 9-10.

2. **Adaptable and Supportive Staff**: Staff frequently praised for going above and beyond, including off-shift work to fix issues. "Staff are frequently praised for their support."

3. **Versatile Experimental Capabilities**: Successfully supported diverse experiments including:
   - Liquid scattering
   - Combustion reactions
   - Large protein studies
   - Attosecond science (XLEAP)
   - Two-color FEL experiments
   - THz experiments

4. **Strong User Collaboration**: Most user groups described as experienced and participative. First-time capabilities demonstrated (e.g., "first thz exp at XCS", "first direct measurement" of attosecond pulses).

5. **Problem-Solving Culture**: Teams consistently found workarounds and solutions to keep experiments running despite challenges.

### Weaknesses

1. **Unreliable Core Systems**: DAQ, controls, and timing systems consistently reported as unstable, causing crashes, data collection interruptions, and significant inefficiencies.

2. **Infrastructure Failures**: Critical components (compressors, sample delivery pumps, slit motors, data movers) failed during experiments, leading to significant downtime.

3. **Inefficient Setup Procedures**: Alignment and setup procedures noted as time-consuming. "DAQ, laser outcoupling" cited as major inefficiencies.

4. **Documentation Gaps**: Lack of documentation for complex procedures (e.g., Split & Delay alignment) causes repeated troubleshooting.

5. **Inconsistent User Preparedness**: Some user groups made last-minute requests or were inadequately prepared, requiring extensive extra support.

### Opportunities

1. **Targeted Infrastructure Investment**: Frequent, specific technical problems provide clear justification for investing in:
   - More robust DAQ servers
   - Improved motion controllers
   - Better compressor systems
   - Timing system upgrades

2. **Process Automation**: Clear demand for automating:
   - Beamline alignment
   - Timing procedures
   - Gas flow control
   - Standard scripting into DAQ2

3. **Improved User Onboarding**: Strengthen pre-experiment planning, enforce stricter deadlines for requests, better manage expectations. "next time last min request will aim to be rejected"

4. **Documentation Development**: Creating comprehensive guides for troubleshooting and complex procedures would reduce downtime and staff burden.

5. **Single-Person Search**: Multiple requests suggest this would significantly improve operational efficiency.

### Threats

1. **Significant Beamtime Loss**: Major failures (DAQ, machine trips, compressor failures) resulted in hours or shifts of lost beamtime, directly impacting scientific output. "Very significant amount of tune-up time for XLEAP limited the amount of data we were able to collect"

2. **Sample and Resource Waste**: Failures led to sample loss and early experiment termination in some cases. "a lot of sample lost"

3. **Personnel Burnout**: Frequent need for off-shift work and crisis management strains staff. "Extremely unsafe and resulting in a loss of instrument team morale"

4. **Safety Risks**: Issues with cabling, fatigue from long shifts, space constraints, and equipment hazards create risk of accidents. "24 hour shift + metal stairs is a bad combination"

5. **Reliability Perception**: Recurring technical issues may affect user confidence and future proposal submissions. "DAQ was not reliable, FEL delivery was not reliable"

---

## Summary Statistics

- **Total experiments analyzed**: 121
- **Experiments with success ratings**: ~80
- **Average success rating**: ~7.0/10 (estimated from available data)
- **Experiments expecting publication**: Majority (~70%)
- **Most common issue category**: DAQ/Data Acquisition
- **Most common safety concern**: Staff overwork/fatigue
- **Most requested improvement**: Process automation
