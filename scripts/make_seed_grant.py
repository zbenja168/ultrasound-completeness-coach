"""Build the AWSOM MS2 Student Research Seed Grant application (Part II of the RFP) as a Word file.

Output: docs/grant/Zheng_Benjamin_MS2SeedGrant_2026.docx. Convert to PDF with LibreOffice:
  soffice --headless --convert-to pdf --outdir docs/grant docs/grant/Zheng_Benjamin_MS2SeedGrant_2026.docx

Sections follow the form (A to K). The narrative (B to E) must stay within 3 single-spaced pages at 11 pt.
The text is the submission version of the Claude Doc draft (https://claude.ai/artifact/BXJTa9PsQoQZVKKLSXZwqR),
condensed and in American spelling. Ben Zheng, 2026-12-02.
"""
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "grant"
FIGURE = ROOT / "docs" / "figures" / "bench_2026-10-30" / "grant_figure_bench.png"
OUT = OUT_DIR / "Zheng_Benjamin_MS2SeedGrant_2026.docx"

BOX, TICK = "☐", "☒"
FONT = "Calibri"
BODY_PT = 11

doc = Document()
for s in doc.sections:
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)

st = doc.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(BODY_PT)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st.paragraph_format.space_after = Pt(3)
st.paragraph_format.space_before = Pt(0)
st.paragraph_format.line_spacing = 1.0


def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def para(text="", bold_lead=None, size=BODY_PT, after=3, italic=False, align=None, keep=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    if keep:
        p.paragraph_format.keep_with_next = True
    if align:
        p.alignment = align
    if bold_lead:
        r = p.add_run(bold_lead + " ")
        r.bold = True
        r.font.size = Pt(size)
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.italic = italic
    return p


def heading(text, new_page=False):
    p = doc.add_paragraph()
    if new_page:
        p.paragraph_format.page_break_before = True
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return p


def table(rows, widths, header=True, size=10, bold_first_col=False):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.autofit = False
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.width = Inches(widths[j])
            c.text = ""
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(val)
            r.font.size = Pt(size)
            if (header and i == 0) or (bold_first_col and j == 0):
                r.bold = True
            if header and i == 0:
                shade(c, "E7EEF6")
            if val in (BOX, TICK, "X"):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout")
    lay.set(qn("w:type"), "fixed")
    tblPr.append(lay)
    grid = t._tbl.tblGrid
    for j, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[j] * 1440)))
    for j, w in enumerate(widths):
        for cell in t.columns[j].cells:
            cell.width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def checkbox_line(items, size=BODY_PT):
    """items: list of (checked, label) pairs laid out two per line."""
    for k in range(0, len(items), 2):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(3.4))
        for n, (checked, label) in enumerate(items[k:k + 2]):
            r = p.add_run((TICK if checked else BOX) + " ")
            r.font.name = "Segoe UI Symbol"
            r._element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI Symbol")
            r.font.size = Pt(size)
            r2 = p.add_run(label)
            r2.font.size = Pt(size)
            if n == 0 and len(items[k:k + 2]) > 1:
                p.add_run("\t")


# ---------------------------------------------------------------- title
p = para("MS2 Student Research Seed Grant Application", size=14, after=0, align=WD_ALIGN_PARAGRAPH.CENTER)
p.runs[0].bold = True
para("Alice L. Walton School of Medicine, Research Education. Part II, sections A to K.", size=10, after=8,
     align=WD_ALIGN_PARAGRAPH.CENTER)

# ---------------------------------------------------------------- A
heading("A. Applicant and Mentor Information")
table([
    ["Student name", "Benjamin Zheng"],
    ["AWSOM email", "benjamin.zheng@alwmed.org"],
    ["Project title", "Does an automated coverage map know when a novice's thyroid ultrasound sweep is incomplete? Validity of a completeness coach for point-of-care ultrasound training"],
    ["Faculty mentor name", "Patrick Brooks, MD, FASCRS"],
    ["Mentor title/affiliation", "Director, Clinical Integration Education and Associate Professor, Department of Medical Education, Alice L. Walton School of Medicine"],
    ["Mentor email", "patrick.brooks@alwmed.org"],
], [1.9, 4.6], header=False, bold_first_col=True)

