# A positive complete Cauchy-copy power current

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: CPI.
Status: **proved complete-mark/output calibration at a fixed positive
copy age; no native or product-source counterexample**.

The receiving agent suggested the small-separation calculation below
and independently computed the Cauchy integral and its sign. This note
reconstructs the full current and its finite Euclidean realization.
Unlike LPC, the positivity concerns the ENTIRE stable-mark and output
integral. The physical row is one common smooth bounded row. The
initial tags are separated in velocity, however, and the fixed-horizon
native first-product-source premises are absent.

## 1. Exact common-row setup and complete current

Use the exact spatial-Haar setup of LPC, now with tag probabilities
`1/2,1/2`, one velocity dimension, and stable order `sigma=1`.
The velocity measures at the initial physical time are

    mu_0=(1/2)delta_0,
    mu_1=(1/4)(delta_-a+delta_a).                  (CPI1)

The spatial Haar coordinate is independent. Fix `0<A_0<lambda<Lambda`
and one smooth physical scalar coefficient `q(v)` in
`[lambda,Lambda]`, equal to `lambda` near zero and to `Lambda`
near both `-a,+a`. Its full row is `q(v)|w|^(-2)dw`, common to
both tags and increment-even. The positive separation `a` is fixed
after the small-separation estimate below.

Use the genuine kinetic stable copy of amplitude `A_0` at age
`tau_*=(pi A_0)^(-1)`. Its velocity marginal is the unit Cauchy
density

    k(v)=1/[pi(1+v^2)].                             (CPI2)

Indeed `L_nu` has Fourier multiplier `-pi|eta|` for the convention
`nu(dw)=|w|^(-2)dw`. Spatial Haar exactly removes the other observed
coordinate of the genuine correlated kinetic copy.

Put

    P_0=k/2,
    P_1=[k(v-a)+k(v+a)]/4,
    P=P_0+P_1,
    u=P_1/P,
    eta_0=lambda-A_0>0,
    eta_1=Lambda-A_0.                              (CPI3)

For `phi_p(u)=[u(1-u)]^p`, let
`f_(i,p)=phi_p+(i-u)phi_p'`. The EXACT complete current is

    J_p(a)=-sum_i eta_i int (L_nu P_i)(v)f_(i,p)(u(v))dv.
                                                               (CPI4)

Equivalently it is LPC8 integrated over the complete stable mark
measure and all outputs. The physical coefficient measures before
reference subtraction are `(A_0+eta_i)P_i`, because the incoming
latent velocities lie in the stated constant-row regions. Thus
CPI4 retains the strict residual lower bound and every negative
collision term. No positive-part estimate or finite-annulus
replacement is used in CPI4.

The shifted Cauchy ratios are bounded above and below uniformly in
`v` for `a` in a fixed small interval. Therefore `u` stays in one
compact subinterval of `(0,1)`. Also `L_nu k` and its translates
are in L1. These facts justify all terms of CPI4 and its small-p
expansion.

## 2. Expansion with all factors retained

It is useful first to keep a tag weight `theta in (0,1)` in place
of `1/2`. Taylor expansion of the even shifts gives

    P_0=(1-theta)k,
    P_1=theta[k+(a^2/2)k''+O(a^4 k)],
    u=theta+theta(1-theta)(a^2/2)(k''/k)+O(a^4).
                                                               (CPI5)

The error is uniform in velocity; the rational Cauchy derivatives
are relatively bounded. The analogous expansion after `L_nu`
holds in L1, with error `O(a^4)`. On the fixed interior posterior
range, the derivatives of `f_(i,p)` through the required orders
are bounded by `C p`, uniformly for `0<p<=p_0<1`.

The constant part `f_(i,p)(theta)` integrates to zero against
`L_nu P_i`. Since

    f_(0,p)'(theta)=-theta phi_p''(theta),
    f_(1,p)'(theta)=(1-theta)phi_p''(theta),

substitution in CPI4 gives

    J_p(a)
     =-phi_p''(theta)[theta(1-theta)]^2
          (Lambda-lambda)(a^2/2) B+O(p a^4),

    B=int (k''/k)L_nu k.                           (CPI6)

The error constant depends on the fixed row bounds and `p_0`,
not on `p` or the small separation. The constant-row part begins
at order `a^4`; the order-`a^2` term is proportional to the
coefficient difference. This is an expansion of the COMPLETE
signed current, so it does not add an unused negative-square
credit afterward.

For a Cauchy density of scale `s`,

    partial_s k_s |_(s=1)=(v^2-1)/[pi(1+v^2)^2],
    L_nu k=pi partial_s k_s |_(s=1).

Hence

    B=int 2(3v^2-1)(v^2-1)/(1+v^2)^4 dv=pi/2>0.
                                                               (CPI7)

For example the integrals of `1,v^2,v^4` over `(1+v^2)^4`
are respectively `5pi/16,pi/16,pi/16`, which directly verifies
the displayed value.

Now take `theta=1/2`. Since
`-phi_p''(1/2)=2p(1/4)^(p-1)`, CPI6 becomes

    J_p(a)=p(1/4)^p (Lambda-lambda)a^2 B/4
                                      +O(p a^4).  (CPI8)

