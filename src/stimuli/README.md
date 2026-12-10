# Generating the NFOT abstract-symbol bank

The generator creates deterministic, monochrome SVG candidates and a JSON manifest.
It uses only the Python standard library.

From the repository root:

```bash
python -m src.stimuli.generate_symbol_bank --count-per-role 16 --seed nfot-symbol-bank-v1 --output outputs/symbol_bank
```

This writes:
- `outputs/symbol_bank/manifest.json`
- `outputs/symbol_bank/svg/cue/CUE-*.svg`
- `outputs/symbol_bank/svg/action/ACT-*.svg`

The seed and generator version are recorded in the manifest. The same seed and
generator version produce the same candidate ordering and SVG hashes.

## Important limitations

The generator enforces unique parameter specifications and separates cue and
action roles. This is not a perceptual-distance metric: different generated
symbols may still look too similar to a human observer. It does not establish
equal salience, accessibility, or suitability for a learning experiment.

Before confirmatory use, inspect the complete bank, conduct a supervised
comprehension/discriminability pilot, freeze the selected bank, and record its
manifest hash. Do not tune the bank after examining confirmatory outcomes.
