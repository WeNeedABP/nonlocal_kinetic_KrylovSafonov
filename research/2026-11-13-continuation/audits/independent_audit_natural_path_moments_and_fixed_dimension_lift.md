# Independent audit: sharper natural path moments and fixed-dimension lifting

Date: 2026-11-13 UTC. Auditor: /root/current_bound.
Candidate: NML v2, notes/sharper_natural_path_moments_and_fixed_dimension_lift.md.
Exact Git blob: 4e3c82f3e99140dcb5623cce6f500514d923e758.
Verdict: **NO_GAP_FOUND at the stated actual-law and fixed-dimension scopes.**

Disclosure: I independently checked v1 and supplied the optional cutoff-weight
argument now included as NML18a--b, together with the elapsed/count-horizon
and unattained cadlag supremum clarifications. Thus the review of that new
PV paragraph is a reconstruction of a jointly developed repair, not wholly
independent verification of its invention. The maximal estimate and optional
natural-law gain were reconstructed independently.

## 1. Sources and fixed law

I read both NML versions and checked the exact target at
`docs/research/TARGET.md`, blob 7cec0ec9965a2ec783f4c80b2af915ee29632f24.
GSR's exact product-start likelihood and NLA v2's actual natural law were
already read at blobs 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4 and
a0b78dd9cf86ae5c47327a3028c7754b878fd8e9. The source assumptions are the
extended original EVEN row and its genuine receiver r; this is not an
estimate for an arbitrary incoming natural velocity distribution.

The initial law tilt is part of the density. Under the original product
receiver r, the time-zero density is g(V_s)/a, whose mean is one. The
subsequent multiplicative martingale cancels its initial g denominator,
leaving the exact expression NML4. Since g is bounded and its ground-state
potential is uniformly bounded, the density process is a bounded true
martingale on every fixed finite horizon. This validates optional change
of measure at the actual first velocity exit, including overshoots.

## 2. Original maximal tail and natural stopping-time gain

The initial receiver has tail CR^(-sigma). For jumps above R/4, the
expected physical count is CHR^(-sigma), so Markov bounds the event of
any such jump without requiring its first moment. The compensated sum of
all remaining jumps is an L2 vector martingale with bracket at most
CHR^(2-sigma). Changing the truncation radius produces only a symmetric
annular integral of wq, which is exactly zero by increment evenness.
Therefore, if the initial velocity is below R/2 and no large jump occurs,
exiting R requires a small-martingale excursion of at least R/2. Doob's
inequality gives the claimed CR^(-sigma) bound. All sigma in (0,2) are
covered; no finite-variation representation was used for sigma>=1.

At T_R the actual receiving velocity has size at least R. Hence the
optional density supplies a second factor R^(-m), m=d+sigma, and

  P^g(T_R<=H)<=C R^(-m) P(T_R<=H)<=C R^(-d-2sigma).

The stopped density identity is legitimate at T_R wedge H and retains the
same event and same path. For the path supremum use a strict threshold or
limits of radii; v2 explicitly addresses cadlag suprema which are not
attained. Integrating this tail proves every p<d+2sigma path-sup moment.
The initial natural receiver has exactly the power tail R^(-d-2sigma),
so moments at and above the threshold diverge already at time zero.
The claimed sharpness is therefore justified for this fixed receiver.

For any p strictly below the threshold, one may choose q>1 with pq still
below it. Holder then combines the path moment of order pq with the
Poisson exponential moments of the genuine reset count. No independence
of count and velocity is needed. The fixed elapsed horizon count is
Poisson(aH); for NLA's absolute endpoint the conditional duration is H-s
and the same moments are bounded by those at duration H. Version 2 keeps
these chronologies distinct. Finite cohort masses simply multiply the
unnormalized estimates.

## 3. Exact dimensional lift, including the PV convention

With D=d+k, direct scaling in w' gives

  int_R^k |(w,w')|^(-D-sigma)dw'
       =c_(D,d,sigma)|w|^(-d-sigma),

with finite positive c. Defining q_D=q_d/c off the null slice w=0
therefore preserves the required ellipticity with lambda_D=lambda/c,
Lambda_D=Lambda/c and full increment evenness. The specified constant on
the null slice makes every nonzero mark defined without changing the
integral. The D-dimensional source balls project inside the original
source balls; f_D and h_D are independent of the extra coordinates.
The transport operator reduces exactly to the original one.

The target does not explicitly define 'classical' by C2 velocity
regularity. The v2 cutoff argument avoids adding that premise. At each
full cutoff |W|>epsilon, boundedness of f makes the integral absolutely
convergent. Integrating the auxiliary marks gives the monotone radial
weight chi_epsilon in NML18a, equal to one above epsilon and increasing
from zero to one below it. The original evenness makes its symmetric
PV equal to the paired PV. If A(r) is the original inner paired integral,
existence of that PV gives A(r)->0. Stieltjes integration by parts yields

  int_(0,epsilon) chi_epsilon dA
       =A(epsilon)-int_(0,epsilon) A dchi_epsilon,

whose magnitude is at most 2 sup_(0<r<=epsilon)|A(r)|. The latter tends
to zero. Thus the full-dimensional ball-cutoff PV tends to the original
one even if absolute convergence of the full paired integral was not
assumed. No unpaired PV interchange or additional regularity convention
is hidden in NML18.

The lifted bounded solution satisfies the exact higher-dimensional target.
Its sup norms equal the original norms because the zero-extra-coordinate
slice recovers the entire original domain. That slice is isometric for
the requested Euclidean Holder distance and lies in the corresponding
interior cylinder. A structural estimate in fixed D therefore implies
the original one. Conversely an original violating family lifts to a
violating family for the fixed higher-dimensional structural tuple.

## 4. Allowed use and remaining scope

Choosing fixed D>d with D+2sigma above a prescribed finite moment order
and then rebuilding the dimension-general native construction is legal.
The constants may depend on this chosen D, which is fixed before the
small-defect sequence. This does not project a previously constructed
natural law, preserve its old posterior by fiat, or let D grow with alpha.

The audited note removes a finite-moment restriction for potential native
arguments and improves a same-path moment estimate. It provides no bound
for HSF's common conditional velocity flux, no spatial occupation theorem,
and no resolution of the target Holder estimate.
