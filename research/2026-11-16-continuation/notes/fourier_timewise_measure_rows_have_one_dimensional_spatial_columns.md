# One-dimensional spatial columns for arbitrary timewise Fourier measures

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **F1C**, version 1.
Status: complete candidate proper-class actual-law theorem, conditional only
on the separately written FMP full-activity existence/identification theorem
when physical activity is infinite; independent audit requested.

## 1. Statement and the dimensional restriction

Use `d=1`, `0<sigma<2`, the complete normalized stable measure `nu_sigma`, and
the original full-space transport `X'=V`. Prescribe the explicit Borel
Fourier-measure row

    q(r,x,v,w)=a0+epsilon Re integral b(r,w,xi,zeta)
                           exp(i[xi x+zeta v]) Gamma_(r,w)(d xi,d zeta),
    Gamma_(r,w)(R^2)<=1,  |b|<=1,  0<=epsilon<a0.             (F1C1)

Both data are even in the physical mark `w`. They may depend arbitrarily on
physical time. There is no fixed frequency envelope, no fixed phase center,
no frequency moment, and no finite physical-activity assumption. FMP-A
constructs and uniquely identifies the full original law; for finite
physical activity its direct proposal construction suffices independently.

For any `0<delta<1/(1+sigma)`, there is a structural threshold
`epsilon_*(sigma,a0,delta)>0` such that if
`epsilon/a0<=epsilon_*`, the actual spatial characteristic function from
any finite signed initial phase measure of total variation at most `M`
satisfies, on every fixed positive strip `h<t<2h`,

    integral_h^(2h) integral_(N<=|k|<2N)|Phi(t;k)| dk dt
                                     <=C M N^(-delta),
    integral_h^(2h) integral_(N<=|k|<2N)|Phi(t;k)|^2 dk dt
                                     <=C M^2 N^(-delta),      (F1C2)

for all `N>=1`. Constants are independent of the time/mark variation,
frequency library or its size/moments, physical activity, and the initial
phase distribution or its moments. They retain the indicated structural
and positive-strip dependence.

Consequently the actual spatial law has an a.e.-time density `rho` with

    integral_h^(2h)||rho(t)||_(H_x^u)^2dt<=C_u M^2,
                                      0<=u<delta/2,
    ||rho||_(L_t^q C_b^alpha)<=C_(q,alpha) M,
    1<=q<1+delta,  0<=alpha<(1+delta)/q-1.                    (F1C3)

One may fix `delta=1/4` for every `0<sigma<2`, choosing the corresponding
structural small-contrast threshold. Then the exponents in the existing
CFR/AFC column theorem are retained while its fixed time-envelope premise
is removed in dimension one.

These are spatial COLUMN estimates, including arbitrary measurable-set
occupation upper bounds. No unrestricted Holder resolution or new
all-contrast target regime is asserted. In dimensions `d>1`, the lifted set
`{(k,y):y=t k}` is a curved lower-dimensional subset of `R^(2d)`, so the
convex-volume proof below does NOT apply to it.

## 2. Exact inherited positive-word geometry

For a signed Fourier word with physical interaction times

    t=r0>r1>...>rK>r_(K+1)=0,

record the scalar sums

    S_j=sum_(i<=j) e_i xi_i,
    Z_j=sum_(i<=j) e_i(zeta_i+r_i xi_i),
    H_j=k+S_j.

Here `(xi_i,zeta_i)` is sampled from the actual kernel at the recorded
physical time and mark. The exact outgoing velocity frequency on the
older free interval is

    eta_j(r;t,k)=t k+Z_j-r(k+S_j).                            (F1C4)

At the interaction the spatial frequency shifts by `e_i xi_i`, and the
velocity frequency by `e_i zeta_i`; substitution verifies both shifts.
No derivative of a time-dependent center occurs.

