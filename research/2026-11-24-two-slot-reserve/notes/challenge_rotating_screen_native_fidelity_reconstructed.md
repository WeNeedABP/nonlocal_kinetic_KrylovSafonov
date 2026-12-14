# Reconstructed rotating-screen native fidelity proof

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **RSH38-R**, reconstruction version 1.
Status: complete newly written proof; independent reconstruction audit
requested. This is NOT an exact-byte recovery of the original RSH38 file.

## 1. Recovery provenance and precise scope

The original note was
`notes/challenge_rotating_screen_native_fidelity.md`, exact local Git blob
`05fec1305fd6a28c0be26d8963bd4a61f4a6e362`. It had a recorded independent audit at
`notes/transfer_audit_rotating_screen_native_fidelity.md`, identifier
`5efe14b7cd92d2ae53567d49f08b1709e5d38785`, whose reported verdict was
NO_GAP_FOUND in its declared conditional-history scope. That audit's
original bytes are ALSO unrecovered; this is historical provenance,
not currently available audit evidence for the present reconstruction. The execution environment became
unavailable before that original source had been pushed. Neither author
nor auditor retained its complete byte sequence after context compaction.

This file reconstructs the mathematical argument afresh from the retained
definitions, calculations and audit findings. Its content and hash are
new. It does not purport to be the missing original object.

The separate fixed-neighborhood and natural-observer extension RSE38
WAS recovered exactly:
`notes/challenge_rotating_screen_fixed_neighborhood_and_natural_observer.md`,
blob `1536fee116c7cc98067c873ef4e3fd828b98f2de`. Its recorded independent-audit identifier is
`notes/transfer_audit_rotating_screen_fixed_neighborhood_and_natural_observer.md`,
blob `0424a3c9a62708f9a54208265019a44b4fe898d3`; the recovery manifest
records that audit's separate availability status.

The result below concerns a genuine bounded predictable even jump law
over a positive normalized-age interval, original labeled source
fidelity, and specified terminal zero collars. It is not a generic
time-jet obstruction and does not assert that every rare-patch geometry
has the same cost. Localized two-dimensional patches later evade the
wide-tangential-strip mechanism; their separate RPH/RPF proofs remain
unchanged.

## 2. Exact kinetic normalization and the rotating physical direction

Adopt the repository's free-coordinate physical direction L_t=(t,1)
in one kinetic dimension. Fix a reference time t0, an observer terminal
T>t0, and tau0=T-t0. Put sigma=2s, m=2/sigma and beta=sigma/2.

For the actual observer covariance

    Gamma_t=eta A int_t^T (T-r)^(m-1) L_r L_r^T dr,

first use the fixed affine phase coordinates (X,V)=(x-t0 v,v).
There the physical direction at r=t0+tau0 u is (tau0 u,1), and
the covariance at t0 is

    eta A tau0^m *
    [[2 tau0^2/[m(m+1)(m+2)], tau0/[m(m+1)]],
     [tau0/[m(m+1)],           1/m]].

This follows from the three elementary beta integrals
int_0^1 u^j(1-u)^(m-1)du for j=0,1,2. Define

    Q(X,V)=(
       V-(m+2)X/(2tau0),
       sqrt(m(m+2))X/(2tau0)),
    p0=eta A tau0^m/[2(m+1)].

The covariance of Q is exactly p0 times the two-dimensional identity:
the first component is the Schur-complement coordinate, and the
second has the same variance with zero cross covariance.

Divide Q by

    r_v=sqrt(p0/p).

Then the actual observer covariance at t0 is p times the identity.
A physical velocity mark w=r_v h, occurring at the actual time
t=t0+tau0 u, gives the increment

    h l(u), l(u)=(
      1-(m+2)u/2,
      sqrt(m(m+2))u/2).                              (1)

The direction is NOT frozen at u=0. Its second component is nonzero
on every fixed past subinterval bounded away from zero.

For the enhanced rule eta=pk,

    r_v=sqrt[Ak/(2(m+1))] tau0^(1/sigma),
    epsilon=tau0 r_v^(-sigma)
           =[2(m+1)/A]^beta k^(-beta).                (2)

