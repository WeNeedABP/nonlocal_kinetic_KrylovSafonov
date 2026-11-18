# Independent audit of BSH28: bounded shifted hinges and exact reservoir

Date: 2026-11-18 UTC. Reviewer: /root/material_time.
Status: **NO_GAP_FOUND, within the stated auxiliary scope.**

Reviewed source: ../notes/root_bounded_shifted_hinges_exact_reservoir.md,
BSH28 version 1, Git blob 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3.

The row, receiving cutoff, conditional submartingale argument, and exact
bracket reservoir were reconstructed independently. The Gaussian signed
current remains an explicit obligation.

## 1. New row and scope of the outward estimate

The source uses exactly OHR28 version 2's common row, with actual bounds
lambda/2 and Lambda+lambda/2. It does not claim the old CPB folded law is
unchanged. The row is fixed from W_j before choosing observations, bits
or prospective horizons. BSH1 is precisely OHR3--4 after including the
generator's factor 1/2, so the favorable coefficient lambda/4 is correct.

Only the classical comparison identity in the PDE box is needed.
The auxiliary barrier and hinge fields may depend on the fixed strip
endpoint H; H is not a varying prospective observation horizon.

## 2. Kinetic cutoff and complete range coverage

Let R=R_j^(1/(1+sigma)). For large j, |v|<R and
|x|<R^(1+sigma)=R_j imply the phase point is inside the open classical
PDE box. The possible equality occurs only at the true position exit,
where the pre-exit generator is no longer invoked.

For C_j=2M_j[theta(v/R)+theta(x/R^(1+sigma))],

    |v dot grad_x theta(x/R^(1+sigma))|
            <=C R R^(-(1+sigma))=C R^(-sigma)

on the pre-exit box. The velocity cutoff has no transport derivative,
and the position cutoff has no velocity jump. The COMPLETE stable
velocity second-difference integral of the smooth cutoff is bounded
by C R^(-sigma), uniformly in the center. Multiplying by the actual
upper row gives BSH3. This retains long jumps across the cutoff.

Inside the 2R_j approximation box, the ancient deterministic range
barrier plus eta_j dominates dist(W_j,[0,1])+alpha. Outside that box,
a velocity or position cutoff is already one: its receiving argument
exceeds the corresponding kinetic threshold. Then C_j>=2M_j and
|W_j|<=M_j, so the same inequality holds globally. This includes raw
values both above one and below zero.

The time term D_j(H-t) is nonnegative on the fixed strip. Its exact
derivative -D_j pays the smooth barrier's upper drift, the cutoff
drift, h_j, and the selector error. Hence bB_j<=-e_j is valid on the
whole pre-exit kinetic box, not only where the cutoff vanishes.

The growth assumptions imply M_j<=C(1+R^(1+sigma))^alpha.
The displayed strict restriction on (1+sigma)alpha therefore implies
both M_j R^(-sigma)->0 and M_j R^(-beta)->0. The cutoff's support requires
a velocity excursion of order R or a position excursion of order
R^(1+sigma); using the weaker common threshold of order R is valid.
The upper-row maximal beta moment thus proves BSH6 on the NEW law.

At a true velocity exit, the receiving velocity has magnitude at least
R. At a continuous position exit, the position has magnitude exactly
R^(1+sigma). In either case theta=1 and B_j>=2M_j. No overshoot bound or
projection is used.

## 3. Bounded hinges and exact drift

The inequalities W_j+B_j>=0 and W_j-B_j<=1 give

    0<=a0=(delta-W_j-B_j)+<=delta,
    0<=a1=(W_j-1-B_j+delta)+<=delta.

Both supports cannot be active: adding their strict activation
inequalities would imply 2delta>1+2B_j. Since delta<1/3 and B_j>=0,
a0 a1=0, and consequently a0+a1<=delta.

At a receiver B_j>=2M_j and |W_j|<=M_j, both hinge arguments are negative.
Thus both actual receiving values are exactly zero.

On the active lower support W_j<delta<1/3. The convex jump formula
gives b a0>=-bW_j-bB_j, and the e_j terms cancel exactly. On the active
upper support W_j>1-delta>2/3, the analogous formula gives
b a1>=bW_j-bB_j. Each retains lambda A_W/4.

