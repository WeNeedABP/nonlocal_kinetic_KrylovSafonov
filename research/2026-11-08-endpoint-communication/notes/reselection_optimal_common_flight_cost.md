# Optimizing the common flight and quantifying its unavoidable spatial cost

Date: 2026-11-08. Author: `/root/reselection_trace`.

Status: **WRITTEN AUXILIARY PROOF; audit requested.** The exact unrestricted
target remains unresolved. This note sharpens the conditional common-law
criterion by supplying the lifetime estimate under a local cost bound,
and proves an inverse-alpha necessary supremum cost without assuming
such a bound.

## 1. Frozen input and setting

Use `reselection_two_envelope_cross_transport_trace.md`, Git blob
`8008a64afec14f15b4aaca2f4324bf5ba65f4d0c`, especially (CT4)--(CT12).
The fields are the SAME original positive deficits

    h_0=W/alpha+KQ,       h_1=(1-W)/alpha+KQ,
    h_i>=1,              h_0+h_1=1/alpha+2KQ,

with their original full receiving values and a common even row.
On the required fixed source compact assume the explicit native cap

    (T+L_k)h_i<=a_*+epsilon_alpha,
    epsilon_alpha -> 0,                               (OC1)

where `a_*` is independent of alpha. The available native future strip
has a fixed positive length `T_0`. All source, center and receiving
compacts below are fixed before the classical native index.

Let

    D_i(t,x,c)=inf_v[h_i(t,x,v)+b|v-c|^2],
    v_i in argmin_v[h_i(t,x,v)+b|v-c|^2],
    S=D_0+D_1,           Delta v=v_1-v_0,
    p_i=grad_x h_i(t,x,v_i).                            (OC2)

For clarity one can fix any measurable pair of true winning selectors.
All claims apply to that pair. Minimizing over a larger collection of
measurable true-winner pairs is optional and is not used in the proof.

## 2. Exact optimal cost within the natural velocity segment

For a common velocity `V=(1-theta)v_0+theta v_1`, `0<=theta<=1`, the
signed transport mismatch in CT6 is affine in theta. Its two endpoint
values are

    B(v_0)=-Delta v dot p_1,
    B(v_1)= Delta v dot p_0.                            (OC3)

Therefore a measurable choice of one of these TWO actual winners
minimizes the signed mismatch, with

    B_min=min{Delta v dot p_0,-Delta v dot p_1},
    P=(B_min)_+
      =min{(Delta v dot p_0)_+,(-Delta v dot p_1)_+}.     (OC4)

For example choose `V=v_1` when the first displayed scalar is no larger
than the second, and choose `V=v_0` otherwise. This choice is made
before the fresh Gaussian center increment, so it is admitted by CT10.
No convexified path is assigned a budget from another law: this is the
actual new selected common-state construction used in CT8--CT10.

In every dimension the positive unavoidable term is present only if

    Delta v dot p_0>0,       Delta v dot p_1<0.          (OC5)

At smooth envelope points, with `Z=D_1-D_0`, the same formula is

    B_min=(1/(4b))[
       grad_c Z dot grad_x Z-|grad_c Z dot grad_x S|].    (OC6)

This follows from `grad_c Z=-2b Delta v` and the elementary formula
for the minimum of two real numbers. It retains the favorable absolute
term absent from the midpoint choice. The product itself still has no
unconditional sign.

## 3. A bounded initial pair forces inverse-alpha supremum cost

Assume there are starting points `(t_alpha,x_alpha,c_alpha)` in one fixed
compact, with the fixed future buffer `T_0`, for which

    S(t_alpha,x_alpha,c_alpha)<=S_0<infinity.            (OC7)

Choose once

    H=8(S_0+1).

Choose source and center neighborhoods giving every starting point a
fixed positive margin. On the alive region `S<=H` the winners satisfy

    |v_i-c|^2<=H/b,

so their velocities, and therefore the actual optimized flight V,
are bounded by one fixed `V_*`. Let `K_alpha` be the supremum of P
over this fixed time/source/center region with `S<=H`, for the fixed
winning selectors. The field is classical on the required compact,
so `K_alpha<infinity` for each alpha; no uniform bound is presumed.

There are constants `c>0` and `C<infinity`, independent of alpha and
the native classical index, such that for all sufficiently small alpha,

    K_alpha >= c/alpha-C.                              (OC8)

