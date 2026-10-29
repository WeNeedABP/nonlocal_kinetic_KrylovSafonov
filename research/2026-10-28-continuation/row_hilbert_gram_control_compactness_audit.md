# Independent audit of Hilbert Gram-control compactness

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_hilbert_gram_control_compactness.md`, blob
`c72f893075097809571c97a369a79bb7adf02c12`.
The initially assigned version was `b0719c99339ccca95be5b8af80d98f595712b791`.
The reviewed final version explicitly adds the input factor measurability,
uniform initial moment and full kinetic-characteristic assumptions.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Independent separate-agent written
reconstruction of the complete HGC note. The deterministic time-marginal
argument was checked against RTB2, and actual-law martingale compactness
against RWC/MRP4 and this reviewer's earlier RWC audit. A further separate
agent, `/root/audit_row/gram_trace_check`, independently reconstructed
HGC2/HGC5 at the intermediate version `cbcdf033115b2586ff5dcbc538f6e91dce345e4e`
and found no gap. The final added kinetic assumptions do not change those
sections. No numerical or formal proof-assistant verification was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** HGC1--HGC6: compactness of varying
separable Hilbert representations, deterministic increment factors after
time relaxation, predictable feature reconstruction, the global remainder
budget and its current-state averaging. This audit does not certify the
separate HSH Holder theorem or re-audit EAD's entropy theorem. Neither is
needed to establish HGC's factor-closure statement itself.

**VERDICT: NO_GAP_FOUND** for the final version in this scope.

## Exact hypotheses and control measurability

The actual laws are conservative kinetic laws with `X'=V` or its reflected
convention, no continuous velocity martingale and zero symmetric-truncation
velocity drift. Their predictable even jump multipliers share fixed positive
ellipticity constants. A common finite horizon and one uniform initial beta
moment, `0<beta<min(1,sigma)`, give the usual path tightness. The factor spaces
may differ with the sequence and have unbounded dimensions. The factors
`b_n` are strongly predictable, while `c_n(t,w)` are deterministic strongly
jointly measurable maps, even in the increment. Their separate bounds are
`sqrt(R)` with fixed finite nonnegative `R`.

These assumptions make `h_n` a predictable weak-star `L_infinity(m)` control.
They also make `G_n(t)` a deterministic measurable weak-star kernel control:
its pairings with `L1(m x m)` tests are measurable by Fubini. Countably many
predual tests characterize the measurable maps into the compact metrizable
balls. Thus the retained random measures in HGC4 are well defined. The
eventual annular bounds use one bound `B` and hold at almost every actual
control, not just after taking expectation.

## Most fragile step reconstructed: localized traces and bounded features

Let `H0=L2(m)`, where the stable reference measure `m` is finite. A bounded
kernel on `m x m` defines a bounded operator on `H0`. Symmetry gives
self-adjointness; positivity is the nonnegative quadratic-form condition.
For an original feature map `c`, the operator

    C_E f = integral_E c(w) f(w)m(dw)

is Hilbert--Schmidt from `L2(E,m)` into its separable feature space, with

    ||C_E||_HS^2 = integral_E ||c(w)||^2 m(dw) <= R m(E).

Its squared norm on a finite orthonormal family is therefore bounded by
`R m(E)`, proving HGC2.1 for every original Gram kernel.

For any fixed such family, the sum in HGC2.1 is a continuous weak-star
pairing against the `L1(m x m)` function
`sum_j f_j(w)f_j(w')`. Each test is fixed when taking a limit. All localized
trace inequalities, positivity, symmetry, separate evenness and the
`L_infinity` bound consequently define closed sets. Arbitrary intersections
of these closed sets remain closed. Since `L1(m x m)` is separable, the
resulting bounded weak-star class is compact and metrizable. Convexity
also follows from these linear inequalities.

There is no use here of values on the measure-zero diagonal `w=w'`.
For a limit kernel `G`, fix an orthonormal basis of `H0`. Its first `N`
quadratic forms have sum at most `R M`. Letting `N` increase gives

    sum_j ||Q_G^(1/2)e_j||_2^2 <= R M.

