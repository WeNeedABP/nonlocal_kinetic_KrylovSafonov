# Exponential tails for the whole positive native envelope ledger

Date: 2026-11-06. Author: `/root/receiving_pressure`.
Abbreviation: NEL.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
The exact finite-mesh Gaussian calculation gives exponential tails for
the normalized height, actual receiving curvature, and actual Bregman
work simultaneously, without a height stop. It retains the original
source localization and limiting order. No endpoint-event probability,
spatial overlap, or signed Gibbs flux payment is proved.

## 1. Original selected scheme and a fixed upper reference

Use the exact NSE construction,
`../../2026-11-04-window/core_native_brownian_center_envelope_law.md`,
blob `15ac751466206b6d6582058b09d1e3eaa28de537`, its independent audit
`../../2026-11-04-window/root_audit_native_stochastic_envelope.md`,
blob `a2c053e34eef9ea3d125d9ea1804514f7e12084d`, and NBG,
`root_native_gaussian_bregman_budget.md`, blob
`4e800bf771666424f65c879bafbe8883890a53a2`.

Fix a horizon T, a number b>0, and one finite source-center
localization. Each mesh step consists of the actual selected free
flight and then a fresh Gaussian center increment `xi_j~N(0,2h_j I)`.
All post-flight winners are selected before that fresh increment.
Include the full last increment if it causes the prescribed exit, then
freeze. Every receiving radius is fixed before the native index.

Write `B=b alpha`, `G=sup_v(F-B|v-c|^2)`, and `D=M(t)-G>=0`, as in
NSE/NBG. NSE's normalized maximum range gives a deterministic bound

    sup_(t,t' in [0,T]) [M(t')-M(t)] <= C_M alpha.        (NEL1)

This is the restart form already checked in NWM Section 1,
`receiving_geometry_stopped_bregman_work_moments.md`, blob
`49f9c9b735d676b9c0a24615eddb249b09e2c288`. In particular a fixed
reference `M_*=sup_(0<=t<=T)M(t)` satisfies

    Z(t,x,c)=(M_*-G(t,x,c))/alpha,
    0 <= D/alpha <= Z <= D/alpha+C_M.                    (NEL2)

The fixed reference is essential here: the exact maximum increments
are removed before applying an exponential estimate. No total
variation bound for M is assumed. The native anchor provides a
deterministic `Z_0<=z_0`, where `z_0` depends only on the inherited
initial bound, b, T and `C_M`.

## 2. Accumulate the favorable terms before taking exponentials

Let

    K_j=(lambda/(2 alpha)) h_j N_R(t_j,X_j,v_j)>=0,
    A_j=sum_(k<j) K_k+2b sum_(k<j) R_k,
    Y_j=Z_j+A_j.                                        (NEL3)

Here R is NBG's actual nonnegative post-flight Gaussian Bregman gap.
The letters A and K in this note denote ledger terms, not a new law
or original kernel. All sums contain only alive steps.

Let `Z_j^+` be the normalized fixed-reference height immediately after
the physical flight, before the Gaussian increment, and put

    Y_j^+=Z_j^++A_j+K_j.

NSE9, divided by alpha, gives

    Y_j^+ <= Y_j+C_0 h_j+C_1 b^(sigma/2)h_j Z_j^q
                         +err_j/alpha,
    q=1-sigma/2 in (0,1).                               (NEL4)

At each fixed classical field and localization, choose the mesh fine
enough that the uniform Taylor error satisfies
`|err_j|<=alpha h_j`. This is permitted by the existing mesh-before-
native order; it is not a uniform native derivative estimate.

For any fixed `kappa>0`, the elementary Young inequality gives a finite
constant `C_(sigma,C_1)` such that

    C_1 b^(sigma/2) y^q
        <=kappa y+C_(sigma,C_1)b kappa^(-q/(1-q)),
                                                     y>=0.

Since `0<=Z_j<=Y_j`, set

    a_0=C_0+1+C_(sigma,C_1)b kappa^(-q/(1-q)).

Then

    0<=Y_j^+ <= (1+kappa h_j)Y_j+a_0 h_j.               (NEL5)

Choose an active post-flight winner u_j before exposing xi_j. The
original maximizing comparison and (NEL2) give

    b|u_j-C_j|^2 <= D_j^+/alpha <= Z_j^+ <= Y_j^+.
                                                               (NEL6)

The exact NBG3 identity becomes

    Z_(j+1)=Z_j^+-2b(u_j-C_j) dot xi_j+b|xi_j|^2-2bR_j.

