# A common forecast receipt forces work on the original histories

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **FHR31**, version 1.
Status: proved same-law receiving-record estimate and robust template
history obstruction; independent audit requested. No general native
forecast representation or complete Holder proof is asserted.

The exact forecast class itself is not a new regularity regime: at
v=0 a field `W(t,x,v)=phi(t,x-tv)` reduces on every warm strip to an
ordinary nondegenerate stable equation. The useful statement here is
different and quantitative. It uses only the ORIGINAL two histories,
their actual material/curvature work, and a value error on one finite
receiving channel. No operator norm of that error is assumed. Applied
to NGC31, it rules out a macroscopic small-work extension of its
adverse frozen snapshot.

## 1. Actual law assumptions and a common finite receiving channel

Let i=0,1 index two actual kinetic laws, which need not have identical
rows. Before their genuine stopping times tau_i<=H, assume

    dX_t=V_t dt,
    jump compensator of V = q_i(t,w)|w|^(-d-sigma)dw dt,
    q_0<=q_i(t,w)=q_i(t,-w)<=q_1,
    P_i(tau_i<H)<=1/8,       |X_0|<=R_0,
                                                            (FHR1)

where `0<sigma<2`, `R_0>=1`, and the velocity has no additional drift
or continuous martingale covariance under the symmetric convention.
The rows may depend predictably on their entire own histories. Initial
velocities need not be bounded. Actual stopping receivers are retained.

Put

                  Y_t=X_t-tV_t,       dY_t=-t dV_t.     (FHR2)

In particular `Y_0=X_0`; the initial velocity cancels. Before stopping
the actual post-Y jump density at c is

    t^sigma q_i(t,(Y_(t-)-c)/t)|c-Y_(t-)|^(-d-sigma)dc dt.
                                                            (FHR3)

No Markov property of Y is required. The usual large-mark count and
small compensated-martingale bracket, now with multiplier t, give

    P_i(sup_(t<=tau_i)|Y_t-X_0|>R)
                    <=C_(d,sigma)q_1 H^(1+sigma)R^(-sigma).
                                                            (FHR4)

This uses the full even row, including all inner activity. One splits
the Y increments at R, whose large rate is
`C q_1 integral_0^H t^sigma dt R^(-sigma)`; the remaining quadratic
variation is at most `C q_1 H^(1+sigma)R^(2-sigma)`.

Choose a structural constant in

       R=C_(d,sigma)[R_0+(q_1 H^(1+sigma))^(1/sigma)]   (FHR5)

large enough that `P(sup_(t<=tau_i)|Y_t|>R)<=1/8` for both laws.
On the warm interval `J_H=[H/2,H]`, reserve genuine jumps with the
post-Y density

    j(t,c)=b_d q_0 t^sigma(2R)^(-d-sigma)1_(|c|<=R),   (FHR6)

only when `|Y_(t-)|<=R` and the original process is alive. Choose one
fixed `0<b_d<=1` sufficiently small, and enlarge the constant in
FHR5 if necessary, so that

    J_*=integral_(J_H) integral j(t,c)dc dt <=1/8.        (FHR7)

The density is below the ACTUAL jump density FHR3 because both Y and
c are in B_R. Predictable independent uniform marking of the existing
jumps supplies this channel. The reserved landing density need not
be increment-even: it only labels true original marks and does not
change or censor any physical increment.

Record the first such tag while the original law is alive. A tag that
itself triggers the original stop is counted at its literal receiving
state. Its `(time,Y_receiver)` submeasure is

    Pi_i(dt,dc)=j(t,c) E_i[
       1_(t<=tau_i)1_(no earlier tag)1_(|Y_(t-)|<=R)]dt dc.
                                                            (FHR8)

The three excluded events have probabilities at most 1/8 each:
original early stop, a Y excursion, and an earlier tag (the latter
by its total compensator FHR7). Hence, for almost every t in J_H,

    Pi_i(dt,dc) >= (1/2)j(t,c)dt dc =: pi(dt,dc).       (FHR9)

This argument conditions on no future event. In particular the two
records have the same PHYSICAL time and the same post-Y coordinate.
Their original positions and velocities need not agree.

Their common record mass satisfies

    p_*:=pi(J_H x R^d)=J_*/2
      >=c_(d,sigma) q_0 H^(1+sigma)
                    /[R_0^sigma+q_1 H^(1+sigma)]>0.    (FHR10)

All constants are fixed before any native exponent limit. This finite
tagging construction is the standard original-mark compensation device
used elsewhere in the repository; the new use below concerns the exact
forecast decoder and NGC's complete history obligation.

## 2. Native work pays fidelity at the real first-tag stop

Let `0<=f(t,x,v)<=1` be one common smooth bounded field. Assume its
original-law material and absolute paired work is integrable and put

    eps_i=E_i|f(0,X_0,V_0)-i|,
    W_i=E_i integral_0^(tau_i)
       [|Tf(t,X_t,V_t)|+(q_1/2)A_f(t,X_t,V_t)]dt,
    A_f=int |delta_w^2 f|nu(dw).                          (FHR11)

