# Identical positive cone sources do not force common occupation

Date: 2026-10-29. Author: `/root/coupling`.
Status: explicit auxiliary countertest, proved below; review pending.
The compressive moving-line mechanism was suggested by `/root`.
This is **not** an original even stable process, a sharp-field example,
or a counterexample to the target.

## CSC1. Precise implication being tested

PCS, `coupling_positive_velocity_cone_source.md`,
`699bb4c800327d3802749ad75c76b93ff5de3e9c`, gives every original compact
velocity bump a positive source after adding a bounded loss. In one
dimension, two separated cones therefore give positive currents
J_i=(p_i,j_i), with slopes in separated intervals, such that

    Div J_i+C p_i=S_i,       S_i comparable to the same nu.

The following genuine finite-rate transport process satisfies the
stronger equality S_0=S_1=q nu, but nu has singular components and
neither cone occupation dominates the other. Even occupation emitted
after a real random state switch can acquire a singular component.

The earlier RCO,
`../../original_renewal_cone_emission_20261026b.md`,
`b1e1c4cd5325ec86abbfb53a0bdc2786cd674757`, already identifies the
one-way source/occupation issue. The complete geometric CNO,
`../../curved_network_cone_emission_obstruction_20261026b.md`,
`22b4ead5520eee7bd959dabd9544cbe93dfc92cb`, was also read. CNO has
all-cone emission on a singular network, but not this exact bounded-loss
current system. This note adds only that narrower source-current
countertest; it does not replace CNO or its actual-law exclusion.

## CSC2. An explicit, uniquely defined compressive process

Let c_0=-2 and c_1=2, and define

    b_i(t,x)=c_i-sign(x-c_i t),       sign(0)=0.

Thus b_0 lies in J_0=[-3,-1] and b_1 lies in J_1=[1,3]. Let I_t be
a two-state chain that switches to the other state at the jump times
of an independent rate-q Poisson clock, q>0. Between those finitely
many switches, solve X'=b_(I_t)(t,X).

There is no ODE selection ambiguity. If the state is i from s onward,
the exact solution until its next switch is

    X_t=c_i t+sign(X_s-c_i s)(|X_s-c_i s|-(t-s))_+ .             (CSC2.1)

Indeed y=X-c_i t solves y'=-sign(y), moves to zero at unit speed,
and then stays zero. Concatenation over the Poisson times defines a
conservative time-inhomogeneous Markov process with continuous X and
bounded speed. Its position flow compresses an interval onto the
moving line x=c_i t in finite time.

Take I_0 to be a fair bit and X_0 to have a smooth probability density
supported in (-1,1), independently of I_0. Hence the initial spatial
law is absolutely continuous. For t>=1, the no-switch event has
already reached the corresponding moving line.

## CSC3. Both positive sources equal the same full occupation

On an arbitrary finite time interval let

    p_i(dt,dx)=P(I_t=i,X_t in dx)dt,
    j_i=b_i p_i,              nu=p_0+p_1.

For a compact smooth time-space test, the ordinary path chain rule
between switches and the Poisson compensator give exactly

    Div_(t,x)(p_i,j_i)=q(p_(1-i)-p_i).

The speed changes at a capture time produce no additional term:
X remains absolutely continuous, and the current identity tests only
position and the cone state. Therefore

    Div J_0+2q p_0=q nu,
    Div J_1+2q p_1=q nu.                                  (CSC3.1)

All currents and sources are finite measures, the loss is bounded,
and the positive sources have exactly the same null sets as nu. The
cone separation is uniform. There is no signed-source cancellation
hidden in (CSC3.1).

## CSC4. Singular occupation and failure of reverse domination

Write G_i={(t,x):x=c_i t}. For t>=1, the no-switch paths give

    p_i restricted to G_i >= (1/2)e^(-qt) dt delta_(c_i t)(dx).

This is a nonzero singular time-space component on every later
nonempty time interval. On the other hand,

    p_(1-i)(G_i)=0.                                      (CSC4.1)

