# A source-specific exclusion of occupation on regular curves

Date: 2026-10-26. Author: `/root/flatness_all_dimensions`.
Status: written auxiliary proof, author checked; independent review requested.
This is a restricted occupation lemma, not singular-part locality and not
a target Holder estimate. It may also follow from suitable ordinary
nondegenerate velocity occupation estimates; the argument below is direct.

Write sigma=2s in (0,2) and work in dimension one. Consider an actual
cadlag velocity martingale V, with a predictable live indicator, whose
retained jump compensator is

    1_live K_t(w) 1_{|w|<=R_*} dw dt,
    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma),
    K_t(w)=K_t(-w).

After death V is frozen. Ordinary bounded comparison stops may likewise
be followed by freezing, retaining their stopping jump. These are the
completed-path conventions of CCR. The argument also applies to an
actual full stable jump process by separating all jumps above the scale
used below. No Markov property or regular dependence of K on the base
is required. Fix a finite time horizon T.

## SEC1. Conditional small-scale persistence

For every bounded stopping time S and every sufficiently small r,

    P(sup_(0<=u<=h) |V_(S+u)-V_S|>=r/4 |F_S)
        <=C h r^(-sigma).                            (SEC1.1)

Indeed jumps larger than r/16 have conditional expected count at most
C h r^(-sigma). Below r/16 the compensated martingale has conditional
quadratic variation at most C h r^(2-sigma), so Doob's inequality gives
the same bound. The compensator drift of the separated larger jumps
vanishes by increment evenness. Freezing does not increase either bound.
Thus for h_r=c r^sigma, with structural c small enough, the probability
of the displayed oscillation being less than r/4 is at least 1/2.

## SEC2. Zero occupation at compatible deterministic moving levels

Let c(t) be a deterministic continuous velocity target on [0,T]. Assume
one of the following:

1. c is constant;
2. |c(t+h)-c(t)|<=H h^beta for some beta in (0,1] with sigma beta>=1;
3. c is monotone.

Then

    E integral_0^T 1_live 1_{V_t=c(t)} dt=0.          (SEC2.1)

For case 2 choose the constant in h_r=c_0 r^sigma small enough that
H h_r^beta<=r/4 for r<=1. In cases 1 and 2 count jumps from the target
with r<|Delta V|<=2r. In case 3, if c is nondecreasing, count only
-2r<=Delta V<-r; if c is nonincreasing, count only r<Delta V<=2r.
Each chosen receiving annulus has intensity at least c_1 r^(-sigma)
at every live source with V_-=c(t).

A counted jump at S starts strictly away from the target. Let D_S be
the time until the next occurrence of V_u=c(u) OR V_(u-)=c(u), capped
at T, minus S. One can equivalently use the first return to closed
shrinking neighborhoods and pass to the limit. Distinct counted launches
have disjoint intervals (S,S+D_S): a later counted launch requires its
pre-jump value to be on the target and so cannot lie inside such an
interval. This remains true when intervals from different jump-size
annuli are considered together.

If S<=T/2 and h_r<=T/2, SEC1.1 gives

    E[min(D_S,h_r)|F_S]>=h_r/2.                      (SEC2.2)

For cases 1--2, the initial distance is at least r, the subsequent
velocity oscillation is at most r/4, and the target displacement is at
most r/4. For case 3, the selected jump is opposite to the future
monotone movement of c, so the target cannot reduce the initial signed
separation on the SEC1 good event. The same separation holds for left
limits and prevents any counted return.

Take disjoint dyadic annuli r_n<|w|<=2r_n with r_n decreasing to zero.
Let N_n count their selected launches before T/2. Their finite-rate
compensator gives, with

    A=E integral_0^(T/2) 1_live 1_{V_t=c(t)} dt,

the lower bound E N_n>=c_1 r_n^(-sigma) A. Cadlag jumps affect no
Lebesgue occupation time, so the use of V_- in this compensator does
not alter A. Enumerating the finite-rate launches by stopping times
and using SEC2.2, disjointness and Tonelli imply for every large finite N

    T >= sum_(n=n0)^N E sum_(S in annulus n) min(D_S,h_(r_n))
      >= c_2 sum_(n=n0)^N r_n^sigma E N_n
      >= c_3 (N-n0+1) A.

Let N tend to infinity to obtain A=0. Apply the same argument on
successive subintervals, or first use any terminal time below T, to
obtain SEC2.1 on the full open horizon. Endpoints have zero time measure.
The same proof works for a deterministic cadlag monotone target: its
countably many deterministic discontinuity times have no original jumps
almost surely and no Lebesgue time mass. Continuity is enough for all
applications stated below.

## SEC3. Consequence for specified spacetime graphs

Let X be the actual kinetic position with X'=V; for the repository's
backward convention X'=-V, reverse the sign of c below. If a deterministic
absolutely continuous graph gamma has derivative c almost everywhere,
then pathwise

    V_t=c(t) for almost every t with X_t=gamma(t).

This is the elementary locality of the derivative of the absolutely
continuous function X-gamma on its zero set. SEC2 therefore gives

    E integral_0^T 1_live 1_{X_t=gamma(t)} dt=0.      (SEC3.1)

In particular the live projected occupation gives zero mass to every
fixed affine graph. For sigma>=1 it gives zero mass to every fixed C2
graph on compact time intervals, since its velocity target is Lipschitz.
More generally C^(1,beta) graphs are admitted when sigma beta>=1.
For every sigma>0, fixed C1 convex or concave graphs are also admitted,
because their derivatives are monotone. Countable unions of any of these
specified graphs retain zero live occupation.

The completed dead free-flight component is allowed to charge these
graphs; SEC3.1 intentionally asserts only zero LIVE occupation. General
spacetime-Lebesgue-singular measures need not be supported on countably
many graphs of the classes above. Nor is the monokinetic singular part
of the current automatically known to have such a cover. An arbitrary
random target u following the same velocity noise is excluded: SEC1's
separation from a deterministic controlled-modulus target would then
fail. Thus this lemma does not justify restricting the full current
identities to the singular part, a chain rule there, or the missing
completed-current rigidity statement CCR4.

## Relation to the current route

The completed-path setup and the current-locality gap are those of
`completed_current_rigidity_interface_20261025.md`. SEC uses the actual
retained jump law and its upper/lower bounds, not merely a generic cone
condition or source-free mass current. This distinguishes it from
deterministic capture constructions with singular merger sources. Its
limited positive conclusion leaves the general singular-support problem
open rather than replacing that problem by a regular-curve assumption.