Hence the square root is Hilbert--Schmidt, `Q_G` is trace class, and its
trace is bounded by `R M`. For a fixed measurable set `E`, repeat exactly
this finite-ONB argument on `L2(E,m)`, identifying that space with the
range of `P_E=1_E`. It gives the stronger localized statement

    Tr(P_E Q_G P_E) <= R m(E).

Now fix a time `t` and set `c_j(t)=Q_t^(1/2)e_j`. The Hilbert--Schmidt
identity is

    integral_E sum_j |c_j(t,w)|^2 m(dw)
      = sum_j ||P_E Q_t^(1/2)e_j||_2^2
      = ||P_E Q_t^(1/2)||_HS^2
      = Tr(P_E Q_t P_E)
      <= R m(E).

The last identity can be written as `||A||_HS^2=Tr(AA*)` with
`A=P_E Q_t^(1/2)`, so no questionable diagonal-kernel or cyclic-trace
manipulation is needed. Because the inequality holds for every measurable
`E`, the nonnegative sum of feature squares is at most `R` almost
everywhere. This is a pointwise essential bound, not merely a bound on
its integral over the whole increment space. No factor of `M` is lost.

## Closed domination and deterministic Gram marginal

Every original baseline satisfies

    |<h,f>|^2 <= ||b||^2 ||integral c(w)f(w)m(dw)||^2
                <= R <Q_G f,f>.

For each fixed `f in H0`, both sides are continuous in the respective
weak-star variables: finiteness of `m` gives `f in L1(m)` and
`f(w)f(w') in L1(m x m)`. A countable dense family suffices because
both sides are continuous in `f` in the `L2` norm. Thus admissible
`(G,h)` pairs form a compact closed constraint independent of the
original feature dimension.

The first marginal of each retained random control measure is the
deterministic measure `lambda_n=dt delta_(G_n(t))`. Take a subsequence
on which these deterministic measures converge to `lambda=dt mu_t`.
Projection of the random full control measure onto `(t,G)` is continuous.
Since its projection equals `lambda_n` almost surely before the limit,
the limit projection equals `lambda` almost surely, by the continuous
mapping argument. This is stronger than equality of expected marginals.

Disintegrate the limiting random measure predictably using left time
averages, as in MRP4. The equality of projected measures implies that
its `G` marginal equals `mu_t` outside one time-probability null set;
a countable determining family on the compact Gram space gives the
simultaneous statement. Therefore

    G_bar(t)=integral G mu_t(dG)

is deterministic, measurable and remains in the convex Gram class.
It is also the Gram-coordinate barycenter under the full joint kernel
`q_t`, even though `G,h,k` can be correlated inside that kernel. Jensen
and the domination condition give

    |<h_bar,f>|^2 <= integral |<h,f>|^2 q_t
                    <= R <Q_(G_bar(t)) f,f>.

The simultaneous inequality for all `f` follows from the countable
dense test family. No independence premise is introduced.

## Measurable square-root features and predictable coefficients

The deterministic operator field `Q_t` is weak-operator measurable and
has uniform operator bound `R M`. Separability of `H0` gives strong
measurability of `Q_t f` for each fixed `f`. Uniform boundedness and
simple-vector approximation then also permit a strongly measurable
varying vector as input. Polynomial approximation of the square root
on `[0,R M]` gives strongly measurable `Q_t^(1/2)e_j` for every basis
vector. These `L2`-valued maps have joint measurable representatives in
`(t,w)`; one may construct them by measurable simple approximations
with summable `L2` errors.

The set where `sum_j |c_j(t,w)|^2>R` is jointly measurable and has zero
increment measure at every admitted time, after repairing a deterministic
time-null exceptional set if needed. Set all feature coordinates to zero
there. The coordinate sequence is then a strongly measurable `ell2` map,
with norm at most `sqrt(R)`. Since `G` is even separately in its arguments,
`Q_t` vanishes on the odd subspace and has range in the even subspace.
The same holds for its square root. Symmetrizing the representatives
therefore preserves their `L2` classes; the triangle inequality preserves
the pointwise norm bound. It yields an even deterministic feature map.

