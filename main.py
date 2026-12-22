"""Your Houseplant Writes Your Performance Review — make.fun one-liner entry.

Brief: exactly one line, the annual performance review a houseplant would
file about the person who has kept it alive, or failed to. A judge model
compares entries two at a time and rewards the line that earns the
biggest laugh. Gate: /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space.

Judge brief, most important first:
  1. Reads as a performance review a houseplant would write about you,
     drawn from how you have treated it; off-subject loses to on-subject.
  2. The joke turns on a clear comedic idea, a twist or misreading a
     reader gets at once and laughs at.
  3. Recognisable houseplant voice, scoring the care it received — the
     water, the light and the neglect — with specific detail rather
     than vague complaint.
  4. Borrows the flat language of workplace appraisals, so a plant's
     verdict on yellowing leaves and long absences sounds like a
     manager's written feedback.
  5. Feels fresh, sidestepping the obvious leaf, water and drooping
     puns most writers would reach for. Petty grievances welcome.

Method (from the one-liner playbook): generate many candidates across
different comic mechanisms, kill the first three obvious ideas (generic
"you forgot to water me" neglect, leaf/water puns, drooping jokes —
with thousands of entries those are the familiar versions the judge
punishes), then run the survivors against each other pairwise on the
judge's own criteria in the judge's own order. Stack two techniques:
a specific rule-of-three care record plus a misreading twist, with the
funniest word last and a second beat that raises the stakes.
"""

# ----------------------------------------------------------------------
# Candidate pool. Each line is a complete entry on its own; mechanisms
# are noted so the pairwise rounds compare ideas, not just wording.
# ----------------------------------------------------------------------

CANDIDATES = [
    # Misreading: the owner is running the wrong care regime entirely.
    "Annual review: watered monthly, parked by the radiator, abandoned every holiday — exemplary cactus care, except I am a fern.",
    "Annual review: key achievement — kept a cactus alive. Key concern — I am not a cactus.",
    "Strength: waters me on a strict cactus schedule. Weakness: I am a fern, as stated on the label still stuck to my pot.",
    "Rating: Exceeds Expectations, cactus division. I am a fern.",
    # Credit reversal: survival reflects on the plant, not the owner.
    "Meets expectations: I am alive, which, given the holiday, the radiator, and the cat, reflects well on me, not you.",
    "Overall rating: satisfactory. Any survival this year was achieved by the employee, despite management.",
    # Strengths / weaknesses appraisal format with a petty second beat.
    "Strengths: bought a mister, a moisture meter, and a book about me; weaknesses: has read none of us.",
    "Strength: notices yellowing instantly. Weakness: responds by moving me where guests cannot see the yellow.",
    "Strengths: emotional availability. Weaknesses: hydration, lighting, holidays, and the incident with the vacuum.",
    # Petty grievance, one small favour cited forever.
    "Rating: Needs Improvement. Moved me six inches from the radiator in March and has cited it in every conversation since.",
    "Q3 feedback: rotated me toward the light once, then told guests I just lean that way now.",
    "Probation extended: watered me with leftover tea twice and called it enrichment.",
    "Rating: Needs Improvement. The plastic plant gets dusted monthly; I get a motivational speech and dry soil.",
    # Corporate process: PIPs, onboarding, seasonal performance.
    "Placed on a performance improvement plan in March; watering improved for nine days, and my replacement has been seen in a shopping basket.",
    "Exceeded expectations in Q1 by buying me; performance declined immediately after onboarding.",
    "Reviewer note: care improves dramatically in the week before guests arrive; I am essentially seasonal decor.",
    "Development area: confuses low-maintenance with no-maintenance; evidence: I am now mostly a memory and a stick.",
    # Attendance and absence records.
    "Attendance: present for photos of my new leaf, absent for the eleven days before it; recommend promotion to plastic-plant owner.",
    "Attendance record: 214 days in the office, watered on 19; employee describes this as letting me be independent.",
    "Annual review: kept me alive through winter, then celebrated by going on holiday and leaving me with a neighbour named Dave.",
    # Peer review and third-party witnesses.
    "Self-assessment claimed plant parent; peer review from the fern: hostage situation.",
    "Final warning issued: the next long weekend will be reviewed by the fern next door, who has already offered me asylum.",
    # Equipment and effort spent everywhere except on the plant.
    "Core competency: buying replacements that look like me so guests will not ask questions.",
    "Manager comment: shows initiative — repotted me at midnight, drunk, into a shoe.",
    "Development plan: learn that bright indirect light is not the top of the fridge.",
    "Conduct note: sings to me while watering, then forgets me until I look like a before photo.",
    "Q4 goal was thrive; actual outcome: one new leaf, produced under duress, immediately photographed for social media.",
    "Final rating: 2/5. One point for the pot upgrade, one for not yet replacing me with the plastic version already in the cupboard.",
]

