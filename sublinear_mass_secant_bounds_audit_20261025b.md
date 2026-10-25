# Whole-note audit of sublinear-mass secant bounds

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for SMS1--3 after the intrinsic-Stieltjes-measure
clarification described below. This is an independent LLM mathematical
review, not formal verification or external expert certification. No
signed kinetic-transport bound is certified.

## SMA1. Frozen source and provenance

I read the whole candidate `sublinear_mass_secant_bounds_20261025b.md`,
final Git blob `6f5aa7c1861bda4dab449cbb15fdc6551caec18e`. I reconstructed
the endpoint calculation, Stieltjes potential domination, row-power
estimate, global moment interpolation, and mixed-posterior Young bound.
The surrounding CSE and CTT sources and the exact original target had
already been read in previous tasks.

During review I requested that SMS2 use the intrinsic derivative of X
inside each quantile interval, with no ambient boundary jump atoms.
An ambient jump entering or leaving the physical cell can exceed 3h,
even though the oscillation of values inside the cell is at most 3h.
The author inserted this clarification before the final hash above was
recorded. I did not modify the candidate. This is not a blind review;
the intended use and its unpaid inverse-moment issue were supplied.

## SMA2. SMS1: endpoint calculation, including atoms and gaps

On 0<ell<h, the inequality
`ell^gamma<=h^(gamma-1)ell` is correct. Write the remaining ell as the
length of the interval between X(a) and X(c), then use Tonelli. For a<c
and X(a)<y<X(c) with ell<h, the source values belong respectively to
(y-h,y) and (y,y+h).

Monotonicity makes these two quantile preimages ordered intervals, up
to endpoint conventions that have zero Lebesgue measure. Let their
lengths be A and B and their intervening quantile gap be D>=0. After
translation, the denominator c-a is p+D+q. Deleting D can only increase
the integrand. Direct integration gives

    integral_0^A integral_0^B (p+q)^(-gamma)dpdq
      =[A^(2-gamma)+B^(2-gamma)-(A+B)^(2-gamma)]
          /[(gamma-1)(2-gamma)].

This formula and finiteness hold for 1<gamma<2, including A=0 or B=0
by continuity. Concavity of the power 2-gamma bounds the numerator by
a structural multiple of (A+B)^(2-gamma). The quantile gap can contain
an atom at y; discarding it is still an upper bound. Also A+B is at most
mu((y-h,y+h)). This proves SMS1.1 without assuming a density of mu or
continuity of X.

For the local average m_h, Tonelli gives exactly

    integral m_h(y)dy=M,
    integral y^2m_h(y)dy=integral x^2mu(dx)+(h^2/3)M.

Open interval endpoints do not affect these y integrals, even when mu
has atoms. With w=1+y^2, weighted Holder gives SMS1.2. Its remaining
weight is integrable exactly when r/(1-r)>1/2, that is r>1/3.

Taking r=2-gamma=1-kappa yields

    h^(gamma-1)(2h)^r integral m_h^r
       <=C h^(gamma-1+r)=C h.

Thus SMS1.3 has the correct h power and requires the stated moment bound
and kappa<2/3. It is not the older moment-free h^gamma estimate.

## SMA3. SMS2: intrinsic Stieltjes measure and endpoint jumps

If X(a) belongs to J_k and 0<|X(c)-X(a)|<h, then X(c) lies strictly in
K_k. Both quantile arguments therefore belong to its preimage interval
I_k, whose length is M_k. All values of X inside this interval lie in a
physical interval of length 3h.

Restrict X to the interior of I_k and take its distributional/Stieltjes
derivative there. Its total mass is at most the internal oscillation 3h.
Boundary jumps of the ambient function are not included. This is crucial
for the claimed mass bound. For almost every pair of interior quantile
arguments, differences of X are represented by this intrinsic measure.
One may choose a one-sided-continuous representative; changing the
countably many discontinuity values changes neither mu nor the asserted
row integrals. Quantile interval endpoints are also a null set.

For c>a, write `X(c)-X(a)` as its intrinsic Stieltjes integral between
a and c. Tonelli then yields the inner integral

    integral_y^infinity(c-a)^(-1-kappa)dc
       =(y-a)^(-kappa)/kappa.

