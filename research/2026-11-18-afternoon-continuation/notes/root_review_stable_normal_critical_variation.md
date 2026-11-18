# ROOT-NCV30-A1 — Independent audit of the stable normal variation theorem

18 November 2026. Reviewer: `/root`. **NO GAP FOUND under the explicit representative hypothesis.**

Source: NCV30 v2, `communication_stable_normal_critical_jump_variation.md`,
blob `0b5f0da191a63bd703de7308933dbe16686cef89`, read in full.
The pathwise compensated-annulus refinement was proposed by root and
is reconstructed below; the underlying actual receiving identity and
normal-regularity criterion were derived independently by communication.

The theorem is conditional on a bounded cadlag adapted representative
N of the actual Borel affine normal. It does not manufacture that
representative, finite critical jump variation, or the full target.

## 1. Receiving identity and the critical lower bound

The product N_0+N_x dot V is cadlag. Its ordinary-time zero identity
therefore holds at every interior time and at left limits. Subtracting
the two identities at an ORIGINAL velocity jump gives exactly

  N_(x,t-) dot w = -Delta N_t dot (1,V_t).

For |V_(t-)|<=M and |w|<=1, the norm of the receiving vector (1,V_t)
is at most M+2. The p-power receiving lower bound follows. Its right
side is predictable before the mark, so the actual compensator may
be used. Angular integration gives c_(d,p)|N_x|^p and radial integration
gives integral_epsilon^1 r^(p-1-sigma)dr, with logarithmic divergence
at p=sigma. No jump-time Borel value is inferred from an ordinary-time
version; the cadlag hypothesis is exactly what makes this step valid.

## 2. Pathwise conclusion, rather than merely infinite expectation

At p=sigma the integrand f=1_(|V_-|<=M)|N_x- dot w|^sigma has finite
square compensator. Its portion below radius 2^(-k) is at most
C 2^(-k sigma), using the ACTUAL upper stable bound. Thus the truncated
compensated sums converge in L2; summability of the tail bounds and
Borel--Cantelli also give almost-sure convergence along dyadic radii.

For that same realization the compensator is at least
c lambda k integral 1_(|V|<=M)|N_x|^sigma dt. On the event where this
ordinary integral is positive, the noncompensated sum diverges and
the receiving inequality forces the actual sigma-jump sum of N to
diverge. Countable exhaustion in M and compact time intervals is
legitimate. This avoids the invalid implication from an infinite
expectation to almost-sure divergence.

## 3. Corollaries and limits

Finite jump-p sum for p<=sigma implies finite sigma-jump sum because
N is bounded. The pathwise result then forces N_x=0 in ordinary
occupation, and its annihilation identity forces N_0=0. The alternative
stopping proof includes the true crossing mark and uses the predictable
indicator 1_(t<=S), so it has the correct endpoint convention.

Finite total variation is a sufficient corollary for sigma>=1 only.
A bounded martingale's quadratic jump budget is insufficient when
sigma<2. The compact-local ground-transform variant is valid because
the same localization gives a positive lower and finite upper mark
bound. None of these observations supplies the needed regularity of
the actual PSH/RMG normal, which remains an explicit open obligation.
