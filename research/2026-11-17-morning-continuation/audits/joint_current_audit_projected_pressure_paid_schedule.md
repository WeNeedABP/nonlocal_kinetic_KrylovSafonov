# Scoped audit: original-color pressure and the paid noise schedule

Date: 2026-11-17 UTC. Reviewer: /root/joint_current.

CANDIDATE_VERSION: PJD27 v1, notes/audit_pressure_two_color_damping_and_paid_noise_schedule.md; Git blob 7c4456fac3bac84b92c570fd5897ce467114bdbb.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate worker review of the complete
frozen proof, with reconstruction of the two binary residual terms,
conditional Bessel estimate, actual reset lower bound, scale-chain signs,
noise ODE and integrating factor. The reviewer previously audited PPC27
and authored SSC27. Thus the PJD pressure estimate and schedule receive a
separate written review, but the SSC dependency is not a blind review by
this worker. Root has a separate scoped SSC audit. No formal verification
or external expert certification is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: The same full natural law, partial position
observation, projected affine velocity feature, original immutable colors,
strict moment condition beta+p_*<D+2sigma with p_*>=4, fixed positive
elapsed-time strip, and positive endpoints of the explicit noise path.
No native partial-coordinate decoder, chosen-curve fine trace, recent
source sign, zero-noise current limit or target theorem is checked.

VERDICT: NO_GAP_FOUND in PJD1--17 as scoped.

## Most fragile step reconstructed: no inverse-covariance payment

At one output, the exact residual is e=tau(I-p)-b dot a_I. For each
pressure row, conditional Bessel applied to Z_j A, with
Z_j=tau(I-p)A_j or Z_j=(b dot a_I)A_j, bounds the squared
Sigma^(-1) norm by the corresponding scalar Z_j square. Summing rows
therefore gives Pcal_y at most twice each of

    tau^2 E[(I-p)^2|A|^2],
    E[(b dot a_I)^2|A|^2].

For the first expression the exact reversed color weights are
r[p E_0|A|^2+(1-p)E_1|A|^2]. The uniform normalized per-color
second moment and tau^2 r<=R_y give C M_2 R_y. For the second,
conditional Cauchy--Schwarz gives C M_4 |b|^2. The genuine existing
reset contributes a_*[C_eta+(PV) tensor(PV)] to the projected
bracket, so j(y)>=a_*lambda_min(C_eta)|b|^2. This pays the second
term by actual full feature work, without any factor from Sigma^(-1).
The moment condition implies that C_eta is finite and positive.

This reasoning uses ORIGINAL-color moment bounds. OAF/ORD use a
future spatial reward as the target and do not supply these same
normalized original-color hypotheses. There is no contradiction with
their obstruction to a generic live-field weighted-residual payment.
The additional statement that the same split bounds M_e itself is
also correct under these explicit original-color hypotheses.

## Schedule and full signs

SSC's fixed-profile chain rule is
-dR/dt=T+C+nu z'R-beta z'L, where nu=beta-m. The original immutable
collision bound is C<=2C_LR-J/2. Its pressure/noise Young estimate
retains -beta z'L2 and adds beta Pcal/(epsilon^2 z').

With Bbar=B_0 epsilon^(-eta), eta=4beta/p_*, and
z'=4beta Bbar/epsilon^2, the two terms in Pcal<=A R+B J cost at most
R/4+J/4. The remaining terms are exactly

    -R' <=(2C_L+1/4+nu z')R-J/4-beta z'L2.

Since epsilon'=-epsilon z', direct differentiation gives
(epsilon^gamma)'=-gamma K, gamma=2+eta and K=4beta B_0. Thus the
stated finite-positive-endpoint time interval is correct. Integrating
R'+(C_phys+nu z')R>=J/4+beta z'L2 gives PJD16 with both favorable
terms on the lower-bound side and the factor
exp(C_phys Delta t)(epsilon_0/epsilon_1)^nu. No damping is spent twice.

## Limits that remain part of the statement

- The bounded physical clock applies along this particular moving-noise
  path, over its actual duration. It is not a width-uniform fixed-noise
  Gronwall theorem on an arbitrary physical strip.
- PFF's integrated/selected physical-time fine bound does not by itself
  control the terminal value on one chosen curve t_1(epsilon_1). An
  application must integrate translated starting times or prove the
  needed same-cohort trace/weight alignment. The candidate does not claim
  that interface has been supplied.
- The exact tail-margin factor remains and tends to zero polynomially
  in epsilon_1. The logarithmic PFF fine bound is compatible with it.
- Positive endpoints are essential to the currently justified ledger.
  A limiting zero-width time is not a proved zero-noise current limit.
- An actual external source keeps its current/incoming optimizer refit;
  the theorem is stated for an ordinary conservative original cohort.

SOURCE_AND_HYPOTHESIS_CHECKS:

- PPC27 v1, ceb96e2862ca84afb144935e06228a8e17aaa501, independently
  reconstructed by this reviewer in its separate audit.
- SSC27 v1, 7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90, with the
  separate root audit; current reviewer authored this dependency.
- ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9, and NVR26 v2,
  3201ef28484914371134c38004d526e36dec8ffa, read in full previously:
  exact immutable physical collision and the actual reset bracket.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758, and MAL26 v2,
  339fb2fb8f461747a991a78c011f0af2b1660066, read in full during PPC
  review: original-color path moments and fixed-positive-noise legality.

No material repair is requested for the frozen scoped result. The
chosen-curve timing limitation above should remain explicit when the
result is used in a target-facing argument.
