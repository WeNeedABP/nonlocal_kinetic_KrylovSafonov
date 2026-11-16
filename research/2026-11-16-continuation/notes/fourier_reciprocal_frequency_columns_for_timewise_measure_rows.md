# Reciprocal-frequency columns for arbitrary timewise Fourier-measure rows

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **RFC26**, version 1.
Status: complete candidate actual spatial-column theorem in a proper
Fourier-measure class; independent audit requested. Infinite physical
activity uses the separately written FMP theorem. No unrestricted target
resolution is claimed.

This is a new reconstruction. The preceding window's navigation mentions
an RFC review but its source and audit were not present in the complete
starting tree at `b0d16ae6ae33f19ac9055f157c6c709c1ce55ebc`. The intermediate
one-dimensional lifted proof is preserved as F1C; the coordinatewise
reciprocal chart below supplies the missing all-dimensional geometry.

## 1. The actual-law theorem and its extra premise

Let `d>=1`, `0<sigma<2`, and normalize the COMPLETE isotropic stable measure
by `integral [1-cos(eta.w)]nu_sigma(dw)=|eta|^sigma`. The global transport is
`X'=V` on `R_x^d times R_v^d`. Take explicit Borel data

    Gamma_(r,w): subprobability kernel on R_xi^d times R_zeta^d,
    b(r,w,xi,zeta): complex, |b|<=1,

both even in the physical mark `w`. For `a0>epsilon>=0`, define

    q(r,x,v,w)=a0+epsilon Re integral b(r,w,xi,zeta)
                     exp(i[xi.x+zeta.v]) Gamma_(r,w)(d xi,d zeta).    (RFC1)

The Fourier kernel and multiplier may depend arbitrarily on physical time
and mark. There is no common frequency support, finite-library, fixed
time-envelope, moment, state-Lipschitz or finite physical-activity premise.
All physical marks retain the complete stable baseline and
`a0-epsilon<=q<=a0+epsilon`. The explicit uniformly bounded Fourier measure
representation remains a substantive extra hypothesis.

**Theorem.** For each `0<delta<1/(1+sigma)` there is a threshold
`epsilon_*=epsilon_*(d,sigma,a0,delta)>0` such that, if
`epsilon/a0<=epsilon_*`, the unique actual law of RFC1, started from any
finite signed phase measure of total variation at most `M`, satisfies on
every positive strip `h<t<2h`,

    integral_h^(2h) integral_(N<=|k|<2N)|Phi(t;k)| dk dt
                                       <=C M N^(-delta),
    integral_h^(2h) integral_(N<=|k|<2N)|Phi(t;k)|^2 dk dt
                                       <=C M^2 N^(-delta),          (RFC2)

for all `N>=1`. Here `Phi(t;k)=integral exp(i k.x)mu_t(dx,dv)` is the
ACTUAL spatial characteristic function. Constants depend on the indicated
structural tuple, contrast bound and positive strip, but not on the Fourier
kernel, its variation in time/mark, any frequency moment, physical activity,
or initial phase moments.

Its actual spatial law has an a.e.-time density with

    integral_h^(2h)||rho(t)||_(H_x^u)^2dt<=C_u M^2, 0<=u<delta/2,
    ||rho||_(L_t^q C_b^alpha)<=C_(q,alpha)M,
    1<=q<1+delta/d,
    0<=alpha<(d+delta)/q-d.                                  (RFC3)

In particular `delta=1/4` is legal for every `0<sigma<2`, at its structural
threshold. Positive data give an arbitrary-measurable-set spacetime upper
occupation bound `integral mu_t^X(E_t)dt<=CM|E|^(1/2)`.

FMP supplies the actual full-activity law and its exact positive-word
expansion. If physical perturbation activity is finite, the proposal/Dyson
construction of FMR supplies both directly, independently of FMP. These
existence interfaces are separate from the common-column proof below.

## 2. Exact physical-time frequency words and the full clock