Thus the normalized native generator has activity epsilon. This factor
comes from dt=tau0 du and the stable scaling of the physical mark
measure; it is independent of tau0. For the natural rule eta=p the
same calculation removes k from (2), and epsilon is a fixed positive
structural constant. These are statements about the actual kinetic
clock, not an independently chosen observation or jump experiment.

## 3. Actual law, original source budget, and the specified terminal collars

Fix theta>0 and use the interval u in [-theta,0]. Consider the full
stable jump law with generator

    A_q=partial_u+epsilon int q(u,Z_(u-),h)
                       [shift by h l(u)] nu_sigma(dh),

in the usual even compensated/principal-value convention, where

    0<q_min<=q<=q_max, q(u,z,h)=q(u,z,-h).             (3)

The row may depend on the full available past; no regularity in its
sending phase is assumed. A common row transports both original labels.
The law is realized by a Poisson proposal measure of intensity

    epsilon du nu_sigma(dh) da, 0<=a<=q_max,

accepting a proposal when a<=q. Every proposal with a<=q_min is
automatically accepted. These guaranteed proposals are called base
proposals below. The same estimates hold on legal approximating annuli
and pass to weak limits using bounded continuous terminal minorants.

Assume at the initial time the label0 cohort contains a mass w at

    z_r=(0,2),

and the label1 cohort contains a mass at least c_common>0 at

    z_c=(0,0).

Other original mass is permitted and need not be discarded. Let M be
the total original mass, bounded by a fixed structural constant.

Let the genuine smooth native fields satisfy 0<=v_i<=1 and the global
one-sided source inequalities

    A_q v_i>=-F(u), F>=0.                            (4)

A stronger native full-J/birth inequality implies (4), but no such
stronger inequality is needed for this lower bound. Define the ACTUAL
initial own-fidelity plus forcing budget

    B_native=sum_i int[1-v_i(-theta,z)]dmu_i(-theta,z)
                                +M int_(-theta)^0 F(u)du.      (5)

Dynkin on these same original labels gives

    sum_i int[1-v_i(0,z)]dmu_i(0,z)<=B_native.         (6)

Fix d_*>0 and a tangential collar |X|<=R_*. At the terminal time assume

    v1(0,X,Y)=0 if |Y-2|<=rho and |X|<=R_*,
    v0(0,X,Y)=0 if 2rho<=|Y-2|<=d_* and |X|<=R_*.    (7)

The collar R_* is chosen larger than the structural tangential landing
range used below, and rho is sufficiently small compared with d_*.
These are TRUE receiving zero sets. Values outside them may be arbitrary
in [0,1]. Nothing is obtained by replacing those tails by a constant.

The theorem is that for all sufficiently small epsilon and rho, with
constants depending only on the declared structural data,

    B_native>=c min(w, epsilon w^(1/(sigma+1))).      (8)

It is a conditional geometric lower bound: its initial masses, final
collars and actual source history are material hypotheses.

## 4. Conditional small-noise control after fixing the large PROPOSALS

Write l=(l_x,l_y). Choose a fixed early subinterval

    J=[-theta,-theta/2].

There are positive structural constants b0,b1 with
b0<=|l_y(u)|<=b1 on J, and |l(u)| is bounded on the whole interval.
The ratio |l_x/l_y| is bounded on J as well.

Fix a symmetric physical mark cutoff r>0. Large proposals are those
with |h|>=r. Their total intensity is at most

    C epsilon r^(-sigma).                           (9)

Let M_r be the compensated sum of the accepted smaller proposals,
including their true directions l(u). Sending-source evenness makes
the compensation vanish on symmetric annuli, and gives

    E|M_r|^2<=C epsilon r^(2-sigma).                 (10)

The same bound holds CONDITIONALLY after fixing the entire exogenous
large-proposal path and any independent initial randomness. The
small-proposal Poisson measure is independent of the large-proposal
measure. For a fixed large path, the actual acceptance coefficient
is still a predictable function of the small past and the fixed large
past, is still even in h, and has the same upper bound q_max.
The usual compensated-martingale isometry therefore proves (10)
under that conditioning.