# ---------------------------------------------------------------- B
doc.add_page_break()
heading("B. Project Summary / Abstract")
ABSTRACT = [
    "Point-of-care ultrasound (POCUS) is part of the AWSOM curriculum. A common novice error is never imaging part "
    "of the organ, and an incomplete sweep is usually caught only when an instructor watches the scan, so students "
    "practicing alone get no feedback. We have built a completeness coach: a webcam tracks a printed marker cube on "
    "the probe, the ultrasound video is captured from the machine's video output, and software maps which parts "
    "of a target volume were imaged. The coach names what is missing (\"left "
    "lobe, lower pole\") and scores the sweep from 0 to 100; it does not detect pathology. Offline, with simulated "
    "tracking error on public optically tracked data, the coach's map overlapped the reference map by 92 percent; "
    "on the simulation lab's GE Venue Go the cube was tracked in 87 to 97 percent of sweep frames.",
    "This pilot validation study asks how strongly the coach's score is associated with blinded expert rating of "
    "novice thyroid sweeps. Phase 1 (phantom, not human subjects) measures accuracy on sweeps with independently "
    "verified scripted omissions and sets a go/no-go checkpoint. Phase 2 enrolls 16 student scanners and 8 healthy "
    "adult volunteers; a faculty reference sweep defines each thyroid volume, then each scanner performs "
    "three sweeps, two with a randomly assigned region to omit. Two POCUS-credentialed faculty rate the "
    "sweeps blind to the coach's output and the assigned omission; their rating is the reference standard. We will "
    "report the association between coach score and expert rating with clustering-aware uncertainty, "
    "per-region sensitivity and specificity, inter-rater agreement and feasibility.",
    "If the score tracks expert judgment, a low-cost add-on to any machine with a video output can give trainees "
    "immediate, objective feedback on sweep completeness, and this pilot will size the confirmatory study. Products: "
    "an AWSOM Research Day poster and a national meeting abstract.",
]
for a in ABSTRACT:
    para(a)
n_abstract = sum(len(a.split()) for a in ABSTRACT)
assert n_abstract <= 300, n_abstract

# ---------------------------------------------------------------- C
heading("C. Research Question or Objective and Significance")
para("In thyroid sweeps performed by novice medical students, how strongly is the completeness coach's automated score associated with blinded expert rating of sweep completeness, and how precisely can a pilot of this size estimate that association?", bold_lead="Primary question.")
para("(1) Phantom accuracy against independently verified coverage, with a go/no-go checkpoint (not human subjects). (2) Association with blinded expert rating in novice sweeps on healthy volunteers, with per-region sensitivity and specificity. (3) Feasibility: setup time, tracking uptime, acceptability, usability.",
     bold_lead="Aims.")
para("Image interpretation is taught and tested extensively; whether the trainee imaged the whole organ is assumed, because checking it needs a faculty member watching the sweep or reviewing a clip. Objective coverage measurement has required research optical tracking systems costing tens of thousands of dollars; our coach uses a printed cube, a webcam and a capture card, under 300 dollars in parts, on any machine with a video output. It has been tested offline and on the bench. It has not been tested against expert judgment on real scans. This pilot supplies the first validity evidence and the variance estimates needed to size a confirmatory study. The coach does not detect pathology or make any diagnostic claim.",
     bold_lead="Significance and gap.")