Record ordered physical interaction times `t=r0>r1>...>rK>0`, signed
frequency labels `(e_i,xi_i,zeta_i)`, and prefix sums

    S_j=sum_(i<=j)e_i xi_i,
    Z_j=sum_(i<=j)e_i(zeta_i+r_i xi_i),
    H_j=k+S_j.

On an older free physical interval the exact outgoing velocity frequency is

    eta_j(r;t,k)=t k+Z_j-r(k+S_j).                           (RFC4)

This is PTF5/FMR4, obtained by direct substitution at each interaction. It
retains the real physical time of every label. No time derivative of a
frequency or of the row is taken.

Choose `epsilon<c<a0` and reserve `d0=a0-c`. The true positive clock for
incoming velocity frequency `y` and spatial frequency `H` is

    K_(y,H)(ds,dw)=c[1-cos((y+sH).w)]
          exp[-c integral_0^s |y+uH|^sigma du] ds nu_sigma(dw).        (RFC5)

It is a probability unless both frequencies vanish, in which case the
zero transition is killed. Its finite-horizon restriction is a subprobability.
The audited HTI/CFR full-mark bound gives

    K_(y,H)<=C0 Q_R,  R=|y|+|H|^(1/(1+sigma)),
    Q_R(ds,dw)=(kappa/Z_sigma) exp(-kappa R^sigma s)
                         min(R^2|w|^2,1) ds nu_sigma(dw),
    Q_r>=(r/R)^2 Q_R,  0<r<=R.                              (RFC6)

Each `Q_R` is a probability on the complete waiting-time and physical-mark
space. The constants depend only on `d,sigma,c`.

At a recorded new physical time `r` and mark `w`, choose the label from
`Gamma_(r,w)` and an independent fair sign. Missing subprobability mass kills
the word. Discarding the complex coefficient `b`, of modulus at most one,
gives this positive routing exactly. The total positive outgoing symbol is
at most `|eta|^sigma`. The actual expansion therefore has majorants

    |Phi(t;k)|<=M sum_(K>=0)epsilon^K W_K(t,k),
    W_K(t,k)<=a0^(-K).                                      (RFC7)

This bound and its full-activity identification are FMP10--13; in finite
activity they are the direct FMR/PTF expansion.

## 3. Coordinatewise reciprocal charts and their exact Jacobians

Fix signs `s_i in {-1,+1}` and positive dyadic sizes `N_i=2^(n_i)`, with
`n_i in Z`. Let

    B_Nvec={k: N_i<=s_i k_i<2N_i for i=1,...,d},
    N0=max_i N_i.

On this box introduce the reciprocal coordinates

    u_i=1/k_i.

Their domain `U_Nvec` is a product of sign-fixed intervals; its volume is
`2^(-d) product_i N_i^(-1)`. The exact Jacobian is

    dk=J(u)du,  J(u)=product_i |u_i|^(-2),
    product_i N_i^2<=J(u)<=4^d product_i N_i^2.              (RFC8)

No coordinate is zero on a chart. The excluded coordinate hyperplanes have
zero Lebesgue measure in frequency space, so they do not affect any Fourier
block integral. Arbitrarily small nonzero coordinates are INCLUDED by the
dyadic sizes `N_i downarrow 0`; the summation of those charts is paid in
Section 8.

The chart is fixed throughout each history. It is never changed after an
interaction. After a recorded physical time `r_prev` and prefix `S,Z`, put
`A=Z-r_prev S`. The incoming frequencies are

    H_i=k_i+S_i=k_i[1+u_i S_i],
    eta_i=(t-r_prev)k_i+A_i=k_i[(t-r_prev)+u_i A_i].          (RFC9)

Define affine functions of the JOINT latent input `(u,t)` by

    F_i(u,t)=N_i[1+u_i S_i],
    E_i(u,t)=N_i[(t-r_prev)+u_i A_i],
    R_tilde=|E|+|F|^(1/(1+sigma)).                          (RFC10)

