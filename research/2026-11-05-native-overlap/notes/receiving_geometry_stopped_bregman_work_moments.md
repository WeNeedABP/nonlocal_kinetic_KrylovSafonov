# Conditional restart bounds give exponential moments of stopped native Bregman work

Date: 2026-11-06. Author: `/root/receiving_pressure`.
Abbreviation: NWM.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This strengthens NBG on the same actual NSE approximation after a
fixed normalized-height stop. It does not control an endpoint
Jacobian or identify a rough center Hessian on a path.

## 1. Inputs and the additional fixed stop

Use NBG, `root_native_gaussian_bregman_budget.md`, blob
`4e800bf771666424f65c879bafbe8883890a53a2`, and the original NSE law,
`../../2026-11-04-window/core_native_brownian_center_envelope_law.md`,
blob `15ac751466206b6d6582058b09d1e3eaa28de537`. The finite-mesh gap
is denoted by `R_j>=0`, with its original post-flight base point and
fresh center increment `xi_j~N(0,2h_j I)`.

Fix a finite source-center localization and a number `L<infinity`
before all native limits. In addition to that localization, stop
after the first full mesh step at whose endpoint

    D/alpha>L.                                             (NWM1)

Freeze afterwards. The alive indicator at a step is still predictable.
The full last Gaussian increment is included, even when it causes
this height stop. All quantities below refer to this stopped scheme.

