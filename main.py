"""Write the seven-day desk-break plan to /output/entry.txt."""

from pathlib import Path

PLAN = """7-Day Desk-Break Plan: no equipment, about 3 min/day
Gentle, pain-free; stop if pain/dizzy; desk for balance. Daily finish: posture sit tall, feet flat 20s; eye rest gaze far 20s; breathing in 4, out 6 x4.
Day1 10:30 after inbox: draw chin straight back x8; ear toward shoulder 20s/side; shoulder rolls x8 backward.
Day2 11:45 pre-lunch: palms together, fingers up, 20s; turn palms up/down x8; spread fingers wide x8, relax.
Day3 15:00 slump: tilt pelvis forward/back x8; gently round, then lengthen, back x6; squeeze glutes 5s x6.
Day4 14:00 after calls: open arms wide, palms forward 20s x2; squeeze shoulder blades 5s x6; look left/right x4.
Day5 16:00: heel raises x10 slow; march in place, knees low, 30s; foot back, tuck tailbone, hip stretch 20s/side.
Day6 10:00: arm overhead, lean gently sideways 15s/side; palm up, fingers gently down 15s/side; point/flex feet x10.
Day7 before log-off: foot back, heel down, calf stretch 20s/side; open arms wide 20s; shoulder rolls x6.
"""


def main() -> None:
    assert 1 <= len(PLAN) <= 1000
    assert PLAN.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    main()