Taking absolute values in the original coefficient, retaining the
one-half per signed interaction, and using the Fourier kernel as a
subprobability route gives total outgoing symbol at most `|eta|^sigma`.
For finite physical activity this is the direct FMR/PTF Dyson expansion.
For full activity FMP10--13 give the SAME actual expansion. Its positive
order-K majorant `W_K(t,k)` satisfies

    |Phi(t;k)|<=M sum_(K>=0) epsilon^K W_K(t,k),
    W_K(t,k)<=a0^(-K).                                      (F1C5)

Fix `epsilon<c<a0` and put `d0=a0-c`. The full affine c-clock beginning
with velocity frequency `y` and spatial frequency `H` is

    K_(y,H)(ds,dw)=c[1-cos((y+sH)w)]
              exp[-c integral_0^s |y+uH|^sigma du] ds nu_sigma(dw).
                                                                    (F1C6)

Its total mass is one when `(y,H)` is not identically zero; retaining a
finite horizon only decreases its mass. The audited HTI/CFR bound supplies
structural constants `C0,kappa,Z_sigma>0` such that, for
`R=|y|+|H|^(1/(1+sigma))`,

    K_(y,H)<=C0 Q_R,
    Q_R(ds,dw)=(kappa/Z_sigma) exp(-kappa R^sigma s)
                                  min(R^2 w^2,1) ds nu_sigma(dw),
    Q_r>=(r/R)^2 Q_R,   0<r<=R.                              (F1C7)

Each `Q_R` is a probability on the COMPLETE waiting-time/physical-mark
space. No physical marks are suppressed by the reference.

## 3. The lifted convex input and one initial time-cell debit

First consider the positive block `N<=k<=2N`. Put

    L_N=N^[-sigma/(1+sigma)],  R_N=N^[1/(1+sigma)].

Partition `[h,2h]` into equal intervals `I=[a,b]` of width `ell` with

    (1/2)min(h,L_N)<=ell<=min(h,L_N).

Use the lifted input coordinates

    (k,y)=(k,t k).

On the block and this time interval, their domain is the convex trapezoid

    Omega_I={N<=k<=2N, a k<=y<=b k},
    |Omega_I|=(3/2)N^2 ell,
    dk dt=(1/k)dk dy<=N^(-1)dk dy.                           (F1C8)

The reference input is UNIFORM on `Omega_I`. It need not be the exact
pushforward of uniform `(k,t)`; the last inequality in F1C8 is applied once
at the outside integral. No state-dependent Jacobian is inserted into a
conditional history measure.

The first c-clock has `y_initial=0,H_initial=k`, hence
`R=|k|^(1/(1+sigma))` lies in a fixed structural multiple of `R_N`.
F1C7 bounds it by a structural constant times `Q_(R_N/2)`.
To record a COMMON physical interaction time, sample `(z,w)` with that
reference and put

    r=b-z.

For a true first waiting age `s=t-r>=0`, the corresponding reference age is

    z=s+(b-t),  0<=b-t<=ell<=L_N.

The physical-mark factor in Q is unchanged. Its exponential waiting density
therefore gives

    Q_(R_N/2)(ds,dw)
       <=exp(kappa 2^(-sigma)) Q_(R_N/2)(dz,dw).              (F1C9)

Thus the true first physical-time/mark kernel is dominated by a common
reference with a structural constant `D1`, uniformly over `Omega_I`.
Retain only `r>0` and `r<t`. The first condition is output-only; the second
is the affine half-space

    y>r k.

Record the frequency label from `Gamma_(r,w)` and the fair sign. Those are
functions of recorded output only and are the same under the true and
reference kernels. Conditional on a surviving first output, the reference
input is uniform on

    Omega_1=Omega_I intersect {y>r k}.                        (F1C10)

This is again a convex set. If `V1=|Omega_1|`, then for `0<beta<1`,

    E_Q[1_alive V1^(-beta)]<=|Omega_I|^(-beta).               (F1C11)