At each alive grid state, `D_j<=L alpha`. The NSE normalization also
gives a uniform maximum range

    M(t')-M(t)<=C_M alpha,       0<=t,t'<=H.                 (NWM2)

Indeed NSE1 gives `M(t)>=i-C alpha` and an upper increase from `M(0)`;
the original normalized anchor and NSE10 give `M(0)<=i+C alpha`.
Thus a restart does not need a new maximum-growth premise at its
random current time. One can equivalently retain (NWM2) as the
explicit restart form of these inherited native bounds.

All constants in this note may depend on L, b, the fixed horizon,
and the fixed localization. None depends on the native index, alpha,
or the refining mesh in the inherited order.

## 2. Uniform conditional expected remaining work

Let `F_j` be the history before the flight and fresh increment at
step j. Conditional on any alive history, restart the exact NBG4
ledger from that state. Its initial height is at most `L alpha`;
its future maximum increment is at most `C_M alpha` by (NWM2).
The original source and Gaussian losses have the same uniform bounds
as before. Discarding positive curvature and Bregman work first gives
the same conditional Bihari estimate for the future expected height.
Reinserting that estimate pays the remaining fractional term.

Consequently there is one finite constant `K_L` such that

    E[sum_(k>=j) 1_alive R_k | F_j]<=K_L                  (NWM3)

for every j, up to an error tending to zero under mesh refinement.
Increase `K_L` once to absorb that error on the chosen sufficiently
fine meshes. The finite-field Taylor error is uniform over starting
grid times, because its tail sum is bounded by the full sum.

The argument is conditional on the actual past and allows arbitrary
predictable choices among active winners. No Markov property of the
selected spatial path or unique feedback rule is assumed. If the
scheme has already stopped, the future sum in (NWM3) is zero.
The same estimate holds for its predictable compensator increments

    r_j=1_alive E[R_j|F_j],                               (NWM4)

where the post-flight slice is already measurable in `F_j`.

## 3. Individual work increments become small in the correct order

Write `D_j^+` for the height after the physical flight but before
the fresh Gaussian step. The one-step flight inequality, the bound
`D_j<=L alpha`, and (NWM2) imply, on sufficiently fine meshes at each
fixed native field,

    D_j^+<=L' alpha                                      (NWM5)

with a fixed finite `L'`. The favorable receiving curvature was only
discarded. The Taylor remainder is made at most alpha first, as
required by the mesh-before-native order.

Let c be this old center and u a post-flight active winner. Then
`|u-c|<=sqrt(L'/b)`. At any center `c+z` with `|z|<=1`, the same
competitor gives

    D_j^+(c+z)<=alpha (sqrt(L')+sqrt(b)|z|)^2.

Every active winner at those centers is therefore in a common fixed
velocity ball, using the fixed localization of c. The convex slice
`phi_j=(G+B|c|^2)/(2B)` has all its subgradients in that ball and
is uniformly Lipschitz there. Thus, with a fixed constant C,

    R_j<=C|xi_j|,       |xi_j|<=1.                         (NWM6)

For arbitrary increments, `G(c+xi)<=M` and the exact Bregman identity
give the independent global upper bound

    R_j<=[D_j^+/(2B)]+(c-u) dot xi_j+|xi_j|^2/2
         <=C(1+|xi_j|^2).                                 (NWM7)

The constants in (NWM6)--(NWM7) are uniform after the stated stopping
and native order. Gaussian tails consequently imply, for each fixed
`delta>0`,

    P(max_alive R_j>delta)->0                            (NWM8)

as the mesh tends to zero. For nonuniform deterministic meshes use
`sum h_j<=H` and
`sup_(0<h<=mesh) h^(-1)exp[-c_delta/h]->0` to sum the tail bounds.

They also give `r_j<=C sqrt(h_j)` for sufficiently small h_j. This
small-increment statement is additional to the bounded total expected
work; a first moment alone would not exclude isolated large increments.

## 4. Ordered products and all finite moments

Set `Y_j=1_alive R_j` and `A_mesh=sum_j Y_j`. Fix `delta>0` and
truncate only for this argument:

    Y_j^delta=min(Y_j,delta),       A_mesh^delta=sum_j Y_j^delta.

The conditional future bound (NWM3) also holds for these smaller
increments. Define the elementary ordered product

    S_p=sum_(j_1<...<j_p) Y_(j_1)^delta ... Y_(j_p)^delta.

Conditioning the final future sum on the history just after step
`j_(p-1)` gives, recursively,

    E S_p<=K_L E S_(p-1)<=K_L^p.                          (NWM9)

The preceding products are measurable at that conditioning time.
This is an ordered-product estimate, not an independence assertion.

Expansion of the p-th power and `0<=Y_j^delta<=delta` give

    E(A_mesh^delta)^p
       <=sum_(k=1)^p k! S(p,k) delta^(p-k) K_L^k,          (NWM10)

where `S(p,k)` is the Stirling number of the second kind. To verify
the coefficient, group monomials by their k distinct indices; the
sum of `p!/(m_1!...m_k!)` over positive multiplicities with sum p
is `k!S(p,k)`. The k=p term is `p!K_L^p`.

The total work laws are tight by their bounded first moments. For
any retained distributional limit A along the SAME selected scheme,
(NWM8) says `A_mesh^delta` has that same limit at every fixed delta.
Lower semicontinuity of nonnegative powers, (NWM10), and then
`delta->0` give

    E A^p<=p! K_L^p,       p=1,2,... .                    (NWM11)

The full prelimit work also has the corresponding uniform finite-
moment bounds in this order. For each fixed p and delta, the global
Gaussian bound (NWM7) and the implication in (NWM6) give
`sum_j ||Y_j 1_(Y_j>delta)||_(Lp)->0`. Minkowski's inequality then
shows `||A_mesh-A_mesh^delta||_(Lp)->0`. Thus the truncation does
not hide rare large work in a moment passage, and one may equivalently
write `limsup_(mesh->0) E A_mesh^p<=p!K_L^p` after decreasing delta.

Finally monotone summation of the exponential series proves

    E exp(q A)<=1/(1-q K_L),       0<=q<1/K_L.             (NWM12)

For example `E exp[A/(2K_L)]<=2`. These estimates pass through the
subsequent native limits after the fixed localization and height stop.
They do not require a continuous-in-time limiting work measure.

## 5. Realized and compensator work retain the same weak measure

There is also a useful identification at the level actually justified
by NBG. From (NWM6)--(NWM7), for fixed small delta,

    sum_j E Y_j^2
       <=delta E sum_jY_j
          +C sum_j E[(1+|xi_j|^4)
                         1_(|xi_j|>delta/C)].

The second term tends to zero by Gaussian tails. Letting the mesh
and then delta tend to zero gives

    sum_j E Y_j^2 ->0.                                    (NWM13)

Thus the martingale difference
`sum_j [Y_j-E(Y_j|F_j)]` tends to zero in L2. The same is true after
multiplication by any fixed bounded continuous test evaluated at the
predictable post-flight base `(t_(j+1),X_j^+,C_j)`.

Consequently the random realized positive work measures and their
random predictable compensator measures have the SAME subsequential
weak limit on each fixed compact. Their common total mass has the
moment bounds (NWM11)--(NWM12). The deterministic expected base-work
measure of NBG is the corresponding expectation; uniform moment
bounds justify retaining that relation under these localized limits.

This does not identify the common measure with a product of ordinary
time occupation and the distributional Hessian of a rough limiting
profile. The exact heat averages and their order remain those of
NBG7--8; no singular path trace is added.

## 6. Scope for the feedback problem

The estimate supplies stronger integrability of the ACTUAL paid work
under a fixed finite-height stop. It can support later controlled
changes of center law or uniform-integrability arguments that truly
use this work measure. The stop can be included in NSE's original
stopped-height estimate; in particular the probability of a height
exit before the other fixed stops is at most `C_b/L` in the inherited
mesh limit.

It does not control the derivative of the spatial endpoint with respect
to an initial or conditioned Gaussian center parameter. Such a
derivative also contains physical-position feedback, which is absent
from the deterministic-kernel BCO argument and is not bounded by
(NWM11) alone. No native overlap conclusion is inferred.
