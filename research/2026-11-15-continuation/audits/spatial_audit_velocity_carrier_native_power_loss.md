# Independent audit: native velocity carriers produce a spatial power loss

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Status: **CHECKED / NO_GAP_FOUND in LGC's fixed-tuple adjoint scope.**

Exact source: `../notes/alternate_velocity_carriers_force_logarithmic_and_power_losses_in_dense_spatial_occupation.md`,
LGC v1, blob `3f658826f863d0fd3bb5edf7e52697e017274103`.
The reviewer did not participate in the construction. The two listed
authors' concurrent derivations are disclosed in the source; the
present review independently reconstructs the complete lower bound.
DWG v1 `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82` was read in full
and reviewed separately in `spatial_audit_dense_interaction_word_geometry.md`.

## 1. Genuine row, initial law, and all-order signs

The read scale is k_N=N^(1/(1+sigma)); the smallest velocity carrier
is at least N^gamma, with gamma>1/(1+sigma). Thus for all sufficiently
large N the read band is disjoint from every carrier band. Successive
carrier bands are separated by ratio five. At each physical mark at
most one cosine is active, so q_N has the same bounds a_0 plus-or-minus
kappa for every N. The union of modified bands has finite intensity
for each finite N, while all other marks retain the stable baseline.
Finite proposal interlacing on that union gives an actual full law;
in particular a negative perturbation is implemented by acceptance
of a dominating positive row, not by a negative jump intensity.

The same product initial law is used for every N. Its Fourier
transform is exactly `1_(n=0) exp(-|eta|)`, nonnegative at EVERY
frequency reached by a word. The full Cauchy velocity tail is valid
for every stable order in the construction; no finite first moment
is required to integrate an almost surely cadlag velocity path over
a compact time interval.

Every actual-law interaction contributes minus its nonnegative output
symbol and the positive cosine factor one half. The initial transform
and all stable damping factors are nonnegative. Therefore every order-K
word has sign (-1)^K. At amplitude -kappa all terms have the SAME
nonnegative sign, and the zero-order coefficient at spatial frequency
N is zero. The DWG row-mass induction gives `|R_K|<=a_0^(-K)`, so
the claimed geometric majorant is valid for kappa<a_0. The native
sum may consequently be bounded below by selected words without a
remainder or cancellation error.

## 2. Independent reconstruction of the selected words

For a subset S of the carrier indices, first read the outgoing
mode (N,N) with negative sign, then write its carrier frequencies
with positive signs in decreasing order. At the read interaction
the input to the symbol is N*tau_1. Immediately afterward the
spatial frequency is zero and the velocity frequency is exactly
`N(t-1)`, independent of tau_1. On the interval I_S this equals
`-K_S+xi`, with `-d_0<=xi<=0`.

Before each write the remaining carrier sum is between its largest
member k_j and (5/4)k_j. The small xi perturbation keeps the absolute
symbol argument between k_j and (3/2)k_j. After the last write the
initial velocity argument is xi, so the full Cauchy factor is at
least exp(-d_0). These signs and the time-independent post-read
frequency are the essential features; they check directly against
DWG2 rather than a field/input-symbol convention.

The age rectangle has first interval `[a_N,2a_N]` and following
lengths `[k_j^(-sigma),2k_j^(-sigma)]`. Its total length tends to
zero uniformly over ALL subsets, because their geometric sum is
bounded by the smallest carrier scale. For large N it lies in the
genuine ordered simplex for every t in I_S. The gap-coordinate
Jacobian is one.

Complete-band stable scaling gives a positive read factor
`c_read*k_N^sigma` and write factors `c_write*k_j^sigma`. The
rescaled arguments range over compact subsets of (0,infinity),
on which the integral of 1-cos is strictly positive. Their powers
cancel the corresponding interval lengths exactly. The read action
is at most `2^(1+sigma)/(1+sigma)`, every write-gap action is at most
`2*(3/2)^sigma`, and the final initial interval costs at most
`d_0^sigma`. The stable coefficient a_0 enters only through the
fixed exponential constants. Including all one-half cosine factors
therefore proves `c_0*c_1^m`, with constants independent of N and
the chosen subset. The empty subset satisfies the same calculation.

## 3. Disjoint windows and the actual power lower bound

The sum of all carriers is less than N/4. Each focal window I_S
therefore lies in (1/2,1], and the empty subset's window ends at 1.
Different base-five subset sums differ by at least k_(j_min), so
ALL windows, including those for different subset sizes, are
disjoint. Their common length is d_0/N.

For a fixed m, integration over its binomial(J,m) windows proves
LGC11. At m=1 the count J is comparable to log N, giving the stated
weighted second-order logarithmic loss. For the complete negative-
amplitude law, positivity permits retention of the selected m+1
term on each window. Squaring this one nonnegative term and summing
over the disjoint windows gives exactly

    (d_0*c_0^2*kappa^2/N) [1+(kappa*c_1)^2]^J.

Using `J>= (1-gamma)L-1`, N=5^L, proves the stated positive theta.
Decreasing c_1 to at most 1/(4a_0) is harmless and ensures theta<1.
All choices fixing ellipticity, amplitude, gamma and these constants
precede N tending to infinity.

## 4. Exact conclusion

A single Fourier coefficient gives the lower bound on the squared
H_x^s norm, with harmless fixed torus-normalization constants. It
also gives infinite norm if no such density exists. Consequently
the full family cannot retain DBI's whole first-order range s<1/2:
there is divergence for s>(1-theta)/2, including some s<1/2.

This is an adjoint regularity limitation at one fixed structural
tuple. It permits a smaller positive exponent and does not provide
one bounded classical payoff separating nearby states. The global
linear transport and periodic-position/unwrapped-velocity setting
remain explicit. No target counterexample or target resolution is
deduced. The source's distinction between this matched lower family
and a general unmatched upper-bound problem is also correct.