To check the latter pathwise, restrict to a time interval on which the
state is 1-i. The derivative of X-c_i t has magnitude at least three
and fixed sign, since the two velocity intervals are separated.
Consequently it vanishes at at most one time in that interval. There
are only finitely many such intervals on a finite horizon. Their
zero times have Lebesgue time measure zero; expectation proves
(CSC4.1). Thus neither p_i dominates nu, despite (CSC3.1).

This also happens to mass emitted by a genuine random switch. Start
in state zero, let its first switch S lie in [1,2], and require no
further switch up to T>10. Before S the path is on x=-2t. After S,
its displacement from the new line x=2t is initially -4S and grows
at speed one until zero. It reaches that line at time 5S and stays
there. The event has probability

    (1/2) integral_1^2 q e^(-qS)e^(-q(T-S))dS
                         =(q/2)e^(-qT)>0.

Hence the original state-switch source creates singular state-one
occupation on (10,T), although the state-zero occupation gives its
carrying line zero measure. This is more than an untouched initial
singular component; the initial spatial density was smooth.

## CSC5. An optional genuinely fresh velocity mark

The same two-current equations can retain a bounded fresh velocity
density at each state switch. This variant is included to distinguish
the cone-current issue from merely using an atomic new velocity.

At entry to state i, sample U independently from any fixed probability
density supported in [c_i-1/2,c_i+1/2]. Follow X'=U for delta=1/4,
unless another state switch occurs first. At that age, if the state
has not switched, use (CSC2.1) from the current position for the rest
of the holding interval. Resample at every new Poisson state switch.
The age and sampled U are retained as part of the state. All speeds
remain in J_i. Use the same rule at initialization and take X_0
smoothly supported in (-1/4,1/4).

After the initial free quarter-unit interval, displacement from c_i t
has magnitude at most 3/8. Capture consequently occurs before time
5/8 if there is no state switch. For a first switch S in [1,2] from
zero to one, the displacement from x=2t at age delta is

    -4S+(U-2)delta,

whose magnitude is at most 4S+1/8 and whose sign is negative. Capture
therefore occurs by 5S+3/8<11. If no further switch occurs through
T=12, there is positive singular state-one occupation throughout
(11,12). The same event probability calculation applies, now also
integrating a fresh velocity density of mass one.

With j_i now the conditional mean speed current, all slopes are still
in J_i. State changes occur only at the rate-q clock, so (CSC3.1)
remains exact; internal speed changes never alter the state indicator.
The opposite-cone zero-occupation proof (CSC4.1) is unchanged. Thus
even a genuine finite fresh receiver followed by bounded-cone
compression need not give the missing reverse domination.

## CSC6. Exact limits of the countertest

Velocity in this construction is not an original even stable
semimartingale. In the simple version it has planned jumps at capture;
in the fresh-mark version it also has a planned speed change at age
delta. Its within-cone evolution is compressive deterministic control,
and it has neither the required symmetric martingale characteristics
nor infinite stable activity. No continuous sharp martingale field or
segregated spatial binary tag is constructed.

Nor does the example satisfy PCS simultaneously for every velocity
bump. It tests only the inference from a fixed pair of separated
positive-source cone currents, even with identical sources. More
velocity tests, all scales, and the original conditional jump
compensator remain available to a valid target proof.

Kinetic rescaling reproduces this fixed-pair example at any chosen
scale r: scale velocities by r, time by r^sigma, and position by
r^(1+sigma). The switching and loss rates then have size r^(-sigma),
with persistence time r^sigma. This confirms that a single-scale
rate-times-survival calculation supplies no extra contradiction.
It is not one stable process satisfying all those rescaled systems
simultaneously.

The next missing estimate is therefore specifically an original-law
restriction on compression or on the singular transverse interaction
measure, using the full stable jump structure or the sharp-field
martingale. Replacing an unsigned cone source by the valid positive
source of PCS alone does not pay that estimate.
