# Independent audit of the exactly exponential causal observer

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.

Candidate: ETO32 version 1,
`../notes/native_exponential_tempered_causal_observer_endpoint.md`,
exact Git blob `c9866016b67dfda3a48b3d67e39fb32f3cf51401`.

Verdict: **NO_GAP_FOUND**. The complete ETO source was read, and the
COMPLETE STC source was reread for this audit at its frozen blob
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, specifically checking
every use of the formerly strict exponent condition. The final BCT
source `05cbe7f86b3c8ac91f23be57d4ab0b609589c82d` was just
independently audited here in
`alternative_audit_capacity_borrowing_tradeoff.md`,
`1b3dbff06866ae03bc7a7a24002329bda4e71467`.

## 1. The actual Levy family and scaling

ETO1 is a nonnegative symmetric Levy measure: small marks have the
stable second-moment integrability, and the exponential tempering
retains finite tails. Its linear slope maps do not create an extra
singularity in the Levy test norm. The change `s=hr`,
`w=c h^(1/sigma)W` gives exactly the normalized measure ETO2 and
the stated kinetic dilation, with normalized intensity
`t_*=b c^(-sigma)`.

No probability convolution order or large-intensity threshold is
asserted. The theorem concerns the auxiliary observer only, not the
phase density of an arbitrary physical kinetic law.

## 2. Every packet step remains valid at exponent one

All positive-order derivatives of `sqrt(1+|w|^2)` are bounded,
including its first derivative at this endpoint. The packet
therefore has all relative derivative bounds, and its translation
ratio follows from the ordinary Lipschitz estimate with exponent
one. The dyadic domination uses the strict margin `B>B0` to absorb
the polynomial factor. It does not require a strictly concave
radial power. The selected two slope intervals have a uniform birth
parameter lower bound, so the packet family is dominated by the
whole true Levy measure exactly as claimed.

Conditional on all Poisson counts, the sum of packet variances is
finite almost surely: its expectation is the convergent sum
`C sum_j 2^(-j(2-sigma))`. Conditional symmetry makes the means
zero. Thus the distinguished-packet argument is genuinely applied
to the infinite centered packet series and the independent remainder.

At first good level j, the separated two-slope linear map has a
uniformly bounded inverse, and the full conditional phase density
has relative derivatives `C_l 2^(j|l|)` and translation ratio
`exp(-C2^j|e|)`. Insertions at level j-1 have size `O(2^(-j))`
with fixed positive probability. Their ratio cost is consequently
uniform in j. The positive Poisson probability ratio and at most
three preimages give ETO6, including arrays with zero counts in
coarser bins. No missing compound-Poisson component is omitted.

Iteration gives summability of every derivative-weighted level
contribution relative to p. The superexponential first-good
probability tail and the absolute distinguished-density derivative
bounds justify the smooth representative. The level-zero component
is positive everywhere. This reconstructs ETO7 for the FULL density.

## 3. Score, shifts, and the full physical clock

The relative first derivative bound implies a globally bounded
logarithmic gradient. Integrating it along a straight line gives
ETO8 with no additive constant. The relative second derivative
and first derivative bounds also give a bounded logarithmic Hessian.
Their combination yields quadratic paired logarithmic increments
at small displacement and linear increments at large displacement.

After kinetic normalization, the stable radial integrals are

    integral_0^1 r^(1-sigma)dr=1/(2-sigma),
    integral_1^infinity r^(-sigma)dr=1/(sigma-1).

This verifies every physical mark in ETO10 and its `c^(-sigma)/h`
factor. Increment evenness is exactly what permits the complete
paired generator. The strict remaining restriction sigma>1 is
needed for this upper estimate; the note does not silently include
sigma<=1 or truncate the outer physical marks there.

## 4. Age differentiation and true endpoint

Writing s=h+u, differentiation gives

    partial_u log ell = m/s + |w| s^(-1-1/sigma)/(sigma c),
    partial_h log ell = m/s-m/h
                          + |w| s^(-1-1/sigma)/(sigma c).

Both are nonnegative because `0<s<=h`, and their difference is
`m/h`. The left-boundary Levy test norm has the stated power
`s^(m+(2-sigma)/sigma)`; differentiating costs one power of s,
still integrable because that exponent is positive. Thus the
positive age and slope generators, transport commutator and
vertical endpoint in ETO11 all have the claimed signs and full
scope. The endpoint remains a genuine adverse current term.

## 5. The exponential own-noise moment does not use strict subadditivity

The bounded-jump component has every linear exponential moment by
its finite second-moment Levy cumulant; a finite coordinate/sign
cover yields its norm exponential moment. For large phase jumps,
`|D_(r-1)w|<=sqrt(2)|w|` and `r<=1` give an integrable exponential
jump moment for sufficiently small positive parameter. The ordinary
triangle inequality is enough for the compound-Poisson exponential
formula at exponent one. Independence proves ETO12.

Accordingly logarithmic observation cutoffs pay arbitrary fixed
polynomial tail errors. This is only an observer input for an
otherwise justified native fine face; no new original-law source,
label fidelity or removal cost is inferred from it.

## 6. The capacity consequence retains the unresolved constant

BCT's small-mark estimate needs the relative derivative bounds just
proved. Its middle-band argument uses the finite linear shift
constant C_1, and its far-band argument requires only `1<sigma`.
Hence its displayed polynomial upper tradeoff extends exactly as
ETO13 states.

The proof does NOT show that C_1 equals the coefficient one in the
birth tempering, and it does not establish a critical logarithmic
capacity tradeoff. SBC/OAC/EJC's strict stretched-exponential
tail asymptotics used additional strict-subadditivity arguments;
they have not been transplanted into this endpoint theorem. Removing
the strict-soft superlogarithmic lower obstruction therefore does
not establish an Osgood closure. The candidate correctly leaves the
complete live endpoint/current and native history gates open.
