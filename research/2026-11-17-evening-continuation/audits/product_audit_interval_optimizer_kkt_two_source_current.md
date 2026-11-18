# Independent audit of the actual interval optimizer and its two-source current

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/receiving_interval_optimizer_kkt_two_source_current.md,
IKT28 version 1, git blob 0a198ac6b3e9c6d9287ebe4e779022cd0bef0828.
Verdict: **NO_GAP_FOUND in the stated general-KKT and equal-two-source scope.**

## General optimizer reconstruction

The two thresholds satisfy c0+c1=ell and lie in [ell-delta,delta].
For fixed population the objective is convex in the decision. At an
interior optimum its available hinge subgradients have equal masses.
At a constrained endpoint, the threshold equal to delta has no strict
upper tail; its cap-atom subgradient interval begins at zero. The
one-sided optimality inequality says this interval overlaps the
opposite available tail interval. Equality can therefore still be
selected. This verifies IKT2, including atoms and zero risk.

The identity (u-c)_+=gamma(u-c) holds for every permitted hinge
subgradient. Equal masses then give IKT3. Any coupling of those
selected actual tail measures gives IKT4, and its integrand is
nonnegative on the selected support. The candidate correctly keeps
this matching output-dependent and does not call it a physical prior.

Partial minimization of a jointly convex function over a convex
decision set is convex in the live-label vector. The stated favorable
optimizer birth is therefore valid for fixed source weights. It does
not by itself control physical phase/weight changes.

## Exact equal-source envelope and receiver calculation

With masses 1/2, the Gaussian overlap is Phi(-A), so E=L Phi(-A).
Differentiating in either source height confirms the backprojected
label derivative before its mass is 2Phi(-A). The same factor follows
from the actual dominant-source kink subgradient g_other/g_own.
Using only the minority indicator would indeed give the wrong factor.

The old optimizer threshold is a on its source-dominant half-space
and a-L on the complementary half-space. Its exact own-coordinate
receiving cost is consequently

    c_prime(L+e)_+ +(1-c_prime)e_+.

For a tangent t in [0,1], the slopes after subtracting t e are
-t, c_prime-t and 1-t on the three linear pieces. The minimum is
at e=-L or e=0 and equals L min(c_prime,t), including t=0 or 1.
This verifies the full receiver minimization without refitting the
decision.

In the complete law current, the actual positive native drift has
coefficient 2c, and the compensated receiving term uses that same
tangent. Thus its paired lower expression is exactly IKT9, with
the physical generator's usual 1/2 factor kept outside. Its sign
proof is correct on every mark. Actual opposite-coordinate arrivals
and true zero-feature receivers are handled in the favorable direction.

## Full stable reserve and Gaussian moment

On t=s/A, with s in a compact subinterval of (0,log 2), the normalized
CDF ratios converge uniformly to exp(plus or minus s). Both clipped
terms are then unclipped, and K_A/c tends to 2cosh(s)-2>0.
The exact isotropic projection integral supplies the A^sigma factor.
Near zero K_A is quadratic and at infinity it is bounded, so no
small- or large-mark term is missing.

For the source-score moment, whiten the Gaussian and split its noise
into the separating normal and its orthogonal complement. The normal
coordinate conditioned on a Gaussian tail above A has sigma moment
at most C(A+1)^sigma. The orthogonal projected covariance is bounded
by L_phys^T Gamma^(-1)L_phys. This independently gives IKT12 and
then IKT13, with the bounded-A contribution paid by the width defect.

## Scope

The unequal-mass tangents in IKT14 are correct and lie in [c_i,1]
because the total overlap Z is at most either source mass. The
candidate properly does not infer their sourcewise sign from the
balanced computation. OIC28 separately proves a stronger unequal
two-source result under the actual shifted outward sign row; that is
an additional hypothesis and argument, not a correction to IKT28.

Neither the equal two-source class nor a static output-tail coupling
is closed under the native physical evolution. The candidate retains
that limitation and does not claim a target resolution.
