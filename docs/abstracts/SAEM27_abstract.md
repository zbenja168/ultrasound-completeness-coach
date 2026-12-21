# SAEM27 research abstract: submission version

Prepared 2026-12-20 from the rig feasibility abstract (Claude Doc https://claude.ai/artifact/QUVXDt82yxAHtRhVvS2GAH) and docs/BENCH_2026-10-30_RESULTS.md. SAEM27 rules: title 100 characters excluding spaces; body 2,050 characters excluding spaces; four sections, headings added by the portal; no tables or figures. Submissions close Tuesday, January 5, 2027. Portal: https://saem.secure-platform.com/saem27

Bracketed [SESSION 3] text is a slot for the known-omission bench session with the printed cube. Fill it if the session is run before January 5; otherwise delete every bracket and the abstract is complete as the October results.

Counts (characters excluding spaces): title 88; body 1731 without the slots; about 1988 with the slots filled with realistic results, under the 2,050 limit.

## Title

Phone-camera tracking of an ultrasound probe to map sweep coverage: a low-cost bench feasibility study

## Background

Novice ultrasound operators often fail to image part of the target organ, and the omission is caught only when an instructor watches the scan. Software that maps which parts of a volume a sweep has imaged could give that feedback automatically, but suitable probe trackers cost thousands of dollars and are rare in teaching labs. We tested whether a smartphone camera watching a printed fiducial cube on the probe, with an HDMI capture card recording the display, tracks the probe well enough to build a coverage map from real scans.

## Methods

Two bench sessions on a GE Venue Go with an abdominal phantom. In session 1 the cube was tracked in a median of 23 percent of frames; the causes (no white marker margin, hand occlusion, camera 75 cm away) were corrected for session 2, in which two operators each performed scripted full, partial and camera-blocked sweeps and a known-distance slide along a printed chessboard. Each ultrasound frame was placed in a 1 mm voxel map from the tracked probe pose. Outcomes were tracking uptime, still-probe noise, known-distance error, and the overlap (Dice coefficient) between the two operators' coverage maps. [SESSION 3, if run: On a phantom with N marked regions, one operator performed X complete sweeps and Y each omitting one assigned region; the software named the uncovered region blind to the assignment.]

## Results

After the rig changes the cube was tracked in 87 to 97 percent of frames during sweeps and slides and in 48 to 66 percent of partial and camera-blocked takes. Still-probe position noise was 0.2 to 0.5 mm per axis. Four slides of 38 to 95 mm were measured with a mean absolute error of 2.3 mm (worst 5.8 mm). Coverage maps from real frames had the shape of the sweeps; the two operators' full sweeps overlapped with a Dice coefficient of 0.69, and partial sweeps scored 0.36 to 0.44 against a full sweep. Clock alignment between phone and capture (about 0.3 seconds) was the main residual error. [SESSION 3, if run: The omitted region was named correctly in Z of Y sweeps; mean absolute score error against verified coverage was W points.]

## Conclusion

Parts costing under 300 dollars beyond the machine tracked the probe to within a few millimeters and produced coverage maps from real scans on an unmodified clinical machine. A measured image-to-probe calibration and a shared clock are the remaining rig fixes [SESSION 3, if run: delete the preceding sentence and write: The known-omission test showed the map identifies the region a scanner skipped]. Validation against blinded expert ratings of novice sweeps is the next step.

## Portal fields

- Research category: Ultrasound (alternatives: Simulation, Education).
- Authors: Benjamin Zheng and Vahdeta Suljic, co-first authors; Sally Lin and Ashleigh Lacey, shared second authors; Kevin Kunkler, MD; Patrick Brooks, MD, FASCRS (confirm whether he takes the senior position). Affiliation: Alice L. Walton School of Medicine, Bentonville, Arkansas.
- Presenting author: to decide between Ben and Vahdeta; the presenter registers for the day they present and completes the SAEM disclosure form.
- Ethics attestation: bench study on a phantom, no human subjects, no IRB review required.
- Not previously published or presented at a national meeting.
