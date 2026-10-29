# Independent audit of one-interaction dense-packet occupation

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND in ODP's free plus first-interaction spatial L2
statement.** No full-resolvent bound is supplied.

Frozen source read fully:
`trace_one_interaction_dense_packet_occupation.md`,
`637fa8ff9f02ca6f852b2c0bf39610112dd2f008`.
The corrected complex Fourier convention is that of BCS
`9787c61555d466c8384379df896b0bb8ee569412`.

## 1. Positivity, order and the first free leg

The absolute first-interaction measure has total mass at most
q=epsilon/a0 at each terminal (t,xi). Cauchy--Schwarz against
that measure gives precisely ODP3.1, with only ONE remaining
collision factor and one factor q. This is essential; squaring
the stable mark factor separately would be a different argument.
Tonelli applies because every subsequent bound is nonnegative.

For t>=a and an interaction time s<a/2, the last free flight has
length at least a/2. It alone gives exp(-c_a|xi|^sigma).
The collision factor is bounded by C_b min(|xi|^2|w|^2,1).
Integrating frequency and the bounded time range gives
C min(|w|^2,1), independently of the packet shifts.

For s>=a/2, the preceding free interval has a uniformly positive
length. The finite-dimensional norm equivalence
integral_0^s |A+uB|^sigma du>=c(|A|^sigma+|B|^sigma)
is valid for every sigma>0: the continuous homogeneous function
has positive minimum on the unit sphere in (A,B), since only
A=B=0 makes the affine function vanish almost everywhere.
No convexity assumption for sigma<1 is hidden here.

With terminal eta=0, the last flight exponent is exactly
c h^(1+sigma)|xi|^sigma. The preceding free leg controls both
|xi+n|^sigma and |h xi+m|^sigma. Thus ODP3.2 retains the
two separate pieces needed for the next integration.

## 2. Uniform mark gain in every dimension

For |xi|=R>1, set e=xi/R and y=hR, so dh=dy/R and
h^(1+sigma)|xi|^sigma=y^(1+sigma)/R. At a fixed xi, the
line integral of exp(-c|y e+m|^sigma) is uniformly bounded
over all vectors m. Projecting onto e reduces it to the
integrable translated one-dimensional exponential.

The remaining y factor is bounded by
C min(|w|^2 R^(2/(1+sigma)),1). This uses a supremum in y,
not an unjustified independence of m and the other shift.
The translated xi exponential has a uniformly bounded
R^d integral. Its residual scalar maximum is

    sup_(R>=1) R^(-1) min(|w|^2 R^(2/(1+sigma)),1)
       <= |w|^min(1+sigma,2),        |w|<=1.

For 1+sigma<2 the junction R=|w|^(-(1+sigma)) maximizes
the expression; for 1+sigma>2 the endpoint R=1 dominates.
At equality both formulas give |w|^2, without a logarithm.
For |w|>=1 it is bounded by one. The |xi|<=1 part already
costs C min(|w|^2,1). These statements prove ODP4.4.

The full stable radial integral is finite: its small-radius
power is min(1+sigma,2)-sigma-1, equal to zero for sigma<=1
and to 1-sigma>-1 for sigma>=1. Its large-radius mass is finite.
Only AFTER this uniform bound does one integrate the arbitrary
packet measure using its per-mark variation at most epsilon.
Thus no frequency-count or radial-separation hypothesis enters.

## 3. Conclusion and limitation

The result is uniform over every initial probability because
the initial characteristic is used only through its modulus
bound one. It yields real spatial L2 inverse Fourier
representatives for F0 and TF0 on buffered time intervals,
without asserting their individual positivity.

The actual-law truncation/existence argument extends to all
dimensions without a sparse support premise: finite mark
proposals and frequency truncation give the same uniform
smooth-test convergence, stable tightness and characteristic
contraction. The L2 calculation itself can also be read
purely analytically from the displayed Duhamel operator.

At higher order the function before the final interaction is
T^(r-1)F0 rather than a free leg. The two free damping factors
used above cannot simply be restored. In particular, selecting
an interior long flight and integrating earlier words reverses
the frequency dynamics; a shifted incoming collision intensity
may carry uncontrolled mark-frequency complexity. A forward
geometric bound on accepted count alone does not pay that
adjoint integration. No polynomial bound in r, no summation
of the full series, and no unrestricted Holder conclusion
is certified by this audit.