Since `1<=|k_i|/N_i<=2` independently in every coordinate,

    |E|<=|eta|<=2|E|,  |F|<=|H|<=2|F|,
    R_tilde<=R<=2 R_tilde.                                 (RFC11)

These comparisons are valid for both signs and all relative coordinate
sizes. This is the all-dimensional replacement for the invalid ambient
volume argument on the curved lift `y=t k`.

## 4. The first common physical-time reference

Set

    L0=N0^[-sigma/(1+sigma)],  R0=N0^[1/(1+sigma)].

Partition `[h,2h]` into equal intervals `I=[a,b]` of width `ell` satisfying

    (1/2)min(h,L0)<=ell<=min(h,L0).

On each product domain

    Omega0=U_Nvec times I,
    V0=|Omega0|=2^(-d) ell product_i N_i^(-1),               (RFC12)

start the reference input uniformly in `(u,t)`. Original integration in
`(k,t)` is bounded above by `4^d product_i N_i^2` times integration in
`(u,t)`, by RFC8. This outer Jacobian comparison is used once; it is not
inserted into the reference posterior.

The first clock has `y=0,H=k`. Since `N0<=|k|<=2sqrt(d)N0`, its effective
radius is within a structural factor of R0. RFC6 therefore dominates its
waiting/physical-mark law by `D0 Q_(R0/2)`.

To record one common PHYSICAL time, sample `(z,w)` with `Q_(R0/2)` and put
`r=b-z`. On the true first-clock support, `s=t-r>=0` and

    z=s+(b-t), 0<=b-t<=ell<=L0.

The mark factor is unchanged, and the exponential waiting density gives

    Q_(R0/2)(ds,dw)
               <=exp(kappa 2^(-sigma)) Q_(R0/2)(dz,dw).     (RFC13)

Thus the true first physical-time/mark kernel is dominated by a common
probability reference with structural constant `D1`. Retain `r>0` and
`t>r`; route the frequency with `Gamma_(r,w)` and the sign. All routing is
recorded-output data. Conditional on a surviving output, the reference
input is uniform on the convex domain

    Omega1=Omega0 intersect {t>r}.                          (RFC14)

For any `0<beta<1`, its volume V1 satisfies

    E_Q[1_alive V1^(-beta)]<=V0^(-beta).                    (RFC15)

Indeed a slice of relative volume p contributes `p(pV0)^(-beta)`, not a
renormalized inverse survival probability. Zero-volume slices contribute
zero. The first recorded time costs the finite partition by I; its entire
cost will be included in Section 7.

## 5. Convex posterior geometry at every later interaction

Suppose the current reference input is uniform on a recorded convex subset
Omega of Omega0. The components in RFC10 are affine on this same space.
Apply the proved CFR affine-radius partition to R_tilde. It yields countably
many convex cells C, each with comparable R_tilde, and for every `0<beta<1`,

    sum_C (|C|/|Omega|)^(1-beta)<=C_beta<infinity.            (RFC16)

The constant is uniform over Omega, the affine coefficients, coordinate
sizes, and history. Briefly, the coordinate maximum radius has a scalar
affine small-ball bound and exponential tail under uniform convex volume.
Its dyadic sublevel shells split into at most 4d convex first-violated
half-space cells. Summing their `(1-beta)` powers gives RFC16. This is the
exact CFR Sections 2--3 lemma; latent dimension is `d+1` here, as there.

On a level-m cell the CFR construction gives
`r_m<=R_tilde<=2A_(d,sigma)r_m`. By RFC11,
`r_m<=R<=4A_(d,sigma)r_m`. Choose the constant reference `Q_(r_m/2)`.
RFC6 gives a structural clock domination constant

    D=C0[8A_(d,sigma)]^2,                                   (RFC17)

uniform over the cell. The current physical time `r_prev` is recorded;
sample `(s,w)`, record `r_new=r_prev-s`, retain `r_new>0`, route with
`Gamma_(r_new,w)`, and choose the sign. These are all output-only operations.
Every latent terminal time already exceeds `r_prev`, so no new t-dependent
horizon restriction occurs. The input posterior remains uniform on C.