At an inactive sender the current hinge is zero, its material derivative
vanishes away from the corner, and the complete actual arriving hinge
generator is nonnegative. Convex approximation/Tanaka passage retains
the same favorable terms at a corner. Thus both global pre-stop
inequalities b ai>=0 hold.

Stopping freezes the field at (tau_j^kin,Z_tau), where its value is zero.
The resulting bounded processes A_i are submartingales. A triggering
jump to zero is part of their generator calculation; the proof does
not append an independent killing loss.

## 4. Initial error and new-law future fidelity

Positive-part Lipschitz continuity gives, for the correct initial bit,

    |a_i(0)-delta 1_(I=i)|<=|W_j(0)-I|+B_j(0)

up to the harmless corresponding one-sided bound for the opposite bit.
The compact initial near-bit error and BSH6 yield BSH10.

The initial bit is measurable at time zero. Therefore bounded
submartingality also holds after testing the expectation by 1_(I=i),
or equivalently under each nonzero initial bit conditional law.
For the correct coordinate,

    E[1_(I=i)(delta-A_i(t))]
       <=E[1_(I=i)(delta-A_i(0))].

On that same event, the wrong coordinate is at most delta-A_i(t).
Summing the two original bit events and dividing by delta proves
BSH14. No future fidelity from the old CPB law is imported, and no
division by a possibly vanishing bit mass is necessary in this
unconditional form.

## 5. Exact positive reservoir and full jump bracket

Since the bounded coordinates are disjoint,

    0<=J=delta^2-A0^2-A1^2<=delta^2.

For a bounded nonnegative submartingale coordinate with its full
jump compensator,

    b(A_i^2)=2 A_i bA_i+Gamma_q(a_i).

Any additional increasing Tanaka term has the same favorable sign
after multiplication by A_i>=0. The kinetic process has no continuous
martingale component; transport and time derivatives are finite
variation. Thus BSH12 follows with the sum of BOTH full jump brackets.

The initial correct coordinate gives

    J(0)<=delta^2-A_i(0)^2
          <=2delta|delta-A_i(0)|.

Integration of the stopped supermartingale identity, using J(t)>=0,
yields both inequalities in BSH13. At the true exit J=delta^2. That
value remains in the terminal expectation and is not erased.
In particular the same ledger also implies
delta^2 P(tau_j^kin<=H)<=EJ(0); this is consistent with, and stronger
than needed for, the construction on a sufficiently large box.

The exact receiver convention matters: using a hypothetical zero
reservoir at the exit would be a different identity. BSH does not do so.

## 6. Observation faces and remaining limitation

Initial normalized squared coordinates differ in total mass from the
original bits by O(alpha/delta), because squaring on [0,1] is
2-Lipschitz. This establishes the claimed coarse error.

An a0-active label has W<delta, and an a1-active label has W>1-delta.
Therefore a set of raw labels with diameter below 1-2delta cannot
contain both supports. The barrier only narrows the supports; no
regularity estimate for the barrier itself is needed in this argument.
One squared coordinate is zero on the whole good Gaussian population.
Since each normalized square is at most one, the bad observation
probability alone bounds the fine risk.

At every true removal receiver both loss coordinates are exactly
zero. The min-risk and its deterministic-output-padded positive
power therefore have zero receiving secant. No artificial particles
or receiver relocation occur.

The reservoir's initial mean O(alpha/delta) after normalization is
a valid small native resource. It does not by itself prove a
shrinking-covariance current for a negative Gaussian reservoir
correction. The source explicitly retains that obligation.

## Audit result

All claimed auxiliary statements in BSH28 version 1 check. In
particular the kinetic cutoff is necessary for the vanishing
transport error, the drift payment includes the classical and
selector errors, and the conditional fidelity is newly proved on
the outward law. The construction supplies an exact positive native
bracket reservoir; the original mathematical target remains open.

Sources cross-checked at their actual use points:
OHR28 v2 c2f42ef9e90a6543b4bff4cf436664d85c125702;
DFB28 v2 9c1127952e835436345db351fdbb8f8df5760c76.
No external regularity theorem is invoked.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
