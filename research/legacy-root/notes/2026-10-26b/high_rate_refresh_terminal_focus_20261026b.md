# A terminal focus survives arbitrarily fast velocity refresh

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary derivation; independent review requested.
This rules out a coefficient-uniform terminal comparison with a Gaussian
or another fixed uniformly integrable spatial reference. It does not
rule out a common part between two laws for the SAME coefficient, and
does not settle fixed-window spacetime occupation or the Holder target.

Inputs read completely: GSF `geometric_shell_focus_integrability_20261025c.md`,
Git `1e212dc58dc9425eef19c04ab04c1bd068d9f6f1`; and PAT
`reset_translation_positive_age_obstruction_20261026.md`.
The older RR refreshment calculation already gives a transport-distance
comparison to reset-only flights. The argument here explains why that
comparison cannot automatically be strengthened to terminal total variation,
even when EVERY velocity is refreshed, at a rate tending to infinity.

## HTF1. Circle input and uniform mixing from arbitrary incoming data

Fix d=1, 0<sigma<2 and strict contrast 0<lambda<Lambda. GSF1--3 construct
increment-even circle generators M_J with real increment kernels

    b_J(y,w)|w|^(-1-sigma),    lambda<=b_J<=Lambda,

constant for all sufficiently small increments (for each finite J), and
smooth invariant probabilities nu_J. There are structural constants
kappa>0, b>0, c>0 and an integer L>2 such that, for

    S_J(y)=-(1/J) sum_(i=1)^J cos(L^i y),

one has

    nu_J{S_J>b/2}>=kappa,
    Haar{S_J>b/4}<=exp(-cJ).                        (HTF1.1)

A uniform mixing estimate, not needed for PAT's invariant initial data,
follows from a finite reset channel. For w in [2pi,4pi], the real jump
density is at least c_*=lambda(4pi)^(-1-sigma). Remove the nonnegative
finite increment channel c_* 1_[2pi,4pi](w)dw. Modulo 2pi its endpoint
is exactly Haar, independently of the current point. Its rate is

    q_*=2pi c_*>0.

The remaining generator is still a Markov jump generator; only a finite
channel was removed, and the constant small-jump construction remains.
Use common Haar refreshes for two copies and, after the first one, use
the same remaining drivers. This constructs a coupling which has met
by the first rate-q_* refresh. Hence, with TV defined as sup over events,

    ||mu P_s^(J)-nu_J||_TV <= exp(-q_*s)             (HTF1.2)

for EVERY initial probability mu, uniformly in J. The subchannel need
not itself be increment-even; it is only an internal decomposition of
the unchanged even generator. The invariant probability is the one
already proved in GSF. Fix a structural S_0 large enough that
exp(-q_*S_0)<=kappa/8.

## HTF2. Fast whole-velocity refresh and a short final pulse

Fix a velocity radius R>0, a bounded symmetric receiving density H
supported in [-R/4,R/4] (for example its uniform density), and a
sufficiently small structural time T>0. Start from
the fixed point (X_0,V_0)=(0,0). In addition to ALL original velocity
jumps, independently refresh V to an H sample at Poisson rate gamma.
The original kinetic transport convention in this note is dX=V dt.

For gamma tending to infinity put

    h_gamma=min(T/2,gamma^(-2)),
    a_gamma=[h_gamma^(1+sigma)/((1+sigma)S_0)]^(1/sigma).

Before T-h_gamma use the constant original stable coefficient a_0 from
GSF. On the final interval define the ORIGINAL kernel by

    K_(gamma,J)(t,x,v,v+w)
      =b_J((x+(T-t)v)/a_gamma,(T-t)w/a_gamma)
                    |w|^(-1-sigma).               (HTF2.1)

At and after T set the coefficient back to a_0. These kernels are
increment-even and satisfy the original stable bounds everywhere.
For each finite gamma,J they have a positive constant-small-jump radius:
if b_J is constant for |z|<r_J, it suffices to take
|w|<a_gamma r_J/h_gamma. Thus they have the explicit actual SCI
construction, retaining infinite activity and every original jump.

Condition on the event of NO ADDED refresh in the last h_gamma units
of time. This event is independent of the original proposal drivers
and the earlier history, and its probability is exp(-gamma h_gamma).
During this interval the literal focus variable

    M_t=X_t+(T-t)V_t