The vanishing-radius exceptional set has zero ambient volume: the vector
H cannot vanish identically on a positive-volume reciprocal box subset.
If needed, define zero-clock histories as dead; this does not alter any
integral.

Let Vj be the alive cell volume after j interactions and Lj the likelihood
of the true positive prefix relative to this joint input/history reference.
With `D_*=max(D,D1,1)`, induction gives

    E_Q[1_alive Vj^(-beta)]<=C_beta^(j-1)V0^(-beta), j>=1,
    E_Q Lj^p<=D_*^[(p-1)j], p>1.                           (RFC18)

The volume calculation is RFC15 followed by RFC16. Each true retained
transition has mass at most one and likelihood at most D_*; this gives the
p-th likelihood bound conditionally on the FULL previous input/history.
Cell labels are deterministic under both measures and add no ratio. The
true posterior may be highly concentrated; it is only the reference
posterior that stays uniform.

## 6. Uniform long-interval localization in the reciprocal chart

Partition an order-K time simplex by its first free interval of length at
least `t/(K+1)`. If j interactions precede it, the full affine frequency
formula RFC4 and norm equivalence on affine vector functions give

    J_long>=b'_K[|k+S_j|^sigma+|t k+Z_j|^sigma],
    b'_K>=c_(d,sigma,h)(K+1)^[-(1+sigma)].                   (RFC19)

The interval lies in `[0,2h]`; rescaling it to `[0,1]` proves the bound
uniformly in its position and in both affine coefficients. Extract the
reserve `exp(-d0 J_long)` BEFORE dropping the long-piece condition. Sum
the older suffix with the exact c-clock bound. The remaining j-step prefix
is the same true retained probability, with total factor `c^(-K)`, and its
localizing factor is

    F_(K,j)(u,t)=exp{-b_K[|k(u)+S_j|^sigma+|t k(u)+Z_j|^sigma]},
    b_K>=c_(d,sigma,h,d0)(K+1)^[-(1+sigma)].                 (RFC20)

