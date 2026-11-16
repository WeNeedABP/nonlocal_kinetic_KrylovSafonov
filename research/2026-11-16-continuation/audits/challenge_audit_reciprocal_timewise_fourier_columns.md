# Independent audit of reciprocal timewise Fourier columns

Date: 2026-11-16 UTC. Reviewer: `/root/target_challenge`.

**Candidate:** RFC26 version 1,
`../notes/fourier_reciprocal_frequency_columns_for_timewise_measure_rows.md`,
Git blob `5d6b0db80435203876afb7475a595f3931a4049e`.

**Review provenance:** separate-worker reconstruction of the complete
candidate. I did not derive its reciprocal chart or common-column argument.
The parent supplied the candidate and a brief list of delicate interfaces;
this was not a blinded review. I read CFR and its prior independent audit,
FMP and its current independent audit, and reconstructed the new geometric,
probabilistic-weight and exponent calculations below. No numerical test or
formal proof assistant was used for this audit.

**Verdict:** NO_GAP_FOUND in the stated small-contrast, explicit
Fourier-measure class, with the recorded FMP and inherited full-clock
dependencies. This is a mathematical written audit, not formal verification.
It does not identify general measurable rows with the representation class.

## 1. Exact scope and dependency boundary

The original coefficient is

    q(r,x,v,w)=a0+epsilon Re integral b(r,w,xi,zeta)
                      exp(i[xi.x+zeta.v]) Gamma_(r,w)(d xi,d zeta),

where the explicitly supplied Borel Fourier kernel has mass at most one,
the complex multiplier has modulus at most one, and both are even in the
physical mark. Arbitrary physical-time and mark dependence of these data
are included. Full stable tails, infinite perturbation activity, unbounded
frequency support, and absence of frequency moments remain included.
The transport is the literal global `X'=V`.

For each `0<delta<1/(1+sigma)`, a structural smallness threshold gives
the actual spatial Fourier block bound `C M N^(-delta)` in L1 and
`C M^2 N^(-delta)` in L2, integrated over a positive time strip.
It gives an almost-every-time spatial density and the stated mixed norms,
but no full-phase density, colored lower bound, arbitrary-contrast density,
or unrestricted classical Holder theorem.

Actual-law existence, uniqueness and the full positive-word expansion are
FMP inputs, not consequences of the reciprocal chart. I read FMP v1
`f61c863c3375a4b1fafcf8c65dceda872340ddc6` and the parent's separate audit
`root_audit_fourier_measure_full_activity_martingale_problem.md`.
The new column argument uses exactly its bounded actual characteristic
function, original-law word expansion and cutoff convergence. It inserts
no state regularity premise beyond the explicit representation. The prior
full-clock domination is reused through CFR rather than claimed as newly
proved by this audit.

## 2. Physical-time word and reciprocal geometry

After physical times `t>r1>...>rj`, direct iteration of the transport
frequency and signed interaction shifts gives

    eta(r)=t k+Z_j-r(k+S_j),
    S_j=sum_(i<=j)e_i xi_i,
    Z_j=sum_(i<=j)e_i(zeta_i+r_i xi_i).

In particular, no differentiation of a time-dependent Fourier label is
used. At the current recorded time `r_prev`, with
`A=Z-r_prev S`, the reciprocal coordinates `u_i=1/k_i` give

    H_i=k_i(1+u_i S_i),
    eta_i=k_i(t-r_prev+u_i A_i).

On a fixed sign box `N_i<=s_i k_i<2N_i`, multiply the parenthetical
affine functions by the positive number `N_i` to get `F_i,E_i`.
Their components are affine in the SAME joint input `(u,t)`. The actual
components are obtained by multiplication by `k_i/N_i`, whose absolute
value lies in `[1,2)`. Consequently

    |E|<=|eta|<=2|E|,  |F|<=|H|<=2|F|,
    |E|+|F|^(1/(1+sigma))<=R
          <=2[|E|+|F|^(1/(1+sigma))].

Signs cause no problem because these are Euclidean norm inequalities.
No ratio between the different `N_i` is bounded or needed. In particular,
very small individual coordinates remain legitimate chart coordinates.

The absolute inverse Jacobian is exactly

    dk=(product_i |u_i|^(-2))du,

between `product N_i^2` and `4^d product N_i^2`. A chart is fixed for
the complete word. This comparison is paid once in the final integration;
it does not incorrectly change the uniform reference posterior after
every transition. The coordinate hyperplanes have zero integration volume.

## 3. The initial physical-time reference

At the first interaction the incoming velocity frequency is zero and
the spatial frequency is `k`. Since `N0=max N_i`, the first clock scale
is within structural factors of `R0=N0^(1/(1+sigma))`.
The full-clock comparison therefore allows the fixed reference
`Q_(R0/2)` throughout the box.

