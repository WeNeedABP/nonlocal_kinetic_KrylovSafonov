# Singular occupation, fresh receivers, and the exact right-trace obligation

Date: 2026-10-28. Author: /root/late_target_audit.
Status: checked elementary reduction and failed direct-decay probe;
no exclusion of singular occupation or of the LSP tag is asserted.

## SRT1. A common singular carrier and its velocity constraint

Take one actual law satisfying PSH, with its time-retaining position
occupation mu and phase occupation rho. Let S be a Borel Lebesgue-null
carrier of mu_s such that mu_ac(S)=0. PSH gives a Borel affine hyperplane
H(z)={v:n(z).v=c(z)} at mu_s-almost every z=(t,x), with |n|=1, and

    integral 1_S(t,X_t) 1_{V_t notin H(t,X_t)} dt=0

almost surely. Versions on the mu-null exceptional set can be fixed
arbitrarily. In d=1 H(z) is the single conditional velocity b(z).

Any probability law equivalent to the original terminal path law has
an equivalent phase occupation, hence equivalent projected occupation.
Its singular carrier can be chosen to be the SAME S. On S its conditional
velocity law is supported on the SAME H, since the displayed zero event
is preserved. In particular FGR's finite absolute-velocity resets do not
permit choosing a new unrelated singular graph for each reset law.

## SRT2. Exact receiver escape at a marked event

Under an equivalent FGR law with reset intensity q gamma(u)du dt,
let N^R be its genuine receiving reset measure. Since X is continuous
and adapted, (t,X_t) is predictable. The processes

    1_S(t,X_t), n(t,X_t), c(t,X_t)

are therefore predictable (up to the usual completion). Compensating
with this past-measurable information gives

    E integral 1_S(t,X_t) 1_{u in H(t,X_t)} N^R(dt,du)
       =q integral E[1_S(t,X_t)] dt integral_H gamma(u)du=0,

where the inner integral depends on the displayed base. Every proper
affine hyperplane has Lebesgue measure zero, so the equality is exact.
Thus every reset born at S has POST-reset velocity outside H at its
birth point, almost surely. The expected number of such births is

    q mu_Q(S).

The same conclusion holds for any finite annular channel whose receiving
mark has a density, including a channel split from the original stable
kernel. No Markov property, weak uniqueness or original phase density is
used.

The pre-reset velocity is in H at these births as well. Indeed the
ordinary occupation constraint remains true with V_(t-) in place of V_t,
and this is a predictable process. Its zero dt expectation is therefore
also zero when integrated against a bounded deterministic-rate reset
count. This does NOT identify the post-reset trace with the ordinary
time occupation constraint.

## SRT3. Why the proposed infinite-rate singular-mass argument is not paid

The tempting step is: each off-hyperplane receiver immediately leaves
S, so a finite channel of rate q removes singular mass at rate q; let
q tend to infinity. SRT2 proves only an assertion at the countably many
reset instants. At those instants X has not jumped and (t,X_t) is still
in S. The violation of H is therefore an allowed exceptional time for
an occupation statement. A Borel H need have no right trace along the
new outgoing trajectory. Right continuity of V does not repair the
missing trace of H(t,X_t).

Even if one could prove that a receiver spends a positive interval
outside S, a balance for mu_s would still require control of inflow
from the complementary occupation. Restricting a normal current or a
forward equation to a Borel singular carrier is not conservative.
The divergence of an absolutely continuous transport current can itself
have a singular part. Thus the source produced by the regular component
can cancel the apparent singular loss. The previously saved finite-jump
branching examples exhibit this exact mechanism, and PSH/PWI do not
supply a quantitative bound on that inflow.

A useful sufficient hypothesis for a direct channel proof is the following
actual-population property, stated without claiming it:

    For every finite split channel and every predictable receiving
    population born on S with an AC velocity mark, its subsequent
    time-retaining spatial occupation is absolutely continuous,
    including the full residual evolution before the next channel reset.

Here is a precise sufficient implementation on ONE unchanged law P.
For each q choose an even finite channel J_q<=K of total mass q.
This is possible with arbitrarily large q by using smaller stable
annuli and the lower bound. Mark that channel on the same law, let
T_q be its first event, and assume that

    nu_q(E)=E_P integral_(T_q)^T 1_E(t,X_t)dt

is absolutely continuous in spacetime. This is the actual post-first-
receiver population, with ALL subsequent jumps retained; it is not an
independently selected forward solution. Then for every t0>0,

    mu(S intersect {t>=t0})
       <=integral_(t0)^T P(T_q>t)dt
       <=T exp(-q t0).

There is also a stronger measure-level identity, valid without any
absolute-continuity premise:

    0<=mu-nu_q,
    ||mu-nu_q||_TV=E min(T,T_q)=(1-exp(-qT))/q <=1/q.

The marked count has deterministic compensator q dt, so its first-event
survival is exp(-qt). Hence these ACTUAL post-first-receiver occupations
approximate the same original occupation in total variation, not merely
weakly. If each nu_q is AC, its TV limit mu is AC. More generally it
suffices that the singular mass of nu_q tends to zero. No density bound
or common uniform-integrability modulus is needed for this single-law
AC conclusion. This does not produce cross-tag overlap.
This is a rigorous CONDITIONAL implication, with no separate singular
inflow estimate needed: absolute continuity of the WHOLE post-first-
receiver population already includes that interface. Establishing it
is exactly the unpaid assertion. Applying the reasoning to DIFFERENT
FGR equivalent laws instead would not suffice, because their singular
masses and equivalence constants vary with q.

This receiver-population premise is stronger than the terminal
small-ball/Fourier-capacity estimates. Its uniform version is not proved
by finite-interlacing crossing densities: their bounds deteriorate with
the cutoff, and the actual residual has infinitely many small jumps.

## SRT4. The large-reset weak-limit alternative reaches the same interface

FGR permits any finite q and any Gaussian receiving variance after LSP's
exact label has been obtained. FSD already treats rate q and variance q,
compares the actual spatial law with the free-reset reference, and pays
its full original stable component. The inherited bound is

    ||mu_q*gamma_r - mubar_q*gamma_r||_TV
       <=C[q^(-sigma)+q^(-1-sigma)r^(-sigma)].

CPO obtains positive observed binary overlap at
r=L q^(-1-1/sigma), with one sufficiently large fixed L. The free limit
is diffusive. Merely taking q to infinity therefore adds no new closure:
zero-noise label visibility for each fixed equivalent law is not a
uniform trace at that varying radius. The same fixed Borel label can
be discontinuous on all approximating occupations.

This probe consequently does not improve FSD/CPO or prove a new
homogenization theorem. It records that the singular-hyperplane argument
and the fast-reset argument both require a source-sensitive right trace
or occupation-uniformity estimate; neither can bypass it by choosing
an arbitrarily large but finite receiving rate.

Dependencies inspected in full: launch_message.txt; LSP; PSH; PWI;
FGR, FSD and CPO at the task branch; VRA and its finite-branching scope.
The complete unrestricted target remains unresolved.