The left side of a is identical. Multiplication by the oscillation bound
(3h)^kappa gives SMS2.2. This argument includes internal Stieltjes atoms
and singular continuous variation. A row at an atom can have an infinite
potential, but the relevant row set is null and the following integrated
bound includes such atoms correctly.

Let H=nu(I). For H>0, Jensen for p>1 gives

    [integral |a-y|^(-kappa)nu(dy)]^p
       <=H^(p-1)integral |a-y|^(-kappa p)nu(dy).

For s=kappa p<1 and any y in the interval,

    integral_I |a-y|^(-s)da
       <=2|I|^(1-s)/(1-s).

Tonelli and H<=3h therefore give

    integral_I [C_kappa h^kappa integral|a-y|^(-kappa)nu(dy)]^p da
       <=C h^((1+kappa)p)|I|^(1-kappa p),

which is SMS2.3. If H=0, X is constant almost everywhere on the interval
and the row contribution is zero. Cells of zero quantile mass also cause
no difficulty.

The quantile preimages of the half-open J_k partition the source rows.
On each one, the whole row W is bounded by the larger I_k integral just
estimated. Summing proves SMS2.4 without an unrecorded overlap factor.

## SMA4. The global step-density estimate and the p range

For n_h=M_k/h on J_k,

    integral n_h=sum_k M_k<=3M.

Each physical point belongs to at most three enlarged K_k. If x belongs
to K_k and y to J_k, then |x-y|<=3h (in fact 2h suffices). Consequently

    integral y^2 n_h(y)dy<=C[ integral x^2mu(dx)+h^2M ]
                         <=C(1+C_0).

Thus the same weighted Holder estimate applies to this step density,
even though its mass may be larger than M: its mass and second moment
are bounded by structural constants.

Put r=1-kappa p. Its required range is r in (1/3,1), equivalently
0<kappa p<2/3. Direct calculation gives

    sum_k M_k^r=h^(r-1)integral n_h^r<=C h^(r-1).

Combining with SMS2.4 leaves exponent

    (1+kappa)p+r-1=p.

This proves SMS2.1 for exactly the displayed range 1<p<2/(3kappa).
The local Stieltjes kernel only required kappa p<1; the stronger
restriction arises from the global second-moment interpolation. No
endpoint assertion at kappa p=2/3 or optimality claim is proved.

## SMA5. SMS3: weighted inverse moments and mixed posteriors

Holder with the proven row Lp bound gives

    integral W(a)I_beta(a)da
       <=C h ||I_beta||_(L^(p')).

Jensen under each probability posterior product gives

    I_beta(a)^(p')
      <=E_(pi_a^N)(epsilon^2+R_N^2)^(-beta p'/2).

These are the two inequalities in SMS3.1 with the correct exponents.
At fixed epsilon all moments are finite; the statement does not claim
a bound uniform in epsilon for its right side.

The positive Gaussian-center/Laplace representation of an inverse spread
moment gives the mixed feature Q_a^k Q_c^(N-k). Weighted Young yields

    Q_a^k Q_c^(N-k)<=(k/N)Q_a^N+(1-k/N)Q_c^N.

Integrating the positive representation proves SMS3.2 exactly, including
k=0 or k=N. For the full symmetric secant domain, the two resulting
terms integrate to the same row expression by exchange of a and c;
a triangular domain is bounded by the full one. There is no missing
dependence on the ordering of the samples.

The argument also works after any individually chosen measurable
translations of the posteriors. Their same-base N-sample spreads, and
hence I_beta, are translation invariant. When the translations are
posterior means, existence of those means is understood; no centering
is needed for the unshifted statement.

Finally, SMS3 explicitly retains the higher inverse moment on its right
side. CTT can supply its collision-side source after choosing N large
enough for the desired exponent, but does not pay its physical-time
integral for spatially selected posteriors with uncontrolled transport.
Neither the h gain nor the mixed-posterior Young inequality removes
that obligation. The note is a valid geometric and algebraic input,
not a completed signed spatial primitive or original-target proof.
