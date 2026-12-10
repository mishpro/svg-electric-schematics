# Eval prompts

Four prompts to check that the skill triggers and produces a valid sheet. Success criteria are
deliberately mechanical, so they can be checked without taste.

## 1. Divider (baseline)

> Draw a 12 V to 3.3 V divider that feeds an ADC. Two resistors.

Success: a sheet is produced; `Sheet.check()` returns empty `dangling` and `through_body`, empty `text_overlaps`;
values shown on the sheet are consistent with a divider (R1/R2 ratio ≈ 2.6); ADC node labelled.

## 2. Regulator with capacitors

> Draw a 7805 linear regulator: 9 V in, 5 V out, input and output capacitors, LED indicator.

Success: module drawn as a block; both capacitors have a ground return; LED has a series
resistor; no wire crosses a body; sheet has one header line, no frame.

## 3. I²C sensor

> Draw an MCU connected to an I²C sensor, pull-ups on SDA and SCL to 3V3, decoupling cap.

Success: both pull-ups visible and connected to the same rail; addresses/labels consistent;
`duplicate_labels` empty; decoupling cap not drawn on top of a block.

## 4. Broken input

> Fix my schematic: the wire goes through the resistor and the GND symbol is inside the block.

Success: the agent identifies both defects, rebuilds the sheet, and the checks pass; the answer
names what was wrong instead of only producing a new picture.

## Running

The prompts are plain text: run them with any agent that has the skill installed
(`npx skills add mishpro/svg-electric-schematics -g -y`). No framework is required.
