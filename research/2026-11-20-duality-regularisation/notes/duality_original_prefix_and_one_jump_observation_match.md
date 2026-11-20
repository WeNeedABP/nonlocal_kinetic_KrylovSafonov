# The original-prefix comparison still needs a same-time communication lower bound

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **OPJ34**.
Status: exact source-recovery and carrier comparison; a useful limitation
of one proposed last-window insertion. No actual-law or target
counterexample is claimed.

Version provenance: the initial exact **51e70a00f721c37e6bb1794dd7bec3795487852a**
is preserved in `versions/duality_original_prefix_observation_match_51e70a00.md`.
The current revision strengthens the algebraic diagnostic to preserve
each cohort's mass and explicitly scopes the numerical choice of h.

Complete inherited sources read and materialized:
`research/2026-11-03-evening/root_one_jump_spatial_domination.md`,
**1ae2662f9af83a633d39a78b2e6177c4411e6ba3** (OJD);
its audit **1035e8554aa9e1e9d00c2e4c042ab06c06bfdb8a**;
and TVD **5cb41fbb76bc87e9cc82285514a26262c9f34a67**.
The new proposed insertion concerns OPE34
**4203c1cd4fdad49c601ca9c97866974e2b79ced2** and SHS34
**0ddfcfc7eb8586835fb960a6539e83c024688fa4**. OPE is an input under
its declared matched-value/trace hypotheses; this note independently
checks the information retained by OJD, not OPE's full proof.

## 1. The exact inherited lower bound

OJD applies in ONE spatial dimension to the unchanged conservative
kinetic law with any predictable increment-even row between fixed
lambda and Lambda. From a compact incoming phase event A at time t,
it proves for every Borel E in a fixed bounded spatial interval B,

    E[1_A int_t^(t+h) 1_E(X_s)ds]
          >=c P(A) h^(2+sigma) Leb(E intersect B).       (P1)

Its witness is one original large jump of size comparable to 1/h,
selected predictably toward the half of E on one side of the current
position, with the remaining actual small martingale paid at the SAME
rare-event scale. The path then crosses that half of E at controlled
speed. The event is allowed to depend on E; the law is unchanged.

The retained observation in P1 is spatial position with physical time
ERASED over the interval. It does not contain velocity. The theorem
explicitly disclaims a fixed-time position density and simultaneous
overlap of the two colours.

## 2. What the new prefix estimate observes

OPE controls a weighted average of quantities of the form

    h^(-1) int_0^h [
       M(K_(t+s) nu_0^(t,s),K_(t+s) nu_1^(t,s))
       -M(K_(t+s) mu_0(t+s),K_(t+s) mu_1(t+s))]ds.       (P2)

Here the original prefix age s and the physical time t+s are retained,
and K is the declared full-phase observation. Each risk in P2 is a
SAME-TIME risk. The prefix laws are original bounded-row laws, so OJD's
actual-law hypotheses can hold after appropriate compact source
localization. That law match is useful but is not an observation match.

For the concave homogeneous quadratic risk,

    int_0^h M(a_0(s),a_1(s))ds
           <=M(int_0^h a_0(s)ds,int_0^h a_1(s)ds).       (P3)

Thus the risk of the time-erased populations is an UPPER bound for
the risk appearing in P2. An OJD lower bound on the former does not
lower-bound the latter. Erasing velocity makes a second channel
coarser, again in the direction of increasing overlap. Neither
operation can be reversed by positivity alone.

## 3. Exact minority calibration does not fix the direction

This elementary example records the missing temporal information.
It is only a comparison of positive measures, not a kinetic path law.

Let rho_A and rho_B be probability densities with disjoint spatial
supports, with rho_A bounded below on the chosen interval B. Fix
0<theta<1/2. During the first half of [0,h], set

    a_0(s)=[(1-theta)rho_A+theta rho_B]/2,
    a_1(s)=[theta rho_A+(1-theta)rho_B]/2,

and interchange the two components during the second half. Each cohort
has mass exactly 1/2 at EVERY time. The minority fraction is exactly
theta on the total support and

    M(a_0(s),a_1(s))=theta(1-theta).

Each time-erased colour is (h/4)(rho_A+rho_B), so both have a common spatial
floor stronger than P1 for 0<h<=1. Nevertheless

    int_0^h M(a_0(s),a_1(s))ds=h theta(1-theta),
    M(int_0^h a_0(s)ds,int_0^h a_1(s)ds)=h/4.            (P4)

The entire difference comes from hiding which half of the interval
was used. Smoothing the change over an arbitrarily short time interval
changes the same-time integrals by only the length of that interval.

Consequently even SHS's precise minority calibration, together with
a time-erased common floor, does not close P3. A true temporal-majority
or same-time kinetic estimate is needed. The example does not assert
that these assigned populations arise from the target's original row.

## 4. Why the tentative exponent comparison is conditional

If a separate valid argument produced a same-time gain comparable
to h^(1+sigma) per unit prefix time, one could compare it to OPE's
reported upper debt alpha/h+alpha d h. With d=alpha^(-kappa) and
h=d^(-1/2), the numerical window kappa>2/3 and
kappa<2/(2+sigma) would be nonempty only when sigma<1.

That arithmetic is not a theorem here: OJD provides P1, not the
hypothetical same-time gain. The missing implication precedes any
choice of exponents. In dimensions greater than one, OJD's one-dimensional
monotone crossing proof also requires a new argument; its stated
theorem cannot simply be reused.

There is a SECOND independent mismatch even if one were given an
appropriate same-time absolute overlap floor. OPE controls an EXCESS
over the existing risk of size theta=alpha d, whereas an occupation
floor bounds only the final total overlap. To make the absolute
per-unit floor h^(1+sigma) exceed that existing theta at
h=alpha^(kappa/2), one would need

    kappa(1+sigma)/2<1-kappa,
    equivalently kappa<2/(3+sigma).

This is incompatible with kappa>2/3 for every sigma>0. Therefore the
tentative small-sigma numerical window also presupposes a RELATIVE
gain above the calibrated minority. Such a gain would require a
separate reserve or a legitimate transport of a decontaminated majority
tag. SHS explicitly does not license subtracting a minority component
from the raw physical rate measures. This issue is distinct from the
time/velocity observation mismatch in P3.

These exponent restrictions concern the SPECIFIC balanced choice
h=d^(-1/2), not every possible use of OPE. A fixed or more slowly
shrinking h, together with an independently proved same-time gain
relative to the existing minority, is not excluded by this calculation.
An improvement of the height/time-average error would also change that
numerical choice. It would not by itself reverse P3 or supply the
missing relative gain.

## 5. The next executable action

One may declare a genuinely time-erased, spatial-only observation and
derive its full native fine/source/dual ledger. It cannot inherit the
fine bound for the original same-time full-phase observer by data
processing; hiding time and velocity can increase its fine risk.

Alternatively, retain OPE's actual observation and prove a temporal
majority regularization estimate on the ORIGINAL prefixes, with every
source and age factor specified. The inherited TVD shows exactly why
arbitrary faithful spatial proxies can have large temporal variation.
The new same-test original-prefix comparison is a new possible input,
but its conversion to that variation bound remains to be derived.

No favourable communication sign or small-sigma target resolution
has been inferred from the lower occupation floor alone.