After the new favorable terms are added to A, this is the EXACT
identity

    Y_(j+1)=Y_j^+-2b(u_j-C_j) dot xi_j+b|xi_j|^2.         (NEL7)

Thus retaining curvature and Bregman work causes no exponential-loss
term. The favorable Bregman decrement cancels its accumulated entry.
All quantities `Y_j^+` and `u_j-C_j` are measurable before xi_j.

## 3. Exact conditional Gaussian Laplace calculation

For any eta>=0 with `4b eta h_j<1`, the Gaussian formula gives

    E[exp(eta Y_(j+1)) | pre-increment history]
       =exp(eta Y_j^+) (1-4b eta h_j)^(-d/2)
          exp[4 eta^2 b^2 h_j |u_j-C_j|^2
                                      /(1-4b eta h_j)]
       <= (1-4b eta h_j)^(-d/2)
          exp[eta Y_j^+/(1-4b eta h_j)].                (NEL8)

The inequality uses (NEL6). The expression on the right is finite.
The calculation uses the full fresh Gaussian law, including the last
exit-causing increment. Truncating that increment would invalidate
the displayed Gaussian equality and is not done.

Choose any `eta_0>0`, and put

    ell=kappa+4b eta_0,
    eta(t)=eta_0 exp(-ell t),
    k_0=eta_0(2a_0+4db).                                (NEL9)

Take a sufficiently fine mesh so `4b eta_0 h_j<=1/2`. The elementary
inequality

    eta(t+h)(1+kappa h)/(1-4b eta(t+h)h) <= eta(t)       (NEL10)

holds because `1+[kappa+4b eta(t)]h<=exp(ell h)`.
Also `-log(1-z)<=2z` for `0<=z<=1/2`. Combining (NEL5), (NEL8)
and (NEL10) gives

    E[exp(eta(t_(j+1))Y_(j+1)) | history at j]
       <= exp(k_0 h_j) exp(eta(t_j)Y_j).                (NEL11)

Consequently

    S_j=exp[eta(t_j)Y_j-k_0 t_j]                        (NEL12)

is a nonnegative supermartingale on the actual mesh. After stopping,
freeze Y; decreasing eta and increasing time then only decrease S.
No Markov property, unique maximizing selector, or differentiable
joint envelope has been assumed.

## 4. Uniform maximal tail and all exponential moments below its rate

At a first grid time with `Y_j>=L`, (NEL12) is at least
`exp[eta(T)L-k_0T]`. The nonnegative-supermartingale maximal inequality
therefore gives

    P(max_(j<=T) Y_j>=L)
       <= min(1, exp[eta_0 z_0+k_0T-eta(T)L]).           (NEL13)

For every `0<r<eta(T)`, integration of this tail yields

    E exp[r max_j Y_j]
       <=1+ r exp(eta_0 z_0+k_0T)/(eta(T)-r).            (NEL14)

These constants depend on b, T, the structural source constant,
dimension, sigma, the fixed deterministic maximum range and the
initial normalized height. They are independent of the native index,
the fixed receiving radius, the refining mesh and the admitted
localization in exactly the NSE order. A concrete choice is
`kappa=1/T`, `eta_0=1/(8bT)` for T>0, for which
`eta(T)=exp(-3/2)/(8bT)` and a_0 is the explicit finite quantity in
Section 2. No assertion uniform as b tends to zero or infinity is made.

In particular (NEL13)--(NEL14) simultaneously control

    sup_j D_j/alpha,
    (lambda/(2 alpha)) sum_alive h_j N_R,
    2b sum_alive R_j.                                   (NEL15)

This removes the extra height stop used in NWM for these moment
bounds. It also strengthens the ordinary source/center exit estimates:
the selected flight velocities satisfy, before the prescribed exit,

    |v_j-C_j|^2 <= Y_j/b.                               (NEL16)

Together with the Brownian center maximum, this gives exponential
tails for the square of the maximal selected velocity and of the
spatial displacement on a fixed horizon. These are bounds on this
actual selected law; they are not receiver estimates for a different
ballistic fan or a general convexified trajectory.

## 5. Limit order and the common-profile color-energy extension

First refine the mesh at each fixed field and localization, after
making the flight error at most `alpha h_j`. At fixed alpha, NSE's
local uniform convergence of envelopes and maxima permits the same
passage as in its original selected construction. For the full native
passage one may retain the scalar mark `Y_*=max_jY_j` jointly with the
position, center and velocity occupation. Its laws are tight by
(NEL13), and every retained limiting mark has (NEL13)--(NEL14), by
lower semicontinuity and then using a strictly smaller exponential
rate when uniform integrability is needed.