For each admitted `(t,omega)`, domination makes the rule

    Q_t^(1/2)f -> <h_bar(t),f>

well defined and bounded with norm at most `sqrt(R)`. Riesz representation
on the closure of the square-root range gives a unique minimal vector
`b_t` perpendicular to `ker Q_t`, with

    h_bar(t)=Q_t^(1/2)b_t,   ||b_t||_2<=sqrt(R).

No assertion that the square-root range itself is closed is needed.
The explicit approximants in HGC5.3 satisfy

    Q_t^(1/2)(Q_t+epsilon Id)^(-1)h_bar(t)
       =Q_t(Q_t+epsilon Id)^(-1)b_t.

By spectral calculus they have norm at most `sqrt(R)` and converge
strongly to `b_t` as `epsilon` decreases to zero. Use a fixed countable
sequence such as `epsilon=1/j`. Weak-star predictability of `h_bar`
implies strong `H0` predictability, by separability and its scalar basis
coordinates. For fixed epsilon the bounded continuous spectral functions
can again be uniformly approximated by polynomials. Deterministic Borel
time dependence is predictable, so each approximant is predictable.
Its sequential strong limit is predictable. Defining zero on the
predictable null exceptional set makes the claimed version explicit.

Write `b_vec=(<b_t,e_j>)_j`. The feature series converges absolutely
pointwise by Cauchy--Schwarz and is bounded in magnitude by `R`. Its
partial sums equal `Q_t^(1/2)` applied to the finite basis projections
of `b_t`, hence converge in `L2(m)` to `h_bar`. Dominated convergence
identifies the pointwise series with the same `L2` limit. This proves
the required factorization with both separate norm bounds unchanged.

## Remainder budget and actual-law passage

On each fixed compact annulus, the quadratic norm of `k-h` is jointly
weak-star lower semicontinuous, exactly as in RWC. For sufficiently large
sequence indices, the retained controls are supported on its closed
sublevel set with bound `B`. Closed-set Portmanteau preserves that support
in the limiting random measures. Intersect over integer annuli and then
use monotone convergence: each relaxed limiting control has global
logarithmic square norm at most `B`. The annuli use the same bound, so
no additive loss occurs when exhausting them.

Conditional Jensen, first on each finite annulus, gives

    integral |k_bar-h_bar|^2 dmu_log <= B.

It uses the joint barycenter of the difference; no separation of
correlated `k` and `h` coordinates is assumed. The reconstructed factor
equals `h_bar` as an `m`-equivalence class. Since `m` and `dmu_log` have
the same null sets away from zero, choosing its feature representative
does not change this budget.

Adding `G,h` to the relaxed control history does not change the actual
generator, which depends only on `k`. The compact-control martingale
argument admits bounded tests of this enlarged past just as it admits
past tests of `k`: all original extra coordinates were predictable.
The uniform initial moment and stable increment bounds give path
tightness; compact smooth-test generators are bounded and jointly
continuous in state and `k`. Lebesgue time marginals pay the path's
countably many discontinuities. The limiting predictable multiplier has
the original interval and evenness; the small-jump second-moment bound
excludes hidden Brownian covariance. Transport and symmetric drift pass
as in MRP/RWC. This produces one actual law, without Markov uniqueness.

Finally, conditioning `b_vec` and the residual on `(t,Z_t)` preserves
the vector norm and decreases each annular remainder norm by Jensen.
The increment factor remains deterministic in time and increment, so
the averaged factorization describes the same one-time forward law.
This verifies the stated interface to EAD; it is not a proof of EAD.

## Issues and repairs

The initial version did not spell out input strong measurability, uniform
initial moment, or the absence of an added velocity drift/Brownian part.
Those hypotheses are now explicit in the frozen reviewed version. They
are needed to define the retained controls and obtain the actual-law
subsequence. No further material gap was found.

The determinism of `G_n(t)` is essential. Merely having a deterministic
expected Gram marginal would not give the pathwise marginal identity
used above. A history-dependent original increment factor is therefore
outside this audited theorem. Likewise, replacing localized trace tests
by diagonal values of an `L_infinity` kernel would not justify this proof.