The constants may depend on `S_0,b,T_0`, the fixed source/center margins,
dimension, sigma, ellipticity and the explicit source/barrier cap.
This is an auxiliary necessary condition for a bounded pair, not an
unrestricted regularity theorem.

### 3.1 Choose a short actual common flight

At each mesh state use the optimized endpoint selector from (OC4).
Stop at the first grid state with `S>H`, at a center exit, or at a
source exit, and include the full Gaussian increment causing that exit.
Freeze thereafter, as in CT10.

Choose a fixed `c_0>0`, independent of `K_alpha`, small enough that:

- `c_0<=T_0`;
- a path with speed at most `V_*` cannot traverse the spatial source
  margin in time `c_0`;
- the probability that `sqrt(2)B` crosses the center margin by time
  `c_0` is at most `1/4`;
- `c_0 max(C_H,1)<=S_0+1`, where `C_H` bounds the non-mismatch positive
  drift in CT10 while `S<=H`.

Here `C_H` is fixed: it includes `2a_*+4bd`, the bounded epsilon term,
and `C b^(sigma/2)(D_0^(1-sigma/2)+D_1^(1-sigma/2))`. For the center
condition one can use the elementary Brownian maximal second-moment
bound `E sup_{t<=c_0}|sqrt(2)B_t|^2<=8d c_0` and Markov's inequality.

Now take the actual observation duration

    T_alpha=c_0/(1+K_alpha).                            (OC9)

This duration is selected at the fixed classical field. It lies inside
the previously fixed native future buffer. The mesh is subsequently
refined for that field and that duration. There is no exchange of the
native and mesh limits, and no condition of the form `h>>alpha`.

### 3.2 The common process survives for a fixed fraction of that duration

Discard receiving and Bregman work from CT10 and use `B_min<=P<=K_alpha`.
After the fixed-field mesh limit,

    E S_stop <=S_0+(C_H+K_alpha)T_alpha
             <=S_0+c_0 max(C_H,1)
             <=2S_0+1 < H/4.                           (OC10)

On a height exit the stopped grid height is at least H. Thus its
probability is at most `1/4`. The center exit probability is at most
`1/4`, and the deterministic speed bound prevents a spatial exit
before `T_alpha` while the other stops have not occurred. Vanishing
flight overshoots are handled on the fixed enlarged classical compact.
One may harmlessly replace the following `1/2` by any smaller fixed
number before the mesh limit:

    P(tau=T_alpha)>=1/2,
    E tau>=T_alpha/2=c_0/[2(1+K_alpha)].                (OC11)

This proves the needed lifetime; it is not inferred from the initial
height alone without paying the common-flight drift.

### 3.3 Complementary receiving work gives the lower bound