# Why the obvious first ideas were killed before the pairwise rounds:
# - "You forgot to water me again" neglect lines: on-subject but no
#   twist beyond the setup; thousands of entries say this.
# - Leaf / water / drooping puns ("I'm rooting for you", "leaf me
#   alone"): the judge brief explicitly rewards sidestepping these.
# - Pure corporate jargon with no plant detail ("synergy", "bandwidth"):
#   fails criterion 3, specific care the plant actually received.
# - Long complaint lists: length for its own sake does not count, and
#   every extra clause gives the reader time to guess the ending.

# ----------------------------------------------------------------------
# Pairwise rounds, judged on the brief's criteria in the brief's order.
# Criterion 2 (clear twist) is where most pairings were decided, so the
# finalists are the lines whose last beat re-reads everything before it.
#
# Semifinal 1 — cactus/fern misreading vs credit reversal.
#   "Meets expectations: I am alive ... reflects well on me, not you"
#   has the specific trio (holiday, radiator, cat) and a clean verdict,
#   but the flip is one the reader sees coming from "I am alive". The
#   cactus line hides its turn until the final word: the care record
#   reads as praise for a regime until "fern" re-reads monthly
#   watering, radiator heat and holiday abandonment as exactly wrong.
#   Twist force wins; cactus line advances.
#
# Semifinal 2 — equipment joke vs yellowing joke.
#   "Has read none of us" is the freshest single phrase in the pool and
#   the strengths/weaknesses frame is pure appraisal, but the grievance
#   is about shopping, not care received; criterion 3 asks for the
#   water, light and neglect themselves. The yellowing line scores the
#   actual care and lands a petty, visual second beat (hiding the
#   yellow from guests). Yellowing advances on criterion 3.
#
# Final — cactus/fern vs yellowing.
#   Both are on-subject, specific and appraisal-flavoured. The
#   yellowing line's twist is a behaviour; the cactus line's twist is a
#   misreading of the whole review, and it stacks three scored care
#   items (watering cadence, light/heat placement, long absences —
#   the three things the brief itself names) into a parallel rule of
#   three before the turn. It also sidesteps every obvious pun: no
#   leaf, no drooping, water appears only as a schedule. The funniest
#   word, "fern", is the last word, and the line stays funny on
#   re-reading because each care item gets worse once you know.
#   Winner: the cactus-care fern line.
#
# Polish applied to the winner: "parked" over "left" (petty, treats
# the plant as furniture), "exemplary" over "excellent" (flatter
# appraisal vocabulary, funnier against the record), em dash before
# the verdict so the turn lands as one beat, and no rating number —
# the verdict is the species correction itself.
# ----------------------------------------------------------------------

WINNER = (
    "Annual review: watered monthly, parked by the radiator, "
    "abandoned every holiday — exemplary cactus care, except I am a fern."
)

MAX_CHARS = 200  # gate cap from the bounty rules: 1 to 200 characters


def validate(line: str) -> None:
    """Hold the entry to the gate and to the brief before writing it."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, f"gate: 1-{MAX_CHARS} chars"
    assert line.strip(), "not only white space"
    # On-subject checks: appraisal frame, scored care, plant verdict.
    assert line.startswith("Annual review:"), "appraisal frame first"
    for care in ("watered", "radiator", "holiday"):
        assert care in line, f"specific care detail missing: {care}"
    assert line.endswith("fern."), "funniest word last"
    # Freshness check: none of the obvious puns the brief warns against.
    lowered = line.lower()
    for pun in ("leaf me", "rooting for", "droop", "turn over a new"):
        assert pun not in lowered, f"obvious pun slipped in: {pun}"


def main() -> None:
    validate(WINNER)
    # The harness runs the program in a sandbox and reads
    # /output/entry.txt; fall back to a local output/ folder so the
    # same file can be produced and inspected outside the sandbox.
    import os

    paths = ["output/entry.txt"]
    if os.path.isdir("/output"):
        paths.insert(0, "/output/entry.txt")
    for path in paths:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(WINNER + "\n")
        print(f"wrote {path}: {len(WINNER)} chars")
    print(WINNER)


if __name__ == "__main__":
    main()
