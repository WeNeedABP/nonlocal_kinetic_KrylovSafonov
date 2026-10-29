# The exact reciprocal entropy threshold for sharp annular mark profiles

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: complete pointwise coefficient diagnostic and subcritical
equivalence extension; independent audit requested.
No singular spacetime occupation or classical counterexample is claimed.

Sources read in full for this continuation:

* REO, `trace_reciprocal_equivalence_occupation.md`,
  `e14dfb936ab8fd0987671d4e1adad8a5cf880479`.
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`.
* SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`.
* ASH, `trace_all_orders_singular_line_hitting.md`,
  `4c695d135f9940f65d825d140fac0874a66daa90`.
* BCS, `trace_bounded_copy_spectrum_uniform_occupation.md`,
  `9787c61555d466c8384379df896b0bb8ee569412`.

The scalar order is `0<sigma<2`. All assertions below keep this order,
the ellipticity constants, and the geometric ratio fixed.

## RMT1. Freeze the state before comparing marks

Fix a reciprocal prestate `r` in a compact positive interval
`K=[r_-,r_+]`, numbers `0<epsilon<a0`, and geometric scales
`M_j=M_0 Q^j`, with `Q>4`. At a given time/phase state let
`theta_j` be any real numbers in `[-1,1]`, and set

    S_j={z:1<M_j|z|<2},
    a(z)=a0+epsilon sum_j theta_j 1_(S_j)(z),
    nu(dz)=|z|^(-1-sigma)dz.

All phases are frozen in this comparison. In particular, when
`theta_j=cos(n_j y+m_j(s)r)`, neither the spatial nor the velocity
frequency is differentiated or translated.

For the exact reciprocal of ASH's even linearized-principal row,
RCG gives

    q(z)=j_r(z) a(psi_r(z)),
    j_r(z)=|1+z/r|^(sigma-1),
    psi_r(z)=r z/(r+z).                                  (RMT1.1)

On sufficiently small fixed marks, uniformly in `r in K`,

    c<=a,q<=C,       |j_r(z)-1|<=C|z|,
    psi_r(z)-z=-z^2/(r+z).                               (RMT1.2)

Choose this small-mark region so that `psi_r(z)/z` stays, for example,
in `[9/10,10/9]`. The slightly enlarged geometric shells are then
disjoint. Omitting finitely many initial shells does not affect any
finiteness assertion below; their off-zero rates are finite.

## RMT2. Four thin boundary strips give an exact square-cost criterion

Write `E_j=S_j triangle psi_r^(-1)(S_j)`. Its four components lie
near `z=+-1/M_j,+-2/M_j`. Their exact displaced endpoints are

    psi_r(z)= c/M_j  iff z= c r/(M_j r-c),
    psi_r(z)=-c/M_j  iff z=-c r/(M_j r+c),     c=1,2.

Thus each boundary displacement has size comparable to `M_j^(-2)`,
uniformly for `r in K`, once `j` is sufficiently large. Throughout
each component, `|z|` is comparable to `M_j^(-1)`. Consequently

    c_K M_j^(sigma-1)<=nu(E_j)<=C_K M_j^(sigma-1).        (RMT2.1)

The four intervals are disjoint within one shell, and the `E_j` are
disjoint between shells. The profile difference

    d(z)=a(psi_r(z))-a(z)

therefore obeys the exact identity

    int |d(z)|^2 nu(dz)
       =epsilon^2 sum_j theta_j^2 nu(E_j),               (RMT2.2)

on the retained small-shell union. No cancellation between different
coefficients is possible there.

The true row difference is

    q-a=j_r d+(j_r-1)a.                                 (RMT2.3)

The second term belongs to `L2(nu)` on small marks, because
`int_0^delta z^(1-sigma)dz` is finite. Multiplication by `j_r` is a
bounded invertible operation on that region. Hence the following is
an EXACT finiteness criterion at the frozen state:

    int_(|z|<delta) |q-a|^2 nu(dz)<infinity
       iff sum_j theta_j^2 M_j^(sigma-1)<infinity.        (RMT2.4)

This argument also proves divergence when the displayed series
diverges: a square-integrable Jacobian background cannot cancel a
non-square-integrable profile difference. If a quantitative upper
bound is needed, it is

    int_(|z|<delta) |q-a|^2 nu
       <=C+C epsilon^2 sum_j theta_j^2 M_j^(sigma-1).

Since both rows lie in one fixed positive compact interval on these
marks, each of the following integrands is comparable to `|q-a|^2`:

    (sqrt(q)-sqrt(a))^2,
    q log(q/a)-q+a,
    a log(a/q)-a+q.                                    (RMT2.5)

Thus RMT2.4 is also the exact small-mark Hellinger and two-way relative
entropy finiteness criterion. The off-zero entropies are finite,
uniformly in the frozen phases, by REO2's same reciprocal-pole and
Cauchy-tail calculation; no smoothness of the mark profile enters
that off-zero calculation.

