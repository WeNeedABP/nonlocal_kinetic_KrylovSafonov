# The actual-solution harmonic replacement also pays exiting velocity jumps

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: auxiliary extension, author checked; independent review requested.
Input: SHR `stopped_solution_harmonic_replacement_20261026b.md`, frozen
`3a323ed3b558b650cb8e8d0b0767e724479b4069`, and the audited PFG/PEM
predictable jump and moment arguments. No overlap theorem is asserted.

Use SHR's physical X'=-V, common geometric stopping region, common cap
T, and terminal observable Phi equal to the ACTUAL original solution
at the cap or its retained actual exit. Put h_r=E_(r,w)Phi(W_T).

For an alive source (x,v), define the receiving extension on velocities u
by

    hbar_r(x,u)=h_r(x,u)                   if (x,u) remains live,
               f(t_*-r,x,u)              if the velocity jump exits.

The stopping rule here is the common deterministic geometric rule of
SHR. A velocity jump does not move x; all such exit positions remain
inside the original spatial strip, and f is defined for all receiving
velocities. Arbitrary extra history-dependent stopping flags would need
their own receiving-state formulation and are not included in this
phase-only definition.

At an interior original velocity jump, PFG's representative gives
Delta M=h_r(x,u)-h_r(x,v). At an EXITING velocity jump, the new state
is an absorbing record and its posterior potential is exactly

    M_post=Phi(record)=f(t_*-r,x,u).

In particular this value is independent of the recorded prestate and
mark once the physical time and postphase are fixed. The predictable
prevalue is still h_r(x,v). Consequently EVERY alive-source original
velocity jump, including the killing jump, satisfies

    Delta M=hbar_r(x,u)-h_r(x,v).                     (HEX1)

Prove this first at finite physical annuli using the predictable
prevalue equality and strong Markov postvalue, then exhaust the annuli.
It follows by nonnegative compensation that

    A_full=int_(birth)^T 1_(live before r)
       int_(all u) K_r(x,v,u-v)
                    |hbar_r(x,u)-h_r(x,v)|^2 du dr

is the predictable compensator of the squared martingale jumps caused
by all original velocity jumps before or at geometric exit. Thus
A_full is dominated pathwise by the full predictable bracket of M.
Nonjump exits or other variation only add nonnegative bracket outside
this velocity-jump form.

For every stopping time tau between birth and T, compensation after
tau and bounded martingale variance give

    E[A_full(T)-A_full(tau)|F_tau]
      <=E[(M_T-M_tau)^2|F_tau]
      <=M_tau(1-M_tau)<=min(1/4,F_tau),              (HEX2)

where F=|I-M| for a binary initially known label I. Both sides vanish
after absorption. Put e=E F_birth. The exact same moment bounds as
in SHR/PEM now hold for A_full:

    E A_full<=e,
    E A_full^n<=n!4^(1-n)e,  n>=1,
    E[exp(theta A_full)-1]<=theta e/(1-theta/4), 0<=theta<4. (HEX3)

For a random birth the estimates hold conditionally at birth and then
after averaging. Genuine finite-channel likelihood transfer therefore
also applies to this FULL alive-source energy, with exactly PEM's
constants and growing-rate tradeoff.

This differs from the canonical-posterior exit record in SPE: that
record can preserve source information in its terminal posterior, so
its postvalue need not be a common function of postphase alone. SHR's
actual-solution terminal observable supplies that stronger property.

There is also a common observation allowed OUTSIDE the velocity core.
Let H be any common bounded probability density with fixed compact
velocity support, possibly outside the live core. Since the source
velocities lie in a bounded core, the original stable lower bound
supplies q>0 such that qH(u)<=K_r(x,v,u-v). At an alive source, sample
U from H and observe only (r,x,U). Use the common predictor
hbar_r(x,U). If U exits, this is the actual terminal record value;
discarding the old prestate/mark from this observation loses nothing
needed to evaluate that predictor. No future continuation is launched
from the resulting dead state.

For two raw conditional branch occupations mu_i on the SAME deterministic
physical-time window J, let c_i bound their uniform-time original-label
error (with any birth indicator) and let e_i^full bound A_full. Then

    integral E_H |I-hbar_r(x,U)|^2 d(occupation_i)
                           <=2|J|c_i+2q^(-1)e_i^full. (HEX4)

Indeed use the square triangle inequality, |I-h|^2<=|I-h|, and
qH<=K in the FULL jump form. The post-observation branch laws are
mu_i(dr,dx)H(u)du, so their optimal binary posterior depends only on
(r,x), regardless of whether U lies inside or outside the core.
Exactly SHR4's equally weighted Bayes-variance calculation gives

    ||mu_0 wedge mu_1||
       <=4[|J|(c_0+c_1)+q^(-1)(e_0^full+e_1^full)]. (HEX5)

This is a common PROJECTION of a one-step observation of alive sources.
It does not claim that the full exiting records, which also contain
their old prestates, have equal conditional laws. The common phase
predictor is what permits the explicit coarser observation.

The extension retains the actual nonlocal exterior value and pays the
killing jump. It does not restart dead paths, continue a descendant
outside the original PDE core, or assert a velocity PDE for hbar
outside the live region. No positive overlap lower bound or target
Holder conclusion is supplied.