Indeed a retained slice of relative volume `p` contributes
`p(p|Omega_I|)^(-beta)=|Omega_I|^(-beta)p^(1-beta)`.
The zero-volume case contributes zero. This calculation keeps survival
mass and never renormalizes it away.

The finite time partition is the only initial debit. Its count is at most
`C_h/L_N`, and will be paid explicitly in Section 6.

## 4. Subsequent reference clocks preserve convexity

After the first interaction, its physical time `r_prev` and phase sums
`S,Z` are recorded. In lifted coordinates the next incoming frequencies are

    H(k,y)=k+S,
    eta(k,y)=y+Z-r_prev(k+S).                                (F1C12)

Both are affine in the SAME two-dimensional latent input. On any recorded
convex domain, apply the CFR affine-radius partition to
`R=|eta|+|H|^(1/(1+sigma))`. Its countable convex cells have comparable R
within each cell and satisfy

    sum_C (|C|/|Omega|)^(1-beta)<=C_beta<infinity, 0<beta<1.   (F1C13)

The constant is uniform over the domain, affine coefficients and history.
For clarity, the construction partitions the sublevel differences of
`max(|eta|,|H|^(1/(1+sigma)))` into first-violated affine half-spaces.
The affine marginal of uniform volume on a convex set is log-concave;
its small-ball and tail estimates give F1C13. This is precisely the
proved CFR Sections 2--3 input, in ambient latent dimension two.

On a selected cell choose the constant slower reference from F1C7. The
clock likelihood is bounded by a structural `D`. Sample `s,w`, record
`r_new=r_prev-s`, and retain `r_new>0`. Because every input already has
`t>r_prev`, no further input-dependent horizon clipping is necessary.
Choose the label from `Gamma_(r_new,w)`, and the fair sign. These routing
kernels are output-only, however irregular their dependence on time and
mark. The new reference posterior remains uniform on the selected cell.

Let `V_j` be the alive reference domain volume after j interactions, and
let `L_j` be the true positive prefix likelihood relative to this joint
input/history reference. With `D_*=max(D,D1,1)`, iteration gives

    E_Q[1_alive V_j^(-beta)]
                      <=C_beta^(j-1)|Omega_I|^(-beta),
    E_Q L_j^p<=D_*^[(p-1)j],  p>1.                         (F1C14)

For the first formula use F1C11 and then the conditional convex-cell
calculation F1C13. Output-only killing can only reduce it. For the second,
the cell label is deterministic given the full input and past under BOTH
laws, and creates no likelihood factor. Each true retained transition has
mass at most one, while its density relative to the reference is at most
`D_*`; hence its conditional p-th likelihood moment is at most
`D_*^(p-1)`. No uniformity is asserted for the TRUE input posterior.

## 5. A common two-variable long-interval bound

Partition the order-K time simplex by the FIRST free interval of length at
least `t/(K+1)`. If j interactions precede it, F1C4 and one-dimensional
affine norm equivalence give

    integral_long |y+Z_j-r(k+S_j)|^sigma dr
       >=b'_K [|k+S_j|^sigma+|y+Z_j|^sigma],
    b'_K>=c_(sigma,h)(K+1)^[-(1+sigma)].                     (F1C15)

One direct verification writes the interval as `[a,a+l]`, rescales its
coordinate to `[0,1]`, and uses that
`integral_0^1 |A-u B|^sigma du` is comparable to `|A|^sigma+|B|^sigma`
on the finite-dimensional space of affine functions. Undoing the scale
costs `l^(1+sigma)`, and `0<=a<=2h` converts the value at a back to the
intercept. Since `l>=h/(K+1)`, the displayed constant follows.

Use the reserve `d0=a0-c` to extract

    F_(K,j)(k,y)=exp{-b_K[|k+S_j|^sigma+|y+Z_j|^sigma]},
    b_K>=c_(sigma,h,d0)(K+1)^[-(1+sigma)].                   (F1C16)

