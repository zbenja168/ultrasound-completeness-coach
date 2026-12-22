# SAEM27 research abstract: submission version

Prepared 2026-12-20 from the rig feasibility abstract (Claude Doc https://claude.ai/artifact/QUVXDt82yxAHtRhVvS2GAH) and docs/BENCH_2026-10-30_RESULTS.md. SAEM27 rules: title 100 characters excluding spaces; body 2,050 characters excluding spaces; four sections, headings added by the portal; no tables or figures. Submissions close Tuesday, January 5, 2027. Portal: https://saem.secure-platform.com/saem27

Bracketed [SESSION 3] text is a slot for the known-omission bench session with the printed cube. Fill it if the session is run before January 5; otherwise delete every bracket and the abstract is complete as the October results.

Counts (characters excluding spaces): title 88; body 1726 without the slots (2036 including spaces); about 1983 with the slots filled with realistic results. Background and Methods revised 2026-12-22 after Dr. Brooks's comments; Results and Conclusion trimmed so the body also fits if the portal counts spaces.

## Title

Phone-camera tracking of an ultrasound probe to map sweep coverage: a low-cost bench feasibility study

## Background

Complete imaging of the target organ is a core competency for novice operators of point-of-care ultrasound (POCUS). Confirming complete coverage by direct instructor observation is difficult when one instructor supervises many learners. Automated coverage mapping could give learners objective feedback, but commercial probe-tracking systems are expensive and uncommon in teaching laboratories. This study aimed to determine whether a low-cost, smartphone-based probe-tracking system tracks the probe accurately enough to map the volume covered by an ultrasound sweep.

## Methods

This was a two-session bench feasibility study on a GE Venue Go with an abdominal phantom. In session 1 the cube was tracked in a median of 23 percent of frames; the causes (marker margin, hand occlusion, camera distance) were corrected for session 2, in which two operators each performed scripted full, partial and camera-blocked sweeps and a known-distance slide along a printed chessboard. Each ultrasound frame was placed in a 1 mm voxel map from the tracked probe pose. Outcomes were tracking uptime, still-probe noise, known-distance error, and the overlap (Dice coefficient) between the two operators' coverage maps. [SESSION 3, if run: On a phantom with N marked regions, one operator performed X complete sweeps and Y each omitting one assigned region; the software named the uncovered region blind to the assignment.]

## Results

After the rig changes the cube was tracked in 87 to 97 percent of frames during sweeps and slides and in 48 to 66 percent of partial and camera-blocked takes. Still-probe noise was 0.2 to 0.5 mm per axis. Slides of 38 to 95 mm were measured with a mean absolute error of 2.3 mm (worst 5.8 mm). The two operators' full-sweep coverage maps overlapped with a Dice coefficient of 0.69, and partial sweeps scored 0.36 to 0.44 against a full sweep. Clock alignment between phone and capture (about 0.3 seconds) was the main residual error. [SESSION 3, if run: The omitted region was named correctly in Z of Y sweeps; mean absolute score error against verified coverage was W points.]

## Conclusion

Parts costing under 300 dollars beyond the machine tracked the probe to within a few millimeters and produced coverage maps from real scans on an unmodified machine. A measured image-to-probe calibration and a shared clock are the remaining rig fixes [SESSION 3, if run: delete the preceding sentence and write: The known-omission test showed the map identifies the region a scanner skipped]. Validation against blinded expert ratings is the next step.

## Portal fields

- Research category: Ultrasound (alternatives: Simulation, Education).
- Authors: Benjamin Zheng and Vahdeta Suljic, co-first authors; Sally Lin and Ashleigh Lacey, shared second authors; Kevin Kunkler, MD; Patrick Brooks, MD, FASCRS, senior (last) author, decided 2026-12-20. Affiliation: Alice L. Walton School of Medicine, Bentonville, Arkansas.
- Presenting author: to decide between Ben and Vahdeta; the presenter registers for the day they present and completes the SAEM disclosure form.
- Ethics attestation: bench study on a phantom, no human subjects, no IRB review required.
- Not previously published or presented at a national meeting.