Fix the common receiving ball and radius of CT11, and retain its
constant `c_r>0`. CT12 gives

    (lambda c_r/(2alpha))E tau
       <=S_0+(C_H'+K_alpha)T_alpha
       <=S_0+c_0 max(C_H',1)=:C_*,                      (OC12)

where `C_H'` additionally includes the harmless `lambda c_r H` term.
The source is bounded by (OC1), so its contribution has been included
in `C_H'`. The constant `C_*` is independent of `K_alpha` and alpha.
Combining (OC11)--(OC12) yields

    1+K_alpha >=lambda c_r c_0/(4C_* alpha),             (OC13)

which proves (OC8). All expressions are obtained first at the original
finite mesh and fixed classical field, and its error is sent to zero
before the displayed alpha consequence. The receiving radius was
fixed using H and the center neighborhood, independently of alpha.

## 4. Consequences for a trace argument

If P is locally uniformly bounded on every fixed bounded-height
source/center region, (OC8) excludes every sequence of simultaneous
bounded pairs with a fixed future buffer. In particular such a bound
would exclude a bounded-height opposite-color tie of the native union
envelope: NUP7--8 furnish bounded competitors for both original
envelopes at that tie.

This is a sufficient trace criterion which has no mesh-rate premise.
It is still CONDITIONAL on the local uniform cost bound, and that
bound is not a consequence of the original kernel hypotheses in the
present work. The companion instantaneous calibration has
`P=(L_0+o(1))alpha^(-2)`, so changing the common velocity alone cannot
remove the issue.

In scalar smooth coordinates, positive P identifies an expanding
spatial arrangement of the two branch slopes. Center monotonicity
does not sign it. An actual fixed-block estimate for its signed or
positive cost, using the two-sided native source before passing to
rough limits, is the next unresolved obligation.

## 5. A useful exact commutator for that next test

For ONE smooth field h and two FIXED velocities `v-r,v+r`, let the
common velocity be v. Its midpoint mismatch is exactly

    B_mid=-r dot grad_x[h(t,x,v+r)-h(t,x,v-r)].

Writing `T_v=partial_t+v dot grad_x`, the kinetic commutator gives

    delta_r^2(Th)=T_v(delta_r^2 h)
                    +r dot grad_x[h(v+r)-h(v-r)],
    B_mid=T_v(delta_r^2 h)-delta_r^2(Th).               (OC14)

For `h(t,x,v)=A(t,x)+phi(v)-a(x)v` in one dimension this reduces to
`B_mid=2r^2 a'(x)`. The same derivative makes the smooth proximal
winner spatially expansive:

    g_x=-h_xv/(h_vv+2b)=a'(x)g_c/(2b).

The paired source identity can rewrite `Th` in (OC14) as its actual
source minus `L_k h`. The resulting collision terms are at the two
off-contact receivers `v-r,v+r`, with their own original rows.
An active-source-only curvature ledger does not pay those terms,
and the row cannot be commuted through `delta_r^2` without a new
argument. This is the precise remaining source-sensitive interface,
not an implicit collision cancellation.

## 6. Scalar center shocks expose the missing weight on local time

This is a separate smooth-chart calculation, not a passage through a
rough native limit. In dimension one suppose two smooth envelope
branches meet on `Z(t,x,c)=0`, with `Z_c!=0`, and let the selected
velocity be `g=v_0+(v_1-v_0)1_{Z<0}`. Locally the tie is a smooth
graph `c=s(t,x)`. Its derivative is

    s_x=-Z_x/Z_c.

The singular parts of the ambient distributional derivatives of g
are exactly

    (D_x g)_sing=-(v_1-v_0) Z_x delta(Z)
                 =(Z_c Z_x/(2b))delta(Z),
    (D_c g)_sing=-(v_1-v_0) Z_c delta(Z)
                 =(Z_c^2/(2b))delta(Z).                (OC15)

Here `delta(Z)` is the ordinary surface measure defined by the smooth
coarea formula in the chart. The remaining derivatives within the
two smooth regions are not included in (OC15). Positive P in (OC4)
implies `Z_c Z_x>0`, hence an expansive singular spatial contribution.
The center contribution is always nonnegative, as proximal monotonicity
requires.

The actual state process in CT1 has
`d[Z]_t=2Z_c(t,X_t,C_t)^2dt`. Choose the chart compactly so `|Z_c|`
is bounded below. Let `rho_epsilon` be a symmetric smooth approximation
to the scalar delta measure. The following regularized spatial trace
then has the precise limit

    lim_{epsilon down to 0}
      int_0^t [Z_c Z_x/(2b)](s,X_s,C_s)
                             rho_epsilon(Z_s) ds
      =int_0^t [Z_x/(4b Z_c)](s,X_s,C_s) dL_s^0(Z)
      =-(1/(4b))int_0^t s_x(s,X_s) dL_s^0(Z).          (OC16)

To see the factor, multiply and divide the integrand by `2Z_c^2` and
use the occupation approximation defining symmetric local time.
The remaining coefficient is continuous and bounded on the stopped
chart, so its weighted passage follows by time-step approximation
and weak convergence of the local-time approximation measures.

By contrast the shock contribution to the minimum envelope in CT2 is
just `-(1/2)dL^0(Z)`. A budget for this unweighted positive work cannot
bound (OC16) without an additional control of the spatial slope
`-s_x`, or a signed cancellation. The quotient is exactly the spatial
feedback which disappears if the postflight physical fiber is frozen.

Equation (OC16) identifies a well-defined regularized trace under its
smooth stopped assumptions. It does not assert differentiability of
the endpoint fan with respect to its parameter, nor identify a
singular native work measure with a Hessian evaluated on a limiting
path. Those are separate passages. Its next use is to test whether
the paired native source pays this WEIGHTED local time in a fixed
future block.