Choose one sufficiently small positive `a`, then fix it and the
common smooth row. There exist `c>0` and `p_0>0` such that

    J_p(a)>=c p,           0<p<=p_0.               (CPI9)

Thus entire-mark integration does not in general improve the
local order-p clock to `o(p)` even when the complete negative
term is retained. This conclusion has the frozen-prior scope
of the present construction, not the native scope.

## 3. One finite Euclidean prior works for all small p

Here the spatial Haar device can be removed for the WHOLE current,
not just at one output. Choose a smooth compactly supported spatial
probability density `f`, put `f_R(x)=R^(-1)f(x/R)`, and define

    W_R=f_R*_x g_(tau_*),
    P_(0,R)=W_R/2,
    P_(1,R)=[W_R(x,v-a)+W_R(x,v+a)]/4.              (CPI10)

The initial Euclidean prior is finite and has the same three
velocities and the same single physical row. Positive-floor
relative first velocity scores of the genuine copy give a
uniform bound on its fixed velocity-translation ratios.
Convolution with `f_R` preserves it. Therefore the posteriors
`u_R` stay in a single compact subinterval of `(0,1)`, uniformly
in `R`.

Under the coordinate change `x=R X`, translation continuity of
`f` and dominated convergence give the L1 convergences

    R P_(i,R)(R X,v)->f(X)P_i(v),
    R L_nu P_(i,R)(R X,v)->f(X)L_nu P_i(v).        (CPI11)

For the first use the probability phase kernel `g_(tau_*)`.
For the second use the signed L1 kernel `L_nu g_(tau_*)`.
The latter is integrable by the positive-floor even second-
difference bound. Its spatial marginal is `L_nu k`. In both
cases the integration in the unused spatial displacement reduces
to translation continuity of `f` in L1.

On the common interior posterior interval,

    f_(i,p)(u)=1+p h_i(u)+O(p^2),
    h_i(u)=log[u(1-u)]+(i-u)(1-2u)/[u(1-u)],       (CPI12)

uniformly with bounded continuous `h_i`. The constant part
integrates to zero against each `L_nu P_(i,R)`. The L1 norms
of these signed densities are uniformly bounded in `R`.

The coefficient of `p` in the complete Euclidean current is
therefore

    A_R=-sum_i eta_i int L_nu P_(i,R)h_i(u_R).

Equation CPI11 implies `A_R->A_infinity`, the corresponding
Haar coefficient. One precise justification of this ratio passage
is to note that the limiting signed densities are absolutely
continuous with respect to the limiting positive total density.
L1 convergence of the two colored densities gives convergence of
the posteriors in that positive measure. Boundedness of `h_i`
then gives convergence against the limiting signed measure;
L1 convergence of the signed measures handles the remainder.

CPI8 gives `A_infinity>0` for the already fixed small `a`.
Choose ONE finite `R` so that `A_R>0`. The uniform remainder
in CPI12 now gives

    J_(p,R)>=c_R p,           0<p<=p_R,             (CPI13)

on that one fixed finite Euclidean initial prior and common row.
No `p`-dependent enlargement of the spatial support is needed.
The spatial scale is not asserted to obey a prescribed uniform
native moment bound across unrelated examples.

The velocity atoms can also be replaced by one small smooth bump
and its translates. Choose the bump supports inside the three
regions where the common row has its prescribed constant values.
The copied colored densities and their signed `L_nu` densities
converge in L1 to CPI10 as the bump width tends to zero. The same
uniform interior-posterior and CPI12 argument preserves `A_R>0`
for one sufficiently small fixed width. Thus the final prior,
the separating threshold field, and the common row can all be
chosen smooth, while both tags remain phase-readable initially.

## 4. Exact scope at the research boundary

The calculation is at the initial physical face with a fixed
positive genuine-copy age. It keeps every stable mark and every
output. The current is the derivative difference of the actual
common-law evolution and the genuine copy, evaluated on that
face; it is not a replacement of the physical process by a
tag-dependent operator. The row happens to take different values
on disjoint incoming supports.

There is no fixed-horizon vanishing native error, no actual first
product receiver, and no assertion of a positive time-integrated
current along a DCA characteristic. In particular this does not
invalidate a signed estimate exploiting those additional native
premises. It sharpens LPC only by showing that generic integration
of its entire collision action need not supply the missing gain.

Exact supporting sources:

- LPC, `sharp_local_power_clock_with_full_negative_collision.md`,
  blob `e1532a3a30cdd79af7c3f6ce0c28b0b6e7a379af`.
- BPC, `degree_one_binary_power_current_and_physical_baseline.md`,
  blob `0ebe305b97559dbe0e760eb4f7559abbaa78b752`.
- ASC, `all_order_signed_copy_commutator_and_gamma_two_entropy.md`,
  blob `3507c1c689110942907dffb21754f356616a8fe1`, for the
  signed positive-floor kernel convention used in CPI11.

The small-separation proposal, the value `B=pi/2`, and the
Euclidean convergence suggestion were supplied independently by
the receiving agent. All factors and the fixed-prior/small-p
order of choices are retained above. The target remains open.