The mark dominates every lower-semicontinuous retained positive
ledger term. Finite receiving annuli are passed first, then their
radii are enlarged monotonically, as in NSE/NBG. Keeping one common
mark while diagonalizing the annuli retains the simultaneous bound.
No new rough Hessian-times-occupation product is identified. The
realized/compensator weak-work identification from NWM may also be
localized at a finite height and then the height localization removed
using (NEL13); this is distinct from identifying either with a rough
center Hessian evaluated along a path.

On the retained actual velocity occupation, (NEL16) gives
`|v-C_t|^2<=Y_*/b` for almost every time and almost every retained
velocity. Together with the continuous Brownian center path this
bounds the velocity support by one finite random ball on the whole
fixed horizon. It also gives a random Lipschitz bound for X. The
Brownian maximum and the exponential tail of Y_* allow source/center
localizations to be removed with exponentially small, rather than
only inverse-quadratic, exit bounds. The original classical-domain
and receiver-radius order is preserved when these localizations are
enlarged; no unbounded source is evaluated before its native domain
has been made large enough.

The same proof applies directly to NUP,
`native_overlap_union_profile_energy_ledger.md`, blob
`41c531a50b51b66026e944c381dbc97957c41284`. There the deterministic
reference is already `M=1`, and the normalized envelope is
`D=inf_v[U+b|v-c|^2]`. NUP11 supplies the larger nonnegative flight
entry

    K_j=h_j[(lambda/2)P_R(U_j)
                       +(lambda/alpha_j)E_R(W_j)].     (NEL17)

Use this K_j in (NEL3); no other part of the argument changes. The
source `a_j+epsilon_j` is bounded on the fixed horizon in the native
order. Thus normalized receiving curvature, current-color receiver
energy, and Gaussian Bregman work have simultaneous exponential
moments on the actual common-profile scheme, without an additional
height stop. Essential sources are passed at the actual selected
contacts exactly by NUP Section 3; no exceptional row value is used.

### The predictable physical-flight reselection gain is retained too

NTR, `native_overlap_transport_and_reselection_ledger.md`, blob
`af51c920e170693817f8f039c5a21ca936f14544`, retains the extra gain

    L_j=U(t_(j+1),X_j+h_j v_j,v_j)+b|v_j-C_j|^2
                       -D(t_(j+1),X_j+h_j v_j,C_j)>=0. (NEL17a)

This is the exact improvement of the post-flight minimum over the
old-velocity competitor. It is measurable before the fresh Gaussian
increment, although it need not be a quantity frozen at the beginning
of the physical flight. Write `D_j^+` for the displayed post-flight
minimum. At the old winner, the old-velocity competitor had value D_j.
Therefore its exact flight increment and NUP11 give

    D_j^+ + L_j + h_j[(lambda/2)P_R(U_j)
                         +(lambda/alpha_j)E_R(W_j)]
       <= D_j+(a_j+epsilon_j)h_j
                  +C b^(sigma/2)h_j D_j^q+err_j.       (NEL17b)

In the NUP version of (NEL3), now define K_j to be the sum of L_j
and the two nonnegative time-weighted receiving entries in (NEL17).
With A_j accumulating these K entries and the preceding Gaussian
work, set explicitly

    Y_j^+=D_j^++A_j+L_j
                   +h_j[(lambda/2)P_R(U_j)
                              +(lambda/alpha_j)E_R(W_j)]. (NEL17c)

Formula (NEL17b) proves the identical bound (NEL5). The new L_j
exactly compensates the favorable decrease from the old competitor
to the post-flight minimum. The Gaussian identity subsequently
compensates the distinct `2bR_j` decrement, just as in (NEL7).
Thus (NEL8)--(NEL14) remain unchanged with this larger positive ledger.
The cumulative flight-reselection gain has the same simultaneous
exponential bound as the other entries. No lower bound for L_j at a
color switch is asserted; a nearly tied branch change can have a
very small gain.

## 6. What this does and does not pay

If an event E for this SAME actual law has a separately proved lower
probability `P(E)>=p>0`, (NEL13) ensures that some positive-probability
part of E has the whole positive ledger at most

    [eta_0 z_0+k_0T+log(2/p)]/eta(T).                    (NEL18)

This is a logarithmic cost in an already established event
probability. It does not prove a lower probability for reaching a
small spatial ball, a common component of two occupations, or an
upper bound on the signed collision/mixed-flux debit in GSE. Those
geometric and signed-payment obligations remain open.