# ---------------------------------------------------------------- D
heading("D. Methods and Analysis Plan")
para("Prospective, two-phase pilot validation study comparing an automated completeness score with blinded expert rating as the reference standard: Phase 1 on phantoms (no human subjects), Phase 2 with healthy adult volunteers as scan models and medical students as scanners.", bold_lead="Design.")
para("AWSOM simulation lab, GE Venue Go with the L4-12t-RS linear probe. The coach adds a printed marker cube on a 3D-printed mount clipped to the probe handle, a webcam within 30 cm of the scanning area, a USB HDMI capture card on the machine's video output and a laptop; nothing on the machine is modified. Each frame is placed from the tracked probe position in a 3D map of 1 mm cells, and a cell is credited only where the frame carries echo signal at or beyond it, so shadow and loss of skin contact earn no credit. On a phantom the target volume is the known geometry. On a volunteer it is the volume imaged in one reference sweep by a credentialed faculty member, which the software splits by position into five regions: right and left lobes, each divided into upper and lower pole, plus the isthmus. Student sweeps are compared with that reference in the webcam's fixed frame, so the volunteer holds position (head rest, skin marks, sweeps under a minute) and the reference is repeated if they move. The coach reports a 0 to 100 score and the percentage of each region imaged.",
     bold_lead="Apparatus and how the coach works.")
para("On a gelatin thyroid-shaped phantom with beads at known positions in each region, I perform 40 scripted sweeps: 10 complete, 20 each omitting one assigned region, and 10 complete with the camera covered for five seconds mid-sweep. Coverage is verified independently of the tracker: an overhead camera records the probe path over a printed grid, and a region counts as imaged only if its beads appear in the ultrasound video. Outcomes: score error against verified coverage, whether the named missing region matches the verified omission, tracking error on 50 and 100 mm ruler slides, setup time. Go/no-go for Phase 2: tracking uptime at least 90 percent, mean absolute score error 10 points or less, the missing region named correctly in at least 18 of 20 omission sweeps, setup under 15 minutes. If any criterion fails, month 3 goes to rig fixes and a repeat, and Phase 2 is compressed into month 4.",
     bold_lead="Phase 1, phantom accuracy and checkpoint (months 1 to 2).")
para("Scanners: 16 MS1 or MS2 students who have completed the introductory POCUS session and performed fewer than 10 thyroid scans. Models: 8 healthy adults aged 18 or over with no known thyroid disease, neck surgery or neck radiation; each is scanned by two scanners (about 45 minutes). After a 10-minute orientation, each scanner performs three sweeps on one model in randomized order: one complete and two with a region to skip drawn from a sealed envelope, balanced across scanners. The display is turned away during scanning; the effect of feedback is a question for a later study. Afterwards the scanner completes a short acceptability questionnaire and the System Usability Scale. Two POCUS-credentialed faculty, selected with my mentor, independently rate all 48 de-identified clips in random order, blind to the coach's output and the assigned omission, using the Appendix K form (global rating 1 to 5; per region adequately imaged, not adequately imaged or cannot tell). An instruction to skip a region does not prove it was skipped, and scanners may miss other regions, so the reference standard is the raters' judgment and the assigned omission is treated as the experimental condition. Disagreements are resolved by consensus; agreement statistics use the independent ratings.",
     bold_lead="Phase 2, association with expert rating (months 3 to 4).")
para("Primary: Spearman correlation between coach score and expert global rating across the 48 sweeps, with a 95 percent confidence interval from a cluster bootstrap that resamples scanners with their three sweeps together; a linear mixed model with crossed random effects for scanner and model gives the model-based estimate. We report this as a measure of association and do not claim agreement. Secondary: area under the ROC curve of the coach score for an expert-rated incomplete sweep (rating 3 or below); sensitivity and specificity of a coach flag (region under 50 percent covered) against the experts' per-region judgment, intervals clustered by scanner; rater agreement by kappa. Phase 1: mean absolute score error and the proportion of verified omissions correctly named, with exact 95 percent intervals. My mentor advises on the analysis and we will request biostatistical support for the clustered models through Research Education. Sample size: the pilot tests no hypothesis; with a within-scanner correlation of 0.3 the 48 sweeps give an effective sample of about 30 and a 95 percent interval of about 0.45 to 0.85 around an expected correlation of 0.70.",
     bold_lead="Analysis plan.")