This extraction occurs BEFORE dropping the long-interval simplex-piece
condition. Summing the older suffix with the exact c-clock row bound leaves
the true retained j-step prefix probability and a total factor `c^(-K)`.
This is the same order bookkeeping as PTF15--17 and CFR18--22; all the
new content is the shared lifted input and its volume bound.

For every fixed recorded history and conjugate `p,p'>1`, translation in the
FULL lifted plane gives

    integral_(R^2) F_(K,j)(k,y)^(p') dk dy
       <=A_K,  A_K<=C_(sigma,h,d0)(K+1)^[2(1+sigma)/sigma].   (F1C17)

There is no frequency-dependent or history-dependent center in this bound.
Conditional on an alive reference history, the input is uniform on its
domain of volume `V_j`. Therefore

    E_Q[F_(K,j)^(p') | history]
          <=min(1,A_K/V_j)<=A_K^beta V_j^(-beta).

Combining this with F1C14 and Holder, and putting `theta=beta/p'`, gives

    E_P[1_alive F_(K,j)]
       <=A_K^theta (D_* C_beta)^(j/p') |Omega_I|^(-theta).
                                                                    (F1C18)

This is a common bound over the entire frequency/time trapezoid; separate
frequency posterior estimates are not being summed.

For j=0, the long first interval retains the stronger factor
`exp[-c_h d0 |k|^sigma (K+1)^(-(1+sigma))]`. Its block integral fits the
final estimate after enlarging a polynomial factor in K, because
`sup_(N>=1) N^A exp(-b_K N^sigma)<=C_A b_K^(-A/sigma)`.

## 6. Pay the initial cells and sum every actual order

Multiply F1C18 by the initial volume, the outside Jacobian bound `N^(-1)`
from F1C8, and `c^(-K)`; sum the at most K nonempty long-interval choices.
Then sum the `O(h/ell)` equal terminal-time cells. For a finite structural
power `P`, this gives

    integral_h^(2h) integral_N^(2N) W_K(t,k) dk dt
      <=C_h c^(-K)(K+1)^P (D_* C_beta)^(K/p')
                         N^(1-2theta) ell^(-theta)
      <=C_h c^(-K)(K+1)^P (D_* C_beta)^(K/p')
                         N^[1-B_sigma theta],               (F1C19)
    B_sigma=(2+sigma)/(1+sigma)>1.

Here `ell` is comparable to `min(h,L_N)` and
`L_N^(-theta)=N^[sigma theta/(1+sigma)]`. The exact exponent is

    1-2theta+sigma theta/(1+sigma)=1-B_sigma theta.

This explicitly pays the first physical-time record; it is not silently
identified with the older fixed-center CFR exponent `1-2theta`.

For the negative block `-2N<=k<=-N`, use the convex domain
`b k<=y<=a k`. The Jacobian is `1/|k|`, and the horizon half-space is
`y<r k`. All estimates are identical.

Choose the desired `0<delta<1/(1+sigma)` and set

    theta=(1+delta)/B_sigma<1,
    beta=(1+theta)/2,
    p'=beta/theta>1.

Then `beta<1` and `theta=beta/p'`. Set `c=a0/2` and choose the structural
contrast threshold small enough that

    (epsilon/c)(D_* C_beta)^(1/p')<=1/2.                     (F1C20)

The constants in the reference bounds and F1C13 are independent of h;
only the long-interval and final estimates have positive-strip dependence.
Multiply F1C19 by `epsilon^K` and sum K. The geometric factor in F1C20
absorbs every polynomial in K. This proves the first F1C2 bound.
The actual conservative Markov law gives `|Phi|<=M`, hence the second.

The case `epsilon=0` is the stable baseline. Frequencies below one are
controlled directly by `|Phi|<=M`.

## 7. Actual density and its precise norms

The second bound in F1C2 and dyadic summation with weight `N^(2u)` give
the `L_t^2 H_x^u` conclusion whenever `2u<delta`. The spatial measure is
identified with the inverse Fourier function by testing in time and against
Schwartz functions in space, using Fourier inversion and Fubini.

For the stronger mixed norm put

    A_N(t)=integral_(N<=|k|<2N)|Phi(t;k)|dk.

The first F1C2 bound gives `||A_N||_L1<=CM N^(-delta)`, and the actual-law
bound gives `||A_N||_Linfinity<=CM N`. Scalar interpolation yields

    ||A_N||_Lq<=CM N^[1-(1+delta)/q].                        (F1C21)

Minkowski and dyadic summation of `N^alpha A_N` converge when
`alpha+1-(1+delta)/q<0`. For almost every time the full Fourier transform
is integrable, and its inverse is the actual bounded continuous spatial
density. The inequality
`|exp(i k x)-exp(i k x')|<=C_alpha |k|^alpha |x-x'|^alpha`
gives its Holder seminorm. Low frequencies give the bounded part of the
norm. This proves F1C3 with no initial moment assumption.

For positive data and every measurable spacetime set E of finite Lebesgue
measure, the `L_t^2 L_x^2` conclusion also yields

    integral_h^(2h) mu_t^X(E_t)dt<=CM |E|^(1/2).             (F1C22)

All these norms are essential in time. No bounded full-phase density or
pointwise-time uniform spatial density is asserted.

## 8. Scope, failure test, and continuation

The theorem covers arbitrary physical-time Fourier routing in dimension
one. Its actual law retains all physical receiving tails; it is neither a
finite-jump surrogate nor a torus modification of velocity transport.
The infinite-activity identification depends on FMP, whose audit remains a
separate obligation until completed. The finite-activity theorem does not.

This calculation fails as an all-dimensional proof at one exact step:
`(k,t)->(k,y=t k)` in `d>1` produces a `(d+1)`-dimensional curved subset of
`R^(2d)`, not the full convex domain used by F1C13--18. Replacing its induced
measure by ambient volume would be invalid. Direction-by-direction radial
lifting has only two input dimensions; after integrating angular measure,
its strongest available power is insufficient for a full spatial column
in general dimension. An extension must supply a new common geometric
reference, not silently reuse the one-dimensional volume calculation.

The next useful challenge is either such a geometry theorem or a sharp
obstruction for arbitrary-time routing in higher dimension. The original
unrestricted Holder target remains open; a prior general small-contrast
Holder theorem already exists in the repository, so this note is not
presented as enlarging that target regime.

## Source and version bindings

- New FMP v1: `fourier_measure_full_activity_martingale_problem.md`,
  blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`.
- PTF v1: `research/2026-11-15-continuation/notes/alternate_recorded_physical_times_allow_timewise_fourier_routing.md`,
  blob `8e9a5b77ad8741b2d02ae86656658b522e001d1e`.
- FMR v1 and its read audit:
  `research/2026-11-15-continuation/notes/alternate_bounded_fourier_measure_rows_have_spatial_power_nonconcentration.md`,
  blob `68d9efd70150f679283e132eb511add385a67936`, and
  `research/2026-11-15-continuation/audits/spatial_audit_bounded_fourier_measure_row_extension.md`,
  blob `b3272b9488db8c2f6a54333132eb5c94c9d79437`.
- CFR v1 and its fresh prior audit:
  `research/2026-11-15-continuation/notes/alternate_common_convex_frequency_time_reference_gives_small_contrast_spatial_density.md`,
  blob `2e3a9f0d9fbad985aba2f755fc876d95b40967ec`, and
  `research/2026-11-15-continuation/audits/lag_audit_common_convex_frequency_time_column_estimate.md`,
  blob `d364de737e1cfd4dc1c6dacb68d2d269c0e047d7`.
- AFC v1: `research/2026-11-15-continuation/notes/alternate_absolute_fourier_columns_give_mixed_time_spatial_holder_density.md`,
  blob `e8911003f79a18cefee97b453b59452e7c199a2e`.

This is a newly written reconstruction. No unpublished RFC source or audit
from the preceding window is claimed recovered.