For a terminal-time cell `[a,b]` of width `ell<=R0^(-sigma)`, let the
reference waiting output be `z` and record the physical time `r=b-z`.
At a true input time `t`, the true wait `s=t-r` satisfies

    z=s+b-t,  0<=b-t<=ell.

The change of wait to physical time has unit absolute Jacobian. The mark
factor of `Q_(R0/2)` stays identical, while its exponential density ratio
is at most

    exp[kappa (R0/2)^sigma ell]<=exp(kappa 2^(-sigma)).

Thus the common physical-time reference has a structural domination
constant independent of the box, time strip or Fourier labels. Restricting
to `r>0` and `t>r` performs the true horizon retention.

Once `r,w` are recorded, `Gamma_(r,w)`, the sign and any missing-mass
killing are output-only. They cannot reweight the remaining latent input.
Conditioning the initial uniform input on survival leaves a uniform law
on `Omega0 intersect {t>r}`, a convex set. For its surviving fraction p,
the unnormalized contribution to an inverse-volume moment is

    p(p V0)^(-beta)=p^(1-beta)V0^(-beta)<=V0^(-beta).

This confirms RFC15. A zero-volume slice contributes zero. Conditioning
without its survival mass would give a different and invalid calculation;
the candidate retains the mass correctly.

## 4. Subsequent cells, likelihood and volume

I checked the affine-radius partition in CFR Sections 2--3. The scalar
affine marginal is either constant or log-concave under uniform convex
volume; its absolute-value small-ball and tail estimates are stated and
proved without a symmetry assumption. Dyadic coordinate-radius shells
split by the first violated halfspace into at most `4d` convex children.
The resulting `sum p_C^(1-beta)<=C_beta` is uniform over thin, displaced
parent sets and arbitrary affine coefficients.

The new reciprocal expressions have exactly the required affine form in
latent dimension `d+1`. On a child, the radius comparison in Section 2
enlarges the old clock ratio by at most another structural factor two.
The specified `D=C0[8 A_(d,sigma)]^2` is therefore sufficient.

After the first physical time is recorded, later references sample a wait
from a cell-constant `Q`, set `r_new=r_prev-s`, and retain `r_new>0`.
This restriction is output-only. All latent terminal times already exceed
`r_prev`, so there is no omitted second terminal-time restriction. Routing
through `Gamma_(r_new,w)` is again output-only. The reference input stays
uniform on the recorded convex child.

For the joint input/history likelihood, each retained true clock has mass
at most one and likelihood at most `D_*`. Conditional on the FULL prior
input and history this yields `E l^p<=D_*^(p-1)`. The deterministic cell
label is shared by the two measures and adds no ratio. Induction gives
`E L_j^p<=D_*^((p-1)j)`.

Independently, the first surviving slice costs at most `V0^(-beta)`;
each later partition multiplies that potential by at most `C_beta`.
These estimates live on the same joint reference space, as required for
Holder's inequality. The actual posterior is not asserted to be uniform.

The zero-radius exceptional set is harmless: `H=0` fixes every reciprocal
coordinate at most at a single value, and cannot occupy positive joint
volume. Convex cells of positive ambient volume cannot lie wholly in it.

## 5. Long interval and the history-uniform integral

For a free interval of length `l>=h/(K+1)` inside `[0,2h]`, norm
equivalence for the affine function `B-r A` gives

    integral_I |B-r A|^sigma dr
       >=c_(sigma,h) l^(1+sigma)(|A|^sigma+|B|^sigma).

One direct check first controls `|A|` and `|B-r_mid A|` by rescaling to
a fixed unit interval, then uses `|r_mid|<=2h` to recover `|B|`.
The stated power `(K+1)^(-(1+sigma))` follows. Applying this with
`A=k+S_j`, `B=t k+Z_j` gives RFC19--20.

The reserve damping is extracted while the long-interval condition is
still present. Only afterward is that condition dropped and the older
suffix summed by the exact clock row bound. This retains the true j-step
prefix distribution and the total order factor `c^(-K)`.

For fixed recorded centers and `p'>1`, the inverse Jacobian bound is

    du<=product_i N_i^(-2) dk.

