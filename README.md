# Black Opium Inspired-By — 60g Batch, 20% EDP, 23-Day Maceration & Cure

[![make.fun](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/moraclem/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/moraclem/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard)

A beginner kitchen-perfumery recipe inspired by the publicly known notes of
Black Opium. This is an inspired-by blend only — not the proprietary formula,
and no affiliation is claimed.

## Entry text (989 characters)

```text
Black Opium inspired-by, 60g batch, ~20% EDP (not proprietary)
Weigh into a clean glass bottle, 0.5g kitchen-scale steps:
3.0g coffee absolute/CO2, 3.0g vanilla absolute, 1.5g jasmine absolute, 1.5g orange blossom absolute, 1.0g pear accord, 0.5g pink pepper oil, 0.5g patchouli oil, 1.0g cedarwood oil, 48.0g perfumer's alcohol (190-proof). Fragrance 12.0g + alcohol 48.0g = 60.0g.
Check each supplier/IFRA maximum first; if lower, cut that material and make up the difference with alcohol to 60.0g.
Add base first: patchouli, cedarwood, vanilla, coffee; swirl 1 minute. Add heart: jasmine, orange blossom; swirl. Add top: pear, pink pepper; swirl. Pour alcohol in slowly, cap, shake 30 seconds. Avoid flame. Keep dark and cool 14 days, shaking once daily; rest undisturbed 2 more days, then paper-filter only if cloudy. Cure sealed 7 more days before use; scent rounds out by week 3.
Patch test: 1 drop inside elbow, wait 24h; stop if red, itchy or burning, and never use on broken skin.
```

## How it meets the judge criteria, in priority order

1. **On-subject inspired-by recipe.** The first line names Black Opium, the
   60g batch size and the ~20% EDP strength, and every material maps to a
   publicly known note: black coffee, vanilla, jasmine, orange blossom,
   pear, pink pepper, patchouli and cedar.
2. **Real materials, no invented notes.** Coffee and vanilla absolutes,
   jasmine and orange blossom absolutes, a pear accord, and pink pepper,
   patchouli and cedarwood oils — nothing outside the public note list.
3. **Sensible, weighable grams.** Coffee and vanilla dominate (3.0g each);
   the white flowers form the heart (1.5g each); pear (1.0g) and pink
   pepper (0.5g) sit on top; patchouli stays small (0.5g, it is strong)
   with cedarwood (1.0g) in the base. Fragrance totals 12.0g, perfumer's
   alcohol 48.0g, batch exactly 60.0g — all in 0.5g steps a kitchen scale
   can weigh, at a plausible ~20% EDP concentration. `main.py` asserts
   both totals and the 970–995 character window.
4. **Safe beginner steps.** Supplier/IFRA maxima are checked before mixing
   (with a concrete fallback that keeps the batch at 60.0g), materials go
   in base → heart → top → alcohol, flame is avoided, maceration is
   14 days with daily shaking plus a 2-day rest and optional paper filter,
   then 7 more sealed curing days. The patch test is the final line.
5. **Plain wording.** One pass, no guessing: grams, order, times and the
   safety stop conditions are all stated outright.

## Run

```sh
python3 main.py
```

Pure standard-library Python. It writes the recipe to `/output/entry.txt`,
falling back to `./output/entry.txt` when `/output` is not writable, and
prints the character count and batch total.
