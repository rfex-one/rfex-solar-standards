# RFeX Clean-Energy National Standards Registry (`rfex-solar-standards`)

Community-maintained, **copyright-safe** (`Apache-2.0` / `CC BY 4.0`) open repository of public regulatory metadata and editable advisory baselines for **Single-Line Diagrams (SLD)**, **electrical limits**, **fire-safety setbacks**, **structural wind/dead loads**, and **working-at-height rooftop safety** (cat ladders, FRP walkways, horizontal lifelines, and perimeter guardrails) across **Solar PV, BESS, Wind, Small Hydro, Biomass, and Hybrid Microgrids**.

> **Copyright-Safe Engineering Policy:** Paid engineering Codes of Practice (`BS 7671`, `NEC 690`, `AS/NZS 5033`, `JIS C 8955`, `SS 638`, `Eurocode`) are **never copied** into this repository. Each file stores public clause numbers and editable defaults ONLY; licensed engineers (`PE / LEW / CEng / RPEQ`) customize and export their own firm `.json` code profiles locally inside `rfex-solar-ce` (0 bytes uploaded).

## Pre-Seeded Global & ASEAN Reference Packs (`11`)
- `UK_UnitedKingdom.json` — BS 7671 (Sec. 712) / ENA G98-G99 / MCS 012 / HSE Work at Height / BS 4211
- `US_UnitedStates.json` — NFPA 70 NEC 690 & 705 / IFC 1205 / ASCE 7 / OSHA 1926 Subpart M
- `EU_EuropeanUnion.json` — HD 60364-7-712 / EN 50549 / Eurocode 1 EN 1991-1-4 / EN 795
- `AU_Australia.json` — AS/NZS 5033 / 4777.2 / 1170.2 Wind / AS 1657 Ladders & Walkways
- `JP_Japan.json` — JIS C 8955 Wind & Seismic / METI Technical Standards / Fall-Arrest >= 2 m
- `SG_Singapore.json` — EMA / SP Group (`SS 638`), SCDF Fire Code Cl. 10.2 & 10.3, BCA Structural, MOM WSH / SS 570
- `MM_Myanmar.json` — MNBC 2020 Part 5B/5F, YCDC/MCDC/MOEP, Post-EQ2025 Structural Quarantine
- `MY_Malaysia.json` — SEDA NEM 3.0, Suruhanjaya Tenaga (`MS 1837`), BOMBA, DOSH WAH
- `TH_Thailand.json` — EIT Solar PV Standard, MEA/PEA, DPT 1311
- `VN_Vietnam.json` — MOIT Decree 135/2024 & 58/2025, EVN, TCVN 7447, QCVN 06 PCCC
- `GLOBAL_IEC.json` — IEC 62548 / IEC 60364-7-712 / IEC 61400 (Wind) / EN 795 / ISO 14122-4

## Validate Locally
```bash
python scripts/validate_standards.py
```

> **Engineering Design Assistance Notice:** This software and standards registry assist engineering design and analysis based on user inputs and applicable standards. Final verification, site inspection, and formal sign-off by a qualified/licensed Electrical, Civil, or Structural Engineer (PE/LEW) and local AHJ remain required before permitting or construction.