para("On the public TUS-REC 2024 and 2025 datasets we replaced the optical poses with poses corrupted to published marker-tracker error levels; the rebuilt map overlapped the optically tracked map with a Dice coefficient of 0.92, and gap bridging kept the score within 3 percent during simulated five-second camera dropouts. These figures come from simulation. We have also run the system twice on the lab's GE Venue Go (abdominal phantom, phone camera). The first session (2026-10-22) proved the capture chain but tracked the cube in a median of 23 percent of frames, for rig reasons we identified and fixed (marker margin, hand occlusion, camera distance). On 2026-10-30 the cube pose was recovered in 87 to 97 percent of sweep frames, a still probe scattered by less than 0.5 mm, slides of 38 to 95 mm had a mean absolute error of 2.3 mm, and we obtained the first coverage maps from real frames, two operators' full sweeps overlapping with a Dice of 0.69 (Figure 1). A measured image-to-probe calibration and a hardwired camera-to-capture clock remain for Phase 1.",
     bold_lead="Preliminary data.")
fig_p = doc.add_paragraph()
fig_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
fig_p.paragraph_format.space_after = Pt(2)
fig_p.paragraph_format.keep_with_next = True
fig_p.add_run().add_picture(str(FIGURE), width=Inches(3.9))
para("Figure 1. Bench sessions on the lab's GE Venue Go. A: marker cube and calibration board. B: camera view, both visible faces found. C: tracking uptime per maneuver, improvised (2026-10-22) against corrected rig (2026-10-30), with the Phase 1 criterion. D: known-distance slide, mean error 2.3 mm. E: coverage map from a real full sweep.", size=9, after=6)
para("Phase 1 needs no IRB approval and proceeds while Phase 2 is under review. The printed mount for the linear probe is due at the end of February; Phase 1 runs on the current cube mount and the accuracy slides are repeated on the printed mount before Phase 2. Faculty time: about 3 hours per rater plus eight 10-minute reference sweeps.",
     bold_lead="Risks and mitigation.")

# ---------------------------------------------------------------- E
heading("E. Student Role and Learning Goals")
para("I originated the project after an M2 ultrasound lab and have led it since. I defined the scope, chose the thyroid as the first target, directed the offline validation, organized and ran both bench sessions, and with Vahdeta Suljic traced the first session's tracking failure to the rig and corrected it. For this study I will write the protocol and IRB application, design the rating form and randomization, recruit scanners and models, run every scanning session, perform all Phase 1 sweeps, de-identify and organize the recordings, coordinate the raters, carry out the analysis with my mentor's guidance, and write the poster and abstract.",
     bold_lead="My contribution.")
para("My classmate Vahdeta Suljic (MS2) built and maintains the tracking rig and capture software, runs it at sessions and contributes to the study design. Classmates Sally Lin and Ashleigh Lacey (MS2) are project team members who help run the study. The simulation lab (Kevin Kunkler, MD) provides the machine, room time and the printed probe mounts. My mentor, Patrick Brooks, MD, FASCRS, a colorectal surgeon who directs Clinical Integration Education, brings surgical imaging judgment and direct access to the curriculum in which the coach would be used.",
     bold_lead="What others contribute.")
para("Designing a blinded, randomized validity study; writing an IRB protocol and an incidental-findings plan; association and agreement statistics for clustered data; presenting technical work to a clinical audience.",
     bold_lead="Skills I expect to develop.")
para("We will meet every two weeks for the six months. My mentor will review the IRB submission, help select and brief the raters, review volunteer clips for incidental findings, review the analysis and co-author the abstract and poster (Section I).",
     bold_lead="Working with my mentor.")