The bounded-stop formula and the original even row give, at the true
first tag or original stop or H, whichever occurs first,

                  E_i|f(stop,Z_stop)-i|<=eps_i+W_i.    (FHR12)

Indeed for i=0 the left side is E f, and for i=1 it is E(1-f).
Their actual drift is bounded in absolute value by the integrand in
FHR11. Boundedness of f justifies the stopped limit after localization.
No stopped-source estimate is asserted under a conditioned law.

Now take any common Borel forecast decoder phi(t,c). On the genuine
tagged histories define its RECEIVING value error

    eta_i=E_i[1_(tag recorded)
       |f(t_tag,Z_tag)-phi(t_tag,Y_tag)|].               (FHR13)

Only the value at the actual tagged receiver is used. Since each
Pi_i dominates pi and `|phi|+|1-phi|>=1`, FHR12 gives

       boxed:  p_* <= eps_0+eps_1+W_0+W_1+eta_0+eta_1. (FHR14)

This is the robust actual-history estimate. It requires no derivative
or collision norm of `f-phi(t,x-tv)`. A uniform receiving bound
`|f-phi(t,x-tv)|<=eta` on this channel implies
`eta_i<=eta J_*`, since each actual record mass is at most J_*.
Consequently

       (1-4eta)p_* <= eps_0+eps_1+W_0+W_1.              (FHR15)

The error may instead be small only in the true receiving integral
FHR13. It need not be uniformly small on all phase space. Ordinary-time
error under an unrelated prior cannot be substituted for FHR13.

## 3. Exact forecast fields and the NGC31 template

If `f(t,x,v)=phi(t,x-tv)`, then eta_i=0. Thus both near-bit entrance
errors and both original work budgets cannot tend to zero on a fixed
strip satisfying FHR1. This also allows time-dependent phi; the common
record in FHR9 includes the exact physical receipt time.

The application that motivates the estimate is NGC31 v1,
`native_full_output_selector_snapshot_obstruction.md`,
`3dcf64a90d5c76ea2d2901f02f65e3953930d6be`, independently audited in
`alternative_audit_full_output_selector_snapshot.md`,
`0c23f6c37e18b693f5d34b8b50a4d2e4dbfb902d`.
Its single global smooth field obeys

    0<W_alpha<1,       TW_alpha=0,
    sup_(t,x,v)|W_alpha(t,x,v)-theta(x-tv)|<=C_M alpha^2,
    E_i|W_alpha(0,Z_0)-i|<=C_M alpha^2.                  (FHR16)

The first formula is literal for its transported cutoff and bounded
backprojected B_i. The initial Gaussian velocity causes no issue in
FHR4 because Y_0 is the initial position. Apply FHR15 with f=W_alpha
and phi=theta. For EVERY actual continuation with the same fixed even
row bounds and small true-stop probability,

    sum_i E_i integral_0^(tau_i) A_(W_alpha)(t,Z_t)dt
         >=(2/q_1)[(1-C_M alpha^2)p_*-C_M alpha^2].      (FHR17)

For a fixed positive horizon, the right side is bounded below by a
positive constant as alpha decreases. Hence the negative full-output
snapshot cannot be extended through that fixed strip while retaining
the native O(alpha) curvature budget. This is a proof using its actual
future receiving histories, not just the observation that its global
equation was unverified.

There is also a quantitative short-horizon consequence. For bounded
H and fixed nonzero entrance position radius, FHR10 is bounded below
by `c H^(1+sigma)`. If the work stays at most C alpha, then FHR17
forces

                         H<=C alpha^(1/(1+sigma)).      (FHR18)

For the particular NGC logarithmic barrier, the original entrance
fold expectation is O(alpha^2). If its stated strict source inequality
were to hold along the ENTIRE actual continuation, optional sampling
would give an O(alpha^2) curvature budget instead; then the analogous
bound is `H<=C alpha^(2/(1+sigma))`. These conclusions assume the
same small-stop probability on the horizon being tested. They do not
assert that the frozen current itself remains negative for that time.

## 4. Exact limitation for the general raw decoder

RSD31 supplies a field g(t,x) that is approximately the bit on the
original source occupation. It does not supply a common decoder of
`(t,x-tv)` on the tagged receivers FHR13. At a common forecast receipt,
the two physical positions may differ. The value error needed for
FHR14 therefore remains unproved for a general native profile.

The estimate does identify a specific requirement for any adverse
history extending NGC: it must develop an order-one receiving defect
from every such common forecast decoder, or spend the native work,
or lose a nonnegligible amount of mass at true stops. It does not turn
the generic raw spatial decoder into a forecast decoder, and it does
not solve the unrestricted target.
