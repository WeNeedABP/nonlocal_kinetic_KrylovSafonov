# Audit of the BV-weighted time-erased occupation norm

Date: 2026-10-30. Auditor: `/root`.
Frozen candidate: `cutoff_time_erased_bv_weight_translation.md`, Git blob
`da63e78f05fe42bc9ff150ccdb7eb21534c76419`.
Verdict: NO_GAP_FOUND at its stated scalar-projection scope.

Root proposed the bounded primitive and velocity cutoff. The author
supplied the full future-weight extension. This is a reconstruction of
the resulting proof, with that contribution disclosed; it is not formal
verification or a claim of independence from the initial proposal.

The centered inverse velocity test f_r=b(v)chi((e.v-c)/r)/(e.v-c) is
bounded by C/r, has first and second derivative bounds C/r^2 and C/r^3,
and satisfies (e.v-c)f_r=b chi. Splitting stable marks at r gives the
exact generator and bracket orders r^(-1-sigma) and r^(-2-sigma).
The transport derivative of f_r(V)phi(e.X-ct) is bounded without a
velocity moment because this inverse factor cancels the speed.

For a terminal bounded path variable H, its bounded martingale
M_t=E[H|F_t] has an orthogonal jump projection with total L2 energy
at most E|H-EH|^2. No representation of the whole filtration is needed.
The product cross term is the jump-projection integrand times Delta f_r;
position is continuous and contributes no jump. A continuous martingale
component of M has zero cross with this pure-jump/finite-variation test.
Cauchy--Schwarz therefore gives the order r^(-1-sigma/2)||a||_2, lower
than the main r^(-1-sigma) current source. Complex weights follow by
real and imaginary decomposition with an immaterial constant.

The resonant error uses |M|<=1 and PTC's unconditional terminal small-ball
bound. Choosing theta<sigma makes its t^(-theta/sigma) singularity
integrable at zero, including an arbitrary atomic initial velocity.
Zero extension of a BV time weight includes both endpoint jumps and
controls its supremum. Smooth interior approximation in L1 has uniformly
bounded zero-extension variation, and the current measures converge in
TV for fixed r. Thus no unproved endpoint trace of M is required.

A finite measure on the line with finite distributional derivative has
an L1 BV density, by mollification and local BV compactness. Its global
variation bounds both its L-infinity norm and its translation difference.
Combining this off-slab density with the O(r^theta) TV resonant error,
and choosing r=|z|^(1/(theta+1+sigma)), proves the asserted Besov modulus.
The same optimization with |E| proves the weak-Lp endpoint, with
p=1+theta/(1+sigma). The exponent is reduced from PTC only to pay the
initial layer; a positive time buffer permits its original exponent.

For an adapted finite-variation weight, the product increment is the
POST-jump f_r times the weight increment. Its variation is bounded by
C r^(-1) E TV(B), including simultaneous physical/weight jumps. This
checks the geometric count weights W and 1-W without a count factor.

The compactness conclusion requires spatial tightness for a global L1
statement. In higher dimensions the theorem concerns each scalar
projection, not the full spatial measure. It controls time-erased
occupations and gives no joint physical-time density or decoder. An
age-normalized recent-source population still has a potentially divergent
1/age variation cost. The inherited GFD Fourier result and MWP packet
estimate are properly credited; the new assertion is the TV norm and
weight scope, not a first pointwise Fourier decay mechanism.