In contrast, the absolute first-moment difference is always finite:

    int_(|z|<delta) |z||d(z)|nu(dz)
       <=C epsilon sum_j |theta_j| M_j^(sigma-2)<infinity. (RMT2.6)

The Jacobian contribution has the same integrable `z^2` radial bound
as before. The exact symmetric-truncation drift can therefore still
be identified by `int_(|z|<=1) z(q-a)nu` for every `sigma<2`, even
when the entropy criterion fails.

## RMT3. The sharp order threshold, with the actual-law qualification

For `0<sigma<1`, the series in RMT2.4 is uniformly finite for EVERY
choice of phases, because it is bounded by a decreasing geometric
series. Both entropy rates have a deterministic state-uniform bound.

At `sigma=1`, its exact condition is `sum_j theta_j^2<infinity`.
At `1<sigma<2`, it is the stricter weighted square condition in
RMT2.4. In particular, at either order `sigma>=1`, infinitely many
indices with `|theta_j|>=c0>0` force divergence. The scalar Jacobian
is identically one at `sigma=1`, so even that harmless background is
absent there.

For the usual cosine phases with distinct integer spatial frequencies
`n_j=N0 B^j`, divergence holds at Lebesgue-almost every phase state.
Here is the precise elementary statement. For every fixed `(s,r)`,

    (1/N) sum_(j<=N) cos(n_j y+m_j(s)r)^2 ->1/2

for almost every real `y`. Indeed, subtracting `1/2` produces
one-half the average of the distinct orthogonal cosines
`cos(2n_j y+2m_j(s)r)` on `[0,2pi]`. The squared L2 norm is `O(1/N)`.
Along `N=k^2` Chebyshev and Borel--Cantelli give convergence; between
consecutive squares, boundedness gives an error `O(1/k)`. Periodic
extension proves the real-line statement. Fubini then gives the
almost-everywhere result in `(s,y,r)` for measurable clocks `m_j`.
In particular the unweighted square series diverges there, and so
does the weighted one at `sigma>=1`.

THIS IS A COEFFICIENT-STATE STATEMENT. The actual kinetic phase law
need not have a Lebesgue density. Nothing here establishes that its
occupation gives positive mass to the states where this rate is
infinite. Even pathwise divergence of a likelihood criterion, if
separately established, would not prove singular spatial occupation.
RMT2--3 identify a missing sufficient comparison gate, not a target
counterexample or a necessary obstruction to all other comparisons.

## RMT4. Raw shells below order one still have the REO occupation bridge

For `sigma<1`, REO3--7 apply also to these indicator-shell target
rows, for any existing actual original law in the live cone. The
only changes in the likelihood proof should be stated explicitly.
The small-mark ratio need NOT tend uniformly to one: on the mismatch
strips its difference from one can remain of order epsilon. It is,
however, uniformly bounded above and away from zero, and

    int_(small) |q-a|^2 nu<=C.

It follows that `log(a/q)` has a uniform square integral under the
old intensity and that its logarithmic correction is integrable.
For the clamped likelihood take `N` larger than the uniform small-
mark ratio bound. Then ALL sufficiently small marks are unchanged
by clamping, exactly as needed in REO3. Entropy uniform integrability,
strict positivity, and the cancellation of the absolutely integrable
drift RMT2.6 prove true path-law equivalence on finite clock horizons.

The raw target still satisfies BCS: at each mark its spatial Fourier
measure has total variation at most epsilon and frequencies
`+-N0 B^j`. The target actual law and its BCS occupation estimate
therefore remain available. Equivalence and the bounded positive
clock swap give original stopped spacetime occupation AC, and coarea
gives AC stopped hitting laws for almost every spatial level, with
the same strict-crossing convention as REO7.

This assertion permits arbitrary measurable clocks whenever the
original actual law already exists. It does not enlarge ASH's
separately proved global state-law existence scope. For its countable
reset clocks, the existing construction does extend to raw profiles:
finite annular integrals are continuous in the nonexceptional phase
variables by dominated convergence, and the small-shell C2 generator
tail is still bounded by `C sum M_j^(sigma-2)`. The lower-order RCG
receiving-value comparison also needs no mark derivatives. Thus the
prescribed exceptional focal traces remain available while the
almost-every-level occupation conclusion is retained below order one.

## RMT5. A graded smooth-edge threshold

The distinction is uniform mark regularity, not whether every
individual profile happens to be smooth. The exact threshold can be
quantified with a concrete family of rounded annuli.

Fix a nonnegative even `C_c^infinity((-1,1))` function `varphi`, of
integral one, positive on `[-1/2,1/2]`. For `0<eta<=1/10`, convolve
`1_[1,2]` with `varphi_eta` on the positive line and extend evenly.
Call the resulting profile `rho_eta`. It is between zero and one,
equals one on `[1+eta,2-eta]` and its negative reflection, and is
supported in the corresponding `eta`-enlarged annulus. Set

    a(z)=a0+epsilon sum_j theta_j rho_(eta_j)(M_j z).

