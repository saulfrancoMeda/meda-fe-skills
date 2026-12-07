---
name: fe-regulatorio
description: >
  MEDA regulatory compliance check for an IFPE (Institución de Fondos de Pago Electrónico, Mexican
  Fintech Law) — FRONTEND, MOBILE and CONTENT side. Audits screens, copy, legends, logos, links and
  client-side session behavior against the official regulatory catalog (309 requirements with exact
  articles: Ley Fintech/CNBV, CNBV-Banxico joint rules for IFPE, Banxico SPEI and mobile transfer UX
  guides, CONDUSEF, AML, personal data). Use when starting a new project, before a release, or when
  someone asks if a screen, legend or logo complies. Triggers on regulatory, compliance, legend,
  disclaimer, logo, CONDUSEF, Banxico, CNBV, UNE, Buró, privacy notice, cookies, session timeout /
  "regulatorio", "cumplimiento", "¿cumple?", "leyendas", "logos", "aviso de privacidad", "costos y
  comisiones", "sesión de 5 minutos". Produces a findings report with requirement ID, article and
  file:line. Report only, not legal advice. Reply in the user's language.
---

# Regulatory compliance check — frontend, mobile and content (IFPE)

Audit the repo against MEDA's regulatory catalog. **Report only; do not implement** unless the user
asks. **Reply in the user's language.**

## Source of truth: `references/`
- `INDICE.md` — version, cut-off date, requirement × layer matrix. Start here.
- `decisiones-clave.md` — **always read first**: which norm applies, the real article for the
  5-minute session, legend wording rules, logo rules, urgent deadlines.
- `fin.md` `seg.md` `bmx.md` `cdf.md` `pld.md` `dat.md` — the requirements. Open them by ID
  (grep `### REG-XXX-NN`), never read them whole.
- `pendientes-cumplimiento.md` — requirements with a ⚠️ point still to be validated by Compliance.
- The same catalog ships in `meda-skills` (`regulatorio`, backend) with the same IDs.

**Never cite an article from memory.** Cite only what the catalog entry says. If something is not
covered, report "Fuera del catálogo — consultar a Cumplimiento". If the cut-off date in `INDICE.md`
is more than 30 days old, warn the user to update the skills (`meda-fe update` + `meda-fe install`).

## STEP 0 — Project profile (ask ONCE if it cannot be inferred)
Public site · web PF · web PM (roles/maker-checker) · mobile app (PF? offers transfers?) · SPEI ·
digital onboarding/KYC · advertising or landing pages · cookies/analytics SDKs. Requirements outside
the profile are N/A **with a reason**.

## STEP 1 — Deterministic legend check (always first)
```
python3 .claude/skills/fe-regulatorio/scripts/check_literales.py <repo>
```
It searches every "Texto literal" of the catalog (layers FE, Mobile, Contenido/Marca) in code, i18n
files and HTML. Read its table as follows:
- **completo** → text present; still confirm it is on the right screen (entry says where).
- **parcial** → the start matches but not the whole text: compare against the entry. Some norms
  require the content, not the exact wording (`decisiones-clave.md` #8) — judge, don't auto-fail.
- **no encontrado** → may be split across components, rendered from a CMS/backend, or in an image:
  confirm manually before marking ❌. Many literals belong to statements, contracts or e-mails
  (backend) — those are 🔍 for the FE report.

## STEP 2 — Select and verify requirements
From the `INDICE.md` matrix take every row marked in **FE**, **Mobile** or **Contenido/Marca**. Read
each full entry and apply its **Verificación FE**.

Always run these when the profile applies:
| Area | IDs |
|---|---|
| Legends: "Ni el Gobierno Federal…", authorized/regulated/supervised, legal name | REG-FIN-18, 19, 20 |
| Forbidden vocabulary and interest/yield promises in copy | REG-FIN-22, REG-FIN-07, REG-FIN-23 |
| Authority logos (CNBV, Banxico, CONDUSEF, Escudo Nacional) | REG-FIN-25 (⚠️ Cumplimiento) |
| CONDUSEF warnings for FPE, fees link (web/app), UNE notice, Buró, CONDUSEF contacts | REG-CDF-09, 26, 27, 39, 40, 46, 56 |
| Session: 5-minute inactivity, reason shown, inactivity notice, single session, lockout UX | REG-SEG-15, REG-CDF-50, REG-SEG-17, REG-SEG-18 |
| OTP input and device binding | REG-SEG-08 |
| **Mobile transfers UX (deadline 14-dic-2026)** — PF app with transfers | REG-BMX-50 |
| SPEI acceptance info, tracking key, CEP link shown to the client | REG-BMX-32, 33, 44 |
| Fee shown before each operation | REG-CDF-28 |
| Privacy notice (integral/simplified), non-inductive consent, biometrics consent | REG-DAT-01, 02, 03, 07 |
| Cookies and tracking SDKs | REG-DAT-11, REG-CDF-53 |
| Device geolocation capture (mobile) | REG-PLD-10 |

Status per requirement:
- ✅ **Cumple** — file:line (and screen) as evidence.
- ❌ **No cumple** — file:line (or "no existe") + concrete fix.
- ⚠️ **Requiere Cumplimiento** — listed in `pendientes-cumplimiento.md` or depends on interpretation.
- 🔍 **No verificable desde este repo** — backend (`regulatorio` in meda-skills), CMS, store listing,
  contract PDFs, marketing assets outside the repo.
- N/A — with the reason from the profile.

When an entry applies to both FE and BE (e.g. REG-SEG-15), verify the FE half here and write
"Parte BE: correr `regulatorio` en el backend". A client-side timer alone never makes the whole
requirement ✅.

## STEP 3 — Report
```
# Reporte regulatorio FE — <repo> — <fecha> — catálogo v<versión> (corte <fecha>)
Perfil: <canales, SPEI, KYC, ...>
Resumen: n ✅ · n ❌ · n ⚠️ · n 🔍 · n N/A
Leyendas (script): n completos · n parciales · n no encontrados

## ❌ No cumple (atender primero)
| ID | Requisito | Norma y artículo | Hallazgo (archivo:línea / pantalla) | Corrección |
## ⚠️ Requiere Cumplimiento
| ID | Requisito | Qué hay que decidir |
## 🔍 No verificable desde este repo
| ID | Requisito | Dónde verificarlo |
## ✅ Cumple
| ID | Requisito | Evidencia |
## N/A
| ID | Motivo |

> Pre-revisión técnica. No sustituye el dictamen de Cumplimiento.
```
Print it in the chat and offer to save it as `REPORTE_REGULATORIO_FE.md`. Never state that the whole
project "cumple": compliance is per requirement and the final sign-off is Compliance's.
