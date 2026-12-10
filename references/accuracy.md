# Accuracy rules

A schematic that looks right but is electrically wrong is worse than no schematic.

## Never invent

- pin numbers, package names, pad availability of a module;
- ratings (voltage, current, power), resistor/capacitor values tied to a datasheet formula;
- the presence of a feature (internal pull-up, protection diode, exposed `STAT` pad).

If the value is not known, use a placeholder (`R?`, `10к?`) and list it under assumptions.
Never present a placeholder as a finished value.

## Verify against a datasheet when a number matters

- formulas (charge current, divider ratio, timing) — cite the document and section;
- pin functions and active levels (open-drain, active-high enable);
- absolute maximum ratings when the design pushes the part.

Write the source on the sheet or in the notes: `по DS20002090E`, `по AN1260B`.

## Assumptions

Every assumption goes into a numbered note on the sheet, for example:

```
1. Модуль показан блоком; распайку клона проверять на плате.
2. STAT1/STAT2 — пунктир: ставятся, только если пятаки выведены.
3. Номинал R3 уточняется по даташиту.
```

The chat answer must repeat the assumption list — the reader may not open the SVG.

## Safety-relevant cases

Call out explicitly, in plain words, without hedging:

- mains voltage, battery charging, polarity reversal, fusing;
- anything where a wrong connection can damage hardware or hurt a person;
- parts whose absolute maximum is exceeded by the design.

## What "verified" means

State which parts were checked and how: by datasheet, by a measurement on the bench, or not
at all. "Not verified" is an acceptable answer; silence is not.
