# Raiffeisen banka — acquirer set

The set the Polako SDK renders for merchants acquired through **Raiffeisen
banka a.d. Beograd** (the SGI / UPC e-Commerce Connect gateway, PSP slug
`sgi`, acquirer slug `raiffeisen`).

## Source requirement

*Prilog 1. Uputstvo za Internet prodajno mesto*, Raiffeisen banka, 2022,
section **2. Brendiranje** (file: `source/Prilog 1. Uputstvo za Internet
prodajno mesto.pdf`), and the bank-supplied `Novi Logo komplet.zip`
(2023-06-30: `Raiffeisen logo.zip`, `VISA.zip`, `MC.zip`, `Dina.zip`). The
bank's own mark is kept unchanged under `source/Raiffeisen logo/`; the scheme
artwork in the kit is the same official Visa, Mastercard, Maestro, Visa Secure,
ID Check and DinaCard files that `acquirers/altapay/` and `acquirers/otp/`
already carry, so it is not duplicated here.

The merchant must show, in the unchanged form supplied by the bank:

| Group | Marks | Mandatory link |
|---|---|---|
| Bank | Raiffeisen banka | https://www.raiffeisenbank.rs |
| Program marks | Visa Secure, Mastercard Identity Check | Visa Secure → https://rs.visa.com/run-your-business/small-business-tools/payment-technology/visa-secure.html ; Identity Check → https://www.mastercard.rs/sr-rs/korisnici/podrska/sigurnost-i-zastita/identity-check.html |
| Acceptance marks | Visa, MasterCard, Maestro, DinaCard | — |

Where: the bank mark on the home page and on every page that mentions the
payment methods and the accepted cards. No AmEx, no IPS, no DinaCard Secure —
the instruction does not list them and "unchanged form" means we do not add
marks the bank did not supply.

Layout rules: program marks 60 … 155 px wide; acceptance marks separated from
the program group, 37×23 … 180×113 px.

Note the links: both program-mark links differ from the OTP set's (OTP sends
ID Check to developer.mastercard.com and Visa Secure to the
`protected-everywhere` page) and the ID Check link differs from AltaPay's
(`pronadite-karticu`). One set cannot pass two audits; this is why the SDK
carries a set per acquirer.

## Files

`svg/` is what the SDK loads. `raiffeisen-on-light.svg` is the bank's
**horizontal** mark — the yellow gable square and "Raiffeisen Bank" on one
line, the artwork of `source/Raiffeisen logo/RBI-Logo-Bank-Hz-Squared-Col-Pos-RGB.png`.
The bank supplied the mark as PNG only. The vector is the one the Polako
landing page already shows for the bank (`ui-landing`
`public/partners-logo/raiffeisen.svg`, three fills: `#FEE600`, `#2B2D33`,
white) — that file carries the *stacked* lockup, so the same letterforms are
relaid out into the horizontal one on the proportions measured off the bank's
own PNG: square side 528 px, square → wordmark 158 px, "Raiffeisen" 2788 px,
word gap 159 px, "Bank" 1399 px, cap height 422 px (0.801 of the square) with
the cap centred on the square's centre. The result is 9.552:1 against the
bank's 9.548:1, i.e. the bank's lockup to within 0.04 %. Reframed onto the
50-unit canvas like `otpbanka-on-light.svg` — glyph between y=7 and y=43,
10 units of side air, viewBox `0 0 364 50`.
`raiffeisen-on-dark.svg` is the bank's own reverse treatment
(`RBI-Logo-Bank-Hz-Squared-Col-Neg-RGB.png`): the wordmark turns white, the
yellow square and the dark gable cross on it stay as they are.

The horizontal lockup, not the stacked one: stacked, the two text lines each
get half the glyph height, so at the row height of the Polako system the
wordmark reads about half the size of `otpbanka` and `ALTA GROUP` in the same
position. Horizontal, the cap height is 0.80 of the mark's height and the bank
reads at the weight of the other two sets. `scripts/raiffeisen-hz.py`
regenerates both files from the stacked artwork.

The scheme marks (Visa, Mastercard, Maestro, DinaCard, Visa Secure, ID Check)
are the same reframed files as in `acquirers/otp/`; `png/` likewise. As in the
OTP set the bank's own mark is SVG only — `png/` carries the scheme marks.

## Sizes the instruction asks for

§2 wants program marks 60 … 155 px and acceptance marks 37×23 … 180×113 px on
the rendered page, which is a property of the SDK's CSS, not of these files.
The payment-blank SDK holds its icon canvas at 46 … 50 px and gives the two
program marks a 41 px floor, so Identity Check renders 60.2 × 41 px and every
acceptance mark stays inside 37×23 … 180×113 px at any viewport.

One mark cannot satisfy it: the official Visa Secure artwork is square (the
bank's kit ships it 198 × 198), so 60 px of width means 60 px of height, which
would make it 1.7× the height of every other mark in the row and break the
"same size within a group" rule the instructions also carry. It renders 41 × 41
px, uniform with Identity Check. Confirm the reading with the bank before an
audit.