At every k in the chart, projection along k gives

    integral_h^(2h) exp(-p'b_K|t k+Z|^sigma)dt
        <=C b_K^(-1/sigma)/|k|
        <=C b_K^(-1/sigma)/N0.

The translated frequency exponential integrates over the whole space to
`C b_K^(-d/sigma)`. Their product is precisely

    integral_(Omega0) F^p' du dt
       <=A_K/[N0 product_i N_i^2],
    A_K<=C(K+1)^((d+1)(1+sigma)/sigma).

This estimate is uniform in both recorded centers, including extreme
frequencies and arbitrarily late routing. No angular alignment is assumed.

Given an alive cell, divide that integral by its volume and also use
`F<=1`. The elementary inequality `min(1,z)<=z^beta`, followed by the
volume potential and likelihood Holder estimate, yields RFC22 with
`theta=beta/p'`. All powers and the placement of `p'` agree.

## 6. Initial partition cost and all tiny coordinates

Restoring `V0=2^(-d)ell product N_i^(-1)` and the outer Jacobian gives

    (product N_i^2) V0^(1-theta) product N_i^(-2theta)
       =C_d ell^(1-theta) product N_i^(1-theta).

There are at most a structural multiple of `h/ell` terminal-time cells.
The resulting factor is `N0^(-theta)ell^(-theta)`, which for large N0
equals, up to strip-dependent constants,
`N0^(-theta/(1+sigma))`. This is the genuine first-record cost. It is
not lost by treating the graph `y=t k` as full ambient volume.

For the unrecorded branch `j=0`, the retained baseline exponential gives
`C_h product N_i exp(-b_K N0^sigma)`. Its ratio to the claimed box bound
is at most
`C_h N0^(d theta+theta/(1+sigma)) exp(-b_K N0^sigma)`, absorbed by a
fixed polynomial in K. This includes K=0 and does not require a first
record to exist on every word.

On an annulus, `N0` lies between `N/(2sqrt(d))` and `2N`, hence has only
a structural number of dyadic possibilities. For each such maximum scale,

    sum_(n_1,...,n_d<=m) product 2^((1-theta)n_i)
       =2^((1-theta)md)/(1-2^(-(1-theta)))^d.

The sum extends to minus infinity in every coordinate. It is finite
because `theta<1`. Allowing all indices below m rather than requiring
one to equal m merely overestimates a positive sum. Sign choices cost a
fixed `2^d`. The final exponent is exactly

    d-[d+1/(1+sigma)]theta.

Neither a coordinate cutoff at one nor a hidden logarithmic factor is used.

## 7. Summation, actual density and remaining scope

The proposed choice

    theta=(d+delta)/(d+1/(1+sigma)),
    beta=(1+theta)/2,  p'=beta/theta

satisfies `0<theta<beta<1`, `p'>1` and yields exponent `-delta`.
The geometric smallness condition absorbs the polynomial order factor.
The reference constants are independent of h; the long-interval constants
are allowed in the final strip-dependent prefactor. Thus the contrast
threshold can be selected independently of the strip.

FMP gives the actual full-law word expansion, or alternatively its cutoff
convergence permits Fatou on each finite annulus. Both preserve the
original timewise row. Total-variation contraction gives `|Phi|<=M`,
so the L2 block conclusion follows directly from the L1 conclusion.

For `A_N(t)=integral_annulus |Phi|`, interpolation between its L1 bound
`CM N^(-delta)` and trivial Linfinity bound `CM N^d` gives
`||A_N||_q<=CM N^(d-(d+delta)/q)`. Weighted dyadic summation is exactly
convergent when `alpha<(d+delta)/q-d`; the allowed q range makes a
nonnegative alpha possible. Fourier inversion identifies the continuous
spatial density almost everywhere in time. The L2 block sum independently
gives `L_t^2 H_x^u` for `2u<delta`, including u=0. Low frequencies are
controlled by `|Phi|<=M` and have finite volume.

The arbitrary-measurable-set occupation bound for positive data is then
ordinary spacetime Cauchy--Schwarz against this actual spatial density.
It supplies an upper bound only. No uniform pointwise-time density,
two-color overlap, or target Holder estimate follows from it alone.

No correction to RFC26 v1 is requested by this audit. Its advance is the
common-column extension to arbitrary timewise Fourier routing within the
explicit representation class, at small contrast. The unrestricted fixed-
contrast repository target remains a separate unresolved problem.

## Exact inherited sources read

- CFR v1: `research/2026-11-15-continuation/notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md`,
  blob `2e3a9f0d9fbad985aba2f755fc876d95b40967ec`.
- Prior CFR independent audit:
  `research/2026-11-15-continuation/audits/lag_audit_common_convex_frequency_time_column_estimate.md`,
  blob `d364de737e1cfd4dc1c6dacb68d2d269c0e047d7`.
- FMP v1: `../notes/fourier_measure_full_activity_martingale_problem.md`,
  blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`.
- Current FMP audit:
  `root_audit_fourier_measure_full_activity_martingale_problem.md`,
  blob `0b02deaf61f031ad5797c7af79dff6864a9435e5`.

These dependencies have their own exact-source receipts and review scopes;
this audit does not upgrade a cited audit into formal verification.
