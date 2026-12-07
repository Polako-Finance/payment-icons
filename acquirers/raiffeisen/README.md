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
stacked mark ("Raiffeisen / Bank" on two lines next to the yellow gable
square, the artwork of `RBI-Logo-Bank-St-Squared-Col-Pos-RGB.png`) as a
vector: the bank supplied the mark as PNG only, the vector is the one the
Polako landing page already shows for the bank (`ui-landing`
`public/partners-logo/raiffeisen.svg`, three fills: `#FEE600`, `#2B2D33`,
white), reframed onto the 50-unit canvas like `otpbanka-on-light.svg` —
glyph between y=7 and y=43, 10 units of side air, viewBox `0 0 161 50`.
`raiffeisen-on-dark.svg` is the bank's own reverse treatment
(`RBI-Logo-Bank-St-Squared-Col-Neg-RGB.png`): the wordmark turns white, the
yellow square and the dark gable cross on it stay as they are.

The scheme marks (Visa, Mastercard, Maestro, DinaCard, Visa Secure, ID Check)
are the same reframed files as in `acquirers/otp/`; `png/` likewise.