This conditioning is on the original large PROPOSALS, not on their
accepted subset and not on a future small-noise event. Conditioning on
an adaptively accepted large path would not justify this argument.

For any measurable base-proposal window W contained in |h|>=r, the
event that there is exactly one large proposal, and it lies in W
with a<=q_min, has probability

    epsilon q_min int_W du nu_sigma(dh)
                      *exp(-Lambda_r),             (11)

where Lambda_r is the total large PROPOSAL intensity. On that event
the unique large proposal is certainly accepted. Equation (10) can
then be used uniformly for the remaining small noise. All other
physical jumps still belong to the original full law; (11) merely
selects an event of that law.

## 5. Rare escape when rho exceeds the native noise scale

First suppose

    rho>=C0 epsilon^(1/sigma),                      (12)

where C0 is a sufficiently large fixed constant. Choose the cutoff
r=c_r rho with a sufficiently small fixed c_r. Then the exponent in
(11) is bounded and can be made uniformly small through the choice
of C0. Conditional Chebyshev from (10) gives

    P(|M_r|>rho/4 | large proposal path)
                           <=C epsilon rho^(-sigma)<=1/4.     (13)

For a rare source at (0,2), choose the base-proposal window with u in J
and

    -l_y(u)h in [4rho,5rho].

Here h is positive because l_y is negative on J. Its physical mark
lies in a structural annulus of size rho, so

    int_W du nu_sigma(dh) is comparable to rho^(-sigma).
                                                               (14)

Choose c_r below the lower edge of that annulus. On the event (11)
and |M_r|<=rho/4, the final normal displacement away from Y=2 lies
between 15rho/4 and 21rho/4. It is therefore outside the inner rare
strip and inside the TRUE zero annulus of v0, for all sufficiently
small rho. Its tangential displacement is bounded by C rho and lies
inside the declared collar.

Thus a rare labeled particle reaches a region where its own feature
is zero with probability at least

    c epsilon rho^(-sigma).                        (15)

Multiplying by the ORIGINAL rare mass w gives a terminal own-fidelity
loss at least c w epsilon rho^(-sigma). No mass is reweighted by an
observer posterior.

## 6. Common arrival in the rare strip

Still assume (12) and use the same cutoff r=c_r rho. For the common
source (0,0), choose the base-proposal window with u in J and

    l_y(u)h in [2-rho/4,2+rho/4].

These h are negative and stay in a fixed annulus bounded away from zero.
The width of the h-window is comparable to rho, uniformly in u.
Therefore

    int_W du nu_sigma(dh) is comparable to rho.       (16)

There is a fixed bound on its tangential landing position:
|l_x h|<=C_J. Take R_*>2C_J+2; this is the structural collar size
required in (7). On the event (11) and |M_r|<=rho/4, the terminal point
has |Y-2|<=rho/2 and remains inside |X|<=R_*.

It follows that a common labeled particle loses its own v1 completely
with probability at least

    c epsilon rho.                                  (17)

The common initial mass is bounded below by c_common. Summing the
separate label expectations from (15) and (17), and using (6), yields

    B_native>=c epsilon[w rho^(-sigma)+rho]
                   whenever rho>=C0 epsilon^(1/sigma).         (18)

The two events need not occur simultaneously on one sample path.
They are lower bounds on the two original labeled expectation terms.

## 7. Rare escape below the native noise scale

If rho<C0 epsilon^(1/sigma), put r_*=R epsilon^(1/sigma) with a
sufficiently large fixed R>C0. Repeat the rare event above with
normal displacement in [4r_*,5r_*] and cutoff c_r r_*.

Its total large-proposal activity is C R^(-sigma). Its base window
has intensity comparable to R^(-sigma), a fixed positive number.
By choosing R large, the conditional small-noise probability of
exceeding r_*/4 is at most 1/4. The no-other-large-proposal probability
is bounded below structurally.