For a fixed history and conjugate `p,p'>1`, the following integral is
uniform in BOTH recorded centers:

    integral_(Omega0) F_(K,j)^(p') du dt
       <= A_K/[N0 product_i N_i^2],
    A_K<=C(K+1)^[(d+1)(1+sigma)/sigma].                     (RFC21)

To prove it, use the inverse Jacobian
`du=product_i |k_i|^(-2)dk<=product_i N_i^(-2)dk`.
For each k in this box, `|k|>=N0`. Projection on k gives

    integral_h^(2h) exp(-p'b_K|t k+Z_j|^sigma)dt
                             <=C b_K^(-1/sigma)/N0.

The remaining translated frequency integral over the box is bounded by
its full-space value
`integral exp(-p'b_K|k+S_j|^sigma)dk<=C b_K^(-d/sigma)`.
Their product is RFC21. No common angular direction, frequency moment, or
bound on S_j or Z_j is used.

Conditioned on an alive reference history, uniformity on its cell gives

    E_Q[F_(K,j)^(p') | history]
       <=min{1,A_K/[N0 product_i N_i^2 Vj]}
       <=[A_K/(N0 product_i N_i^2)]^beta Vj^(-beta).

Apply RFC18 and Holder, setting `theta=beta/p'`. Then

    E_P[1_alive F_(K,j)]
      <=A_K^theta N0^(-theta) product_i N_i^(-2theta)
           (D_* C_beta)^(j/p') V0^(-theta).                (RFC22)

This is a common-input estimate over the whole frequency box and terminal
time cell. The reference depends on the chosen box, but not on an individual
queried k inside that box.

For j=0 the long first interval retains a baseline factor
`exp[-c_h d0 |k|^sigma(K+1)^(-(1+sigma))]`; its contribution fits the bounds
below after enlarging a structural polynomial in K.

## 7. Complete cost of the first physical-time record

Multiply RFC22 by the initial volume V0, the outer Jacobian upper bound
`4^d product_i N_i^2`, and the order factor `c^(-K)`. Sum the at most K
nontrivial long-interval choices. Then sum the `O(h/ell)` terminal-time
cells. For some finite structural exponent P this yields

    integral_h^(2h) integral_(B_Nvec) W_K(t,k) dk dt
      <=C_h c^(-K)(K+1)^P (D_* C_beta)^(K/p')
                  N0^(-theta) ell^(-theta)
                  product_i N_i^(1-theta)
      <=C_h c^(-K)(K+1)^P (D_* C_beta)^(K/p')
                  N0^[-theta/(1+sigma)]
                  product_i N_i^(1-theta).                 (RFC23)

The first inequality uses exactly

    (product N_i^2) V0^(1-theta) (product N_i^(-2theta))
        =C_d ell^(1-theta) product N_i^(1-theta).

The second uses `ell` comparable to `min(h,L0)` and
`N0^(-theta)L0^(-theta)=N0^[-theta/(1+sigma)]`.
For bounded N0 the same inequality holds after a strip-dependent constant
is enlarged. In the annular sum N0 is comparable to N>=1.

For j=0, directly integrating its baseline factor gives
`C_h product_i N_i exp(-b_K N0^sigma)`. Since every `N_i<=N0`, its ratio
to the last frequency factor in RFC23 is at most

    C_h N0^[d theta+theta/(1+sigma)] exp(-b_K N0^sigma),

which is bounded by a fixed power of `b_K^(-1)`, hence by a polynomial in K.
Thus no unrecorded initial branch is omitted from RFC23.

## 8. Sum anisotropic coordinate boxes without a logarithmic loss

Cover `N<=|k|<2N` by the sign-fixed coordinate dyadic boxes. Every box
needed has

    N/(2sqrt(d))<=N0<=2N.

Only a bounded number, depending on d, of dyadic values of N0 occur.
For a fixed `N0=2^m`, dropping the requirement that at least one size equals
N0 only increases the positive sum. Since `theta<1`,

    sum_(n_1,...,n_d<=m) product_i 2^[(1-theta)n_i]
       =[2^((1-theta)m)/(1-2^(-(1-theta)))]^d.              (RFC24)

This includes ALL tiny coordinates; it is a convergent geometric sum, not
a truncation at coordinate frequency one. Include the `2^d` sign choices
and the bounded number of possible m. RFC23 gives the full annular bound

    integral_h^(2h) integral_(N<=|k|<2N) W_K(t,k) dk dt
      <=C_h c^(-K)(K+1)^P (D_* C_beta)^(K/p')
                   N^[d-(d+1/(1+sigma))theta].              (RFC25)

The constant in RFC24 can be large as theta approaches one, but theta is
fixed by the desired exponent and does not vary with N or K.

## 9. Actual all-order summation and density

Fix `0<delta<1/(1+sigma)` and choose

    theta=(d+delta)/(d+1/(1+sigma))<1,
    beta=(1+theta)/2,
    p'=beta/theta>1.

Set `c=a0/2`, and choose the structural contrast threshold so that

    (epsilon/c)(D_* C_beta)^(1/p')<=1/2.                    (RFC26)

The reference constants and C_beta do not depend on the time strip h;
only the final long-interval constants do. Multiplying RFC25 by epsilon^K
and summing K proves the first RFC2 bound. The exponential factor in RFC26
absorbs every polynomial in K. The actual law's total-variation contraction
`|Phi|<=M` proves the second bound.

If one first works with finite physical activity, apply this estimate to
`q_delta=a0+1_(|w|>delta_cut)(q-a0)`. The bounds are uniform in the cutoff.
FMP-A gives convergence of the actual cutoff laws at every fixed time and
frequency; Fatou on each finite annulus gives RFC2 for the actual full row.
Here `delta_cut` is an approximation parameter, unrelated to the decay
exponent delta. Alternatively, the direct full-word expansion in FMP-B
justifies the same argument without a law limit. Neither route assumes a
uniform state modulus across the family.

For completeness, let `A_N(t)=integral_(N<=|k|<2N)|Phi(t;k)|dk`. RFC2 gives
`||A_N||_L1<=CMN^(-delta)` while `|Phi|<=M` gives
`||A_N||_Linfinity<=C_dMN^d`. Scalar interpolation yields

    ||A_N||_Lq<=CM N^[d-(d+delta)/q].                       (RFC27)

Minkowski and dyadic summation of `N^alpha A_N` converge precisely under
the strict exponent condition in RFC3. For almost every time, the Fourier
transform is absolutely integrable, and its inverse is the actual bounded
continuous spatial density. Its Holder seminorm follows from
`|exp(i k.x)-exp(i k.y)|<=C_alpha |k|^alpha |x-y|^alpha`.
The low-frequency bounded part is controlled by `|Phi|<=M`. The squared
RFC2 bound and Plancherel give `L_t^2 H_x^u` for `2u<delta`; Fourier testing
identifies that function with the spatial measure. This proves RFC3.

The stated measurable-set occupation bound is Cauchy--Schwarz against the
actual `L_t^2 L_x^2` density. Norms are essential in time; no full-phase
occupation density or uniform pointwise-time bound is asserted.

## 10. Scope, dependencies and next test

The new mathematical mechanism is the fixed reciprocal chart RFC8--11,
which permits arbitrary physical-time Fourier routing while retaining one
common convex input. The Jacobian and the tiny-coordinate chart sum are
both paid. No artificial frequency moment or truncated physical tail is
introduced.

The theorem remains a proper representation class at structural small
contrast. An arbitrary bounded state coefficient need not have the RFC1
representation with this reserve. A previously proved general
small-contrast Holder theorem already exists in the repository, so this
new actual-column theorem is not presented as enlarging that target regime.

The most fragile new interfaces for independent audit are RFC11's radius
comparison, reference uniformity after physical-time routing, RFC21's
inverse Jacobian, and the complete exponent/accounting in RFC23--25.
FMP's full-law existence and uniqueness are a separate candidate dependency
until its review is completed. The exact unrestricted target is unchanged.

The next useful action is to determine whether the common-column method
can work at general contrast, or whether a positive signed-power or
overlap argument can avoid requiring the current strong density norm.
Neither follows merely from the contraction `epsilon/a0<1`.

## Exact source bindings

- FMP v1: `fourier_measure_full_activity_martingale_problem.md`,
  blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`.
- Preserved F1C v1: `fourier_timewise_measure_rows_have_one_dimensional_spatial_columns.md`,
  blob `8478e83dc0e88f961922825b74cb3960d9d96bff`.
- PTF v1: `research/2026-11-15-continuation/notes/alternate_recorded_physical_times_allow_timewise_fourier_routing.md`,
  blob `8e9a5b77ad8741b2d02ae86656658b522e001d1e`.
- FMR v1: `research/2026-11-15-continuation/notes/alternate_bounded_fourier_measure_rows_have_spatial_power_nonconcentration.md`,
  blob `68d9efd70150f679283e132eb511add385a67936`; its read audit is
  `research/2026-11-15-continuation/audits/spatial_audit_bounded_fourier_measure_row_extension.md`,
  blob `b3272b9488db8c2f6a54333132eb5c94c9d79437`.
- CFR v1: `research/2026-11-15-continuation/notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md`,
  blob `2e3a9f0d9fbad985aba2f755fc876d95b40967ec`; its fresh prior audit is
  `research/2026-11-15-continuation/audits/lag_audit_common_convex_frequency_time_column_estimate.md`,
  blob `d364de737e1cfd4dc1c6dacb68d2d269c0e047d7`.
- AFC v1: `research/2026-11-15-continuation/notes/alternate_absolute_fourier_columns_give_mixed_time_spatial_holder_density.md`,
  blob `e8911003f79a18cefee97b453b59452e7c199a2e`.

Written review is additional scrutiny, not formal verification.