# ---------------------------------------------------------------- F
heading("F. Project Timeline", new_page=True)
para("Project period December 16, 2026 to June 30, 2027. M1 = mid-December to mid-January; M6 = June.", size=10)
X, _ = "X", ""
table([
    ["Project activity", "M1", "M2", "M3", "M4", "M5", "M6"],
    ["Finalize protocol, rating form, randomization", X, _, _, _, _, _],
    ["Submit IRB application", X, _, _, _, _, _],
    ["Phase 1 phantom sweeps and accuracy analysis", X, X, _, _, _, _],
    ["Go/no-go checkpoint on Phase 1 results", _, X, _, _, _, _],
    ["Recruit scanners and models (after IRB approval)", _, X, X, _, _, _],
    ["Phase 2 scanning sessions", _, _, X, X, _, _],
    ["Expert rating of cine clips", _, _, _, X, _, _],
    ["Clean and manage data", _, _, X, X, X, _],
    ["Analyze and interpret findings", _, _, _, _, X, _],
    ["Meet with mentor (every two weeks)", X, X, X, X, X, X],
    ["Midpoint progress update", _, _, X, _, _, _],
    ["Prepare abstract and poster", _, _, _, _, X, X],
    ["AWSOM Research Day presentation", _, _, _, _, _, X],
    ["Submit final report", _, _, _, _, _, X],
], [3.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5])

# ---------------------------------------------------------------- G
heading("G. Budget and Budget Justification")
para("Total requested: $1,180 of the $1,600 maximum. The ultrasound machine, lab time, laptop, software, 3D printing and the capture card already purchased by the team are not charged to the grant.", size=10)
table([
    ["Budget item", "Amount requested", "Brief justification"],
    ["Research supplies/materials", "$400",
     "Probe covers and gel for 48 volunteer sweeps ($60); printed marker sheets, cube stock and mount hardware ($60); webcam with clamp mount for the lab ($70); HDMI and USB extension cables ($30); 1 TB external drive for encrypted storage of the recordings, about 1 GB per sweep ($80); gelatin, beads and mold materials for the thyroid-shaped phantom ($100)"],
    ["Participant incentives", "$480",
     "16 student scanners at $15 ($240) and 8 volunteer models at $30 ($240), as gift cards, subject to IRB approval"],
    ["Survey/data collection/transcription", "$0",
     "Rating forms and the usability questionnaire are collected on paper or in the school's survey tool"],
    ["Software or analytic support", "$0", "Analysis in Python, open source"],
    ["Poster/abstract/dissemination", "$300",
     "Poster printing for AWSOM Research Day ($150); abstract submission fee for a national ultrasound-education meeting ($150)"],
    ["Other approved project expense", "$0", ""],
    ["TOTAL REQUESTED", "$1,180", ""],
], [1.9, 1.1, 3.5])

# ---------------------------------------------------------------- H
heading("H. Anticipated Compliance Pathway", new_page=True)
checkbox_line([
    (True, "Human subjects research (Phase 2)"), (True, "Not human subjects research (Phase 1, phantoms only)"),
    (False, "Exempt research"), (False, "Quality improvement"),
    (False, "Secondary data analysis"), (False, "Chart review"),
    (True, "Survey or interview study (post-scan questionnaires)"), (False, "Use of protected health information"),
    (False, "Community partner involvement"), (False, "External site approval required"),
    (False, "Data use agreement required"), (False, "Not applicable / unsure"),
], size=10)
para("", after=2)
para("IRB review of Phase 2 through the IRB designated for AWSOM human-subjects research, submitted in month 1 with the mentor as principal investigator. Diagnostic ultrasound of healthy adults is a minimal-risk, non-invasive procedure; we anticipate expedited review rather than exemption because volunteers undergo an imaging procedure. Written informed consent from both scanners and models. Simulation lab permission for use of the GE Venue Go and room time, already agreed in principle with Dr. Kunkler, with written confirmation to accompany the IRB submission. Phase 1 involves no human subjects and begins at award.",
     bold_lead="Approvals and determinations anticipated.", size=10)
para("Thyroid nodules are common in healthy adults, so the protocol assumes some volunteer scans will show one, and the consent form will say so plainly. Every volunteer's cine clips will be reviewed by the mentor or a designated credentialed faculty member within one week of the session. If anything of possible clinical relevance is seen, the volunteer will be informed privately by that faculty member, given a written summary, and advised to follow up with their primary care provider; no diagnosis is made in the study. The coach software does not look for or report findings.", bold_lead="Incidental findings.", size=10)
para("Recordings contain no faces, names or identifiers; participants are coded. Files are stored on an encrypted drive in the simulation lab and on the school's approved storage for the period the IRB specifies, and the expert raters see only coded clips. Students' scan performance is never shared with course faculty or used in any course grade.", bold_lead="Data protection.", size=10)