The final displacement is larger than 2rho, while for sufficiently
small epsilon it is less than d_* and its tangential component is
inside the true collar. Thus the rare particle reaches the v0 zero
annulus with a fixed positive probability, giving

    B_native>=c w
                    if rho<C0 epsilon^(1/sigma).               (19)

No assumption that the accepted small jumps are independent is made;
the conditional predictable-martingale bound in Section 4 is what
controls them.

For rho satisfying (12), minimizing the elementary expression in (18)
over all positive rho gives

    w rho^(-sigma)+rho>=c_sigma w^(1/(sigma+1)).

Combining this with (19) proves (8).

## 8. Consequences at the actual enhanced clock

For the rare/common calibration w=1/k and the exact enhanced activity
epsilon=C_*k^(-beta) from (2), inequality (8) reads

    B_native>=c min[k^(-1),k^(-beta-1/(sigma+1))].     (20)

Since

    beta+1/(sigma+1)-1
                   =sigma(sigma-1)/[2(sigma+1)],

the consequences are precise:

- If 0<sigma<=1, the lower bound is c/k. It is incompatible with an
  original budget O(1/H) when H/k tends to infinity.
- If 1<sigma<2 and H=k^h, such a budget requires
  h<=beta+1/(sigma+1). Equivalently, for k=p^(-a), H=p^(-b), it requires
  b/a<=beta+1/(sigma+1). This is a necessary condition for the specified
  slab geometry, not a sufficient construction.

These conclusions concern a fixed positive normalized-age interval
and the exact rotating physical map. A purely instantaneous Gaussian
screen does not establish that its source population satisfies these
history and collar hypotheses.

The localized-patch reference construction RPH/RPF has a different
common-arrival geometry. A two-dimensional small patch supplies an
extra target-area factor, whereas the wide tangential slab in (7)
has the one-dimensional window (16). Thus those later cheap patch
histories do not contradict (20).

## 9. Direct natural-observer calibration

For eta=p the normalized activity in (2) is a fixed positive constant
epsilon_* depending only on the structural observer amplitude and sigma.
The following direct rare event is enough, for rho tending to zero.

Choose a fixed d0>0 so small that 3d0<d_* and
3d0 max_(u in J)|l_x(u)/l_y(u)|<R_*/2. Choose u in J and a base mark
window with normal displacement in [d0,2d0], directed away from Y=2.
Its tangential landing stays inside the SAME declared collar; no
receiving zero set is enlarged. Choose a fixed proposal cutoff r
smaller than this window and small enough that

    C epsilon_* r^(2-sigma)<<d0^2.

The conditional small-noise martingale then stays within d0/4 with
probability at least 3/4. The event of one base proposal in the selected
window and no other proposals above r has a strictly positive probability
by (11). It may be small, but it is a structural constant independent
of rho,w,k.

For sufficiently small rho the terminal point lies in the true v0
zero annulus. Thus

    B_native>=c w                                                   (21)

at the natural observer clock for every 0<sigma<2. Only the rare mass
is needed for this conclusion. It does not rely on (12) or on a
small-activity asymptotic.

RSE38 supplies the separate fixed-initial-neighborhood formulation:
the large base-mark window can be chosen measurably from the actual
initial point, before future noise is observed. Its exact recovered
source and independent audit are listed in Section 1. This new proof
does not claim to reproduce that older extension's byte sequence.

## 10. Scope and continuation

The established lower bounds use the specified original masses, an
actual full bounded even jump history, a valid global source inequality,
and genuine terminal zero collars wide enough to contain the displayed
landing regions. They do not show that every finite-mixture Gaussian
configuration forces such a slab, nor that every localized feature
history has its fidelity cost.

They therefore remain conditional history calibrations. They support
the distinction between static screens, wide persistent strips, and
localized genuine patch histories. The authoritative kinetic regularity
target remains open, and no PDE counterexample is asserted.

The recovery limitation is explicit: the original RSH38 hash and its reported old audit verdict are recorded
for provenance, but BOTH original byte sequences are presently
unrecovered. This reconstructed proof is a different new source. A future environment recovery may
restore the original bytes; until then this file supplies the complete
mathematical argument used here.