has circle generator ((T-t)/a_gamma)^sigma M_J. Its total circle clock
is exactly S_0. Its incoming circle distribution can be arbitrary.
By (HTF1.2), at the terminal time, where M_T=X_T,

    P{S_J(X_T/a_gamma)>b/2}
      >= kappa-kappa/8-(1-exp(-gamma h_gamma)).     (HTF2.2)

This estimate does not require an invariant or coefficient-dependent
initial phase distribution. The conditional argument uses an independent
ADDED reset clock, not conditioning on future accepted original jumps.

## HTF3. Killing and a genuine finite-channel likelihood scope

Stop at the first velocity exit from (-R,R), retaining its overshoot
record, and use the deterministic horizon T. Before that exit the
position satisfies |X_t|<=RT. Choose T so that RT<1/4.

The usual even-kernel martingale split is uniform in gamma and J.
Split original jumps at R/8. Their large-jump probability by time T is
at most C T R^(-sigma). The accumulated compensated original small-jump
martingale M^small has

    E sup_(t<=T)|M_t^small|^2 <= C T R^(2-sigma).

On the event of no large original jump and sup|M^small|<=R/8, every
interval after an added refresh has velocity
U+M_t^small-M_(refresh)^small, with |U|<=R/4. Thus |V|<=R/2 throughout.
The initial interval has the same bound with initial velocity zero.
Consequently the velocity-exit probability is at most C T R^(-sigma),
independently of the number of added refreshes. Fix T still smaller so
that this is at most kappa/8.

For the probability estimate one may construct the global refreshed
process and subtract its exit event. Its restriction before exit is
exactly the stopped process. The stopped added channel has a genuine
original subchannel qH: on |v|<R and
|u|<=R/4, the lower bound on K permits one fixed q>0 with qH(du)<=Kdu.
The PEM finite-channel likelihood therefore applies at every finite
gamma. No fixed global subchannel is asserted at arbitrarily large v;
after death the added rate is zero.

For all sufficiently large gamma, gamma h_gamma<=kappa/8. Combining
the three losses yields

    P{S_J(X_T/a_gamma)>b/2, alive at T}>=kappa/2.   (HTF3.1)

This is a positive mass of the LIVE spatial terminal sublaw. Absorbing
records do not enter the concentration set or the comparison below.

## HTF4. Endpoint total variation cannot follow from a weak reset limit

Set

    E_(gamma,J)={x in [-1/4,1/4]:
                            S_J(x/a_gamma)>b/2}.

For a_gamma<=1, covering the fixed interval by complete spatial periods
and using (HTF1.1) gives

    |E_(gamma,J)|<=C exp(-cJ),
    P{X_T in E_(gamma,J), alive}>=kappa/2.          (HTF4.1)

In particular the terminal spatial laws are not uniformly integrable,
even with gamma tending to infinity and with a fixed point start.
On the natural reset diffusion scale Y=sqrt(gamma)X_T, choose J=J_gamma
so that sqrt(gamma)exp(-cJ_gamma)->0. The sets
sqrt(gamma)E_(gamma,J_gamma) then have vanishing Lebesgue measure but
retain mass at least kappa/2. Any fixed nondegenerate Gaussian law assigns them mass
tending to zero. The same holds for any family of reference densities
which is uniformly integrable on the rescaled line. Thus the variation
distance to such references stays bounded below by kappa/2-o(1).

The construction allows arbitrary large finite gamma. It can in
particular be synchronized with PEM's permitted growing-rate scale;
there is no near-extremal solution or predictor attached to these laws.
The claimed obstruction is therefore to a COEFFICIENT-UNIFORM LAW
COMPARISON shortcut, not to PEM's solution-specific energy transfer.

## Exact surviving obligation

The final pulse has duration h_gamma tending to zero. Its concentration
does not supply a fixed positive spacetime-occupation mass on a vanishing
set. Fixed-window occupation comparison remains open. Moreover, both
initial populations for the same coefficient may be concentrated on the
SAME microscopic set: (HTF1.2) itself is a mixing mechanism. This argument
does not refute a coefficient-dependent common minorizing measure or a
solution-specific overlap proof. It excludes replacing those obligations
by endpoint TV convergence to the reset-only Gaussian shape.