# ---------------------------------------------------------------- I
heading("I. Dissemination Plan")
table([
    ["Expected scholarly product",
     "Poster, \"Validity of an automated completeness score for novice thyroid ultrasound sweeps\", plus a submitted conference abstract. Manuscript as a longer-term goal."],
    ["Target venue, conference, journal, or audience",
     "AWSOM Research Day (spring 2027). Abstract to a national ultrasound-education meeting, for example the AIUM annual convention or the World Congress on Ultrasound in Medical Education, whichever deadline falls after the analysis month. The open-source software and a public browser simulator of the coach are already available for other educators."],
], [2.2, 4.3], header=False, bold_first_col=True)
para("All products will carry the acknowledgment: \"This project was supported by the Alice L. Walton School of Medicine MS2 Student Research Seed Grant Program through Research Education.\"", size=10)

# ---------------------------------------------------------------- J
heading("J. Mentor Approval and Attestation", new_page=True)
para("The faculty mentor should review the application and complete the following attestation. A separate support letter is not required.", size=10, italic=True)
checkbox_items = [
    "I have reviewed the proposed project and support this student's application.",
    "I confirm that the project is feasible within the proposed period, with appropriate refinement as needed.",
    "I confirm that the student will have a meaningful and clearly defined scholarly role.",
    "I will provide regular guidance on project design, methods, analysis/interpretation, and dissemination as "
    "appropriate.",
    "I will help ensure that required IRB, privacy, institutional, site, or data approvals are obtained before "
    "regulated activities begin.",
    "I have reviewed the proposed budget and believe the requested expenses are reasonable and necessary.",
]
for item in checkbox_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.first_line_indent = Inches(-0.3)
    r = p.add_run(BOX + "  ")
    r.font.name = "Segoe UI Symbol"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI Symbol")
    p.add_run(item)
para("", after=4)
table([
    ["Mentor name", "Patrick Brooks, MD, FASCRS"],
    ["Mentor signature", ""],
    ["Date", ""],
], [1.9, 4.6], header=False, bold_first_col=True)

# ---------------------------------------------------------------- K
heading("K. Appendix: Expert Rating Form (data collection tool)", new_page=True)
para("One page per cine clip. Raters see the clip code only.", size=10)
para("Clip code: ________    Rater: ________    Date: ________", size=10)
para("1. Overall, how completely was the thyroid imaged in this sweep?", bold_lead=None, size=10, keep=True)
table([
    ["1", "2", "3", "4", "5"],
    ["Large parts not imaged", "Substantial gaps", "Partly complete", "Minor gaps", "Complete"],
], [1.3, 1.3, 1.3, 1.3, 1.3], header=True)
para("2. Was each region adequately imaged (both poles seen in continuity, no skipped segment)?", size=10, keep=True)
table([
    ["Region", "Adequately imaged", "Not adequately imaged", "Cannot tell"],
    ["Right lobe, upper pole", BOX, BOX, BOX],
    ["Right lobe, lower pole", BOX, BOX, BOX],
    ["Left lobe, upper pole", BOX, BOX, BOX],
    ["Left lobe, lower pole", BOX, BOX, BOX],
    ["Isthmus", BOX, BOX, BOX],
], [2.2, 1.5, 1.6, 1.2])
para("3. Image quality was adequate to judge completeness:   " + BOX + " Yes    " + BOX + " No", size=10)
para("4. Comments (optional): ______________________________________________________________", size=10)
para("Judge coverage only, not technique or pathology. Rate the clip as a single pass; do not re-watch more than twice. If you cannot judge a region from the clip, mark Cannot tell rather than guessing. You will not see the software's output or know whether a region was assigned to be skipped. Ratings are made independently first; disagreements are reviewed together afterwards.", bold_lead="Instructions to raters.", size=10)

OUT_DIR.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print("wrote", OUT, "abstract words", n_abstract)