The shells remain disjoint. Near any one edge use `u=M_j z` and
`h=M_j^(-1)`. Uniformly in `r in K` and in the fixed edge neighborhood,

    |u-M_j psi_r(u/M_j)| is comparable to h.

Its sign is constant on each such neighborhood. The elementary
rounded-step translation estimate is

    int |rho_eta(M_j psi_r(z))-rho_eta(M_j z)|^2 nu(dz)
       is comparable to M_j^(sigma-2)/max(eta,M_j^(-1)). (RMT5.1)

To verify it, the dimensionless mark weight is comparable to `M_j^sigma`
on the edge neighborhood. If `h<=c eta`, the difference is at most
`C h/eta` on a set of length `C eta`. On a smaller central part of
one transition, positivity of varphi gives derivative at least
`c/eta`, and hence a difference at least `c h/eta` on length `c eta`.
This gives an unweighted dimensionless square integral comparable
to `h^2/eta`. If `h>=C eta`, the displaced step plateaus differ by
one on length comparable to h, and the whole support of the
difference has length at most `C h`. This gives a cost comparable
to h. The intermediate ratios `c<=h/eta<=C` have the same bounds
by the preceding monotonicity comparison with a fixed smaller
translation: the actual translation is bounded above and below by
positive multiples of h throughout that edge, and each edge profile
is monotone. Summing the four edges gives RMT5.1. All constants are
uniform in eta, j and r.

As in RMT2, the profile differences for different shells have disjoint
support. Adding the square-integrable Jacobian background does not
change finiteness. Thus the exact small-mark entropy criterion is

    sum_j theta_j^2
          M_j^(sigma-2)/max(eta_j,M_j^(-1))<infinity.     (RMT5.2)

For `eta_j=c M_j^(-a)`, with fixed `0<c<=1/10`, `a>=0`, its shell
weight is comparable to

    M_j^(sigma-2+min(a,1)).                             (RMT5.3)

Consequently a uniform finite rate follows when this exponent is
negative. For phases with a positive density of nonvanishing squares,
it fails when the exponent is nonnegative. In particular, for
`1<sigma<2` the transition occurs at `a=2-sigma`, strictly before
the raw-boundary scale `a=1`. At `sigma=1`, the logarithmic refinement
`eta_j=M_j^(-1)j^p` (modified in finitely many initial shells to lie
below `1/10`) gives shell weights comparable to `j^(-p)` when `p>=0`.
For the almost-everywhere cosine phases in RMT3 the series converges
exactly when `p>1`; divergence for `p<=1` follows by summation by parts
from their positive limiting square average. For `p<0` the raw regime
applies and its shell weights stay comparable to one.

The first-moment difference remains bounded by
`C sum_j M_j^(sigma-2)` uniformly over ALL these smoothing thicknesses.
Indeed the dimensionless L1 translation norm of a monotone bounded
step is at most C h, independently of its edge thickness; multiply
by the extra mark factor `M_j^(-1)` and the intensity `M_j^sigma`.

## RMT6. What the sharper profiles preserve and what they do not pay

The SEC/ASH focal endpoint mechanism can use the rounded profiles
with constants uniform over eta_j: every profile contains the same
fixed middle subannulus, so its one-band symbol and negative cosine
bias have a common positive lower bound. The reference stable part
and finite proposal rate give a uniform Doeblin constant. The
one-band operator on `C_b^k` has a uniform bound depending on annular
mass and phase derivatives; it does NOT differentiate the mark
profile. Uniform differentiated bounded-perturbation estimates on
the fixed L-cycle horizon therefore give the same C_L. Coarse/fine
shell errors depend only on their outer supports and on `0<=rho<=1`.
One fixed sufficiently large Q pays them all. A common negative
conditional bias, even if the individual invariant means differ
with j, is enough for SEC's martingale digit-average carrier proof.

Likewise, BCS still applies to the target row, the original C2
generator tail still vanishes, and RCG's order-sigma/2 test remainder
still tends to zero on each focal window. Thus these positive inputs
do not alone restore the REO likelihood bridge when RMT5.2 diverges.
Each profile can be C-infinity while the required uniform comparison
over the infinite family fails.

The remaining perturbation does have finite first mark variation,
but that fact is insufficient for any conclusion asserted here.
Finite-shell or finite-activity changes preserve absolute continuity
of target occupation; taking infinitely many such changes would need
a uniform occupation-integrability estimate. RMT2.6 supplies no such
estimate. Nor is a theorem that an arbitrary finite-first-variation
perturbation preserves this rough target's occupation being invoked.

The next exact obligation is therefore one of the following: prove
an occupation comparison using this weaker first-variation structure,
or construct an actual positive-measure set of singular line traces
despite the target's BCS occupation bound. An entropy-series failure
by itself accomplishes neither. In particular, this note does not
produce opposite immutable spatial tags, original O(alpha) jump
energy, or a classical sharp family at fixed parameters.
