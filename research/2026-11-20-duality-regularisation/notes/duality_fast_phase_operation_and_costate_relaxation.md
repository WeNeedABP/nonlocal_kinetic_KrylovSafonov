# Fast phase operations and the scope of an unbounded-control costate

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **FPO34**.
Status: exact ordered finite-operation lemma and a conditional
fixed-reward relaxation consequence. It is not a native limiting-law
theorem and is not a counterexample to the authoritative target.

Complete inputs read: DMC34
**cfc4389ba53194cf308f75f9b524cd23f92099f4**; DCC34
**813ea29d621ab081a8ae44ffb27cabaed1ffaf48**; GOC34
**e31942b2b0dc01ff1dc2ca2e84f7cd4bf1d92f97**; VCE34
**e0873efc0dbc2d4b43f838bd0aa755e733722111**; KVC34
**0d6ed1f763eed074e3edb7b51440e6dca69327f8**. The two-tree
phase construction was independently identified in discussion
with `/root/kinetic_mollification`. The fair-tree algebra and
finite bump realization are DMC's existing result.

## 1. State the additional scope before passing to fast controls

Fix one smooth classical nonnegative field F on a time interval
and the complete phase space. Assume, for some
0<r<min(1,sigma),

    F(t,x,v)<=C_F(1+|x|^r+|v|^r),
    |A_F|=|(partial_t+v.grad_x+L_k)F|<=C_A.        (F1)

The original even source row k remains fixed. Let chi be a fixed
C1 time weight. Controls retain a constant positive stable
baseline ell and add only finitely many even bounded-rate bump
channels at each finite stage. Their upper bound and finite mark
annulus may increase between stages. No hard own-height killing
is imposed during the operation.

The same conclusions hold for a sequence of source boxes only
when every finite operation is actually contained in a box on
which its stated source bound holds, and its genuine box exits
and receiving source values have separately vanishing costs.
They do NOT hold automatically in GOC's one fixed killed box.
This explicit condition is essential in any native application.

The literal native finite-stage heights have sublinear growth
after alpha<min(1,sigma), with a stage-dependent bounded raw-W
part and the sublinear coercive P. Their ORIGINAL source bound,
however, is only available on the genuine native source box.
This note does not assert that their boxes admit the expanding
operation diagonal required by F1.

## 2. One finite operation approximately moves any phase point

Fix interior time t and two phases z=(x,v), z'=(x',v').
For a small positive flight time delta put

    v_c=(x'-x)/delta.

First execute DMC's fair binary tree from v toward v_c, of depth
N_1. Its success probability is 1-epsilon_1,
epsilon_1=2^(-N_1); on success its terminal velocity is v_c.
On failure its terminal velocity has size at most
C(|v|+|v_c|)/epsilon_1. STOP the operation immediately on that
failure branch; do not make it undergo the intended flight.

On success fly for physical time delta under the constant
baseline. Then execute a second finite fair tree from the actual
current velocity toward v', with depth N_2 and failure probability
epsilon_2=2^(-N_2). The second tree is allowed to remember that it
is the second stage. DCC's per-cohort history Markovization is
available if a state-only realization is subsequently required.

Before the second tree, stop the operation on a sufficiently
large baseline velocity/path excursion. On the retained compact
event, its intended state-dependent increments fit one finite
mark annulus and one finite family of bump channels. Retain the
actual values on the stopped exceptional branch, and only then
remove that event by the stable subcritical moment bound and
the growth in F1. An unbounded random second-tree increment is
not silently implemented by one finite annulus.

At each fixed delta,N_1,N_2, use the finite even bump approximation
of DMC. Its bump widths are first chosen small; then its finite
upper rate is chosen large. Impose deterministic timeouts on the
two trees, tending to zero with rate times timeout tending to
infinity. DMC's separate kinetic displacement estimate pays their
position changes. At this fixed stage all relevant intended
velocities are finite. Baseline tails and incomplete operations
are retained using the subcritical r-moment argument in DMC.

The intended successful flight has position x' and velocity v_c
at its end, up to the constant-baseline increments. Those have
velocity scale delta^(1/sigma) and position scale
delta^(1+1/sigma). They therefore vanish as delta tends to zero,
both in probability and in the subcritical moments needed in F1.
The final successful tree changes the velocity to v'.

The expected terminal contribution of each rare balancing branch
is bounded, up to fixed starting/target constants, by

    C_F[epsilon_j+delta^(-r)epsilon_j^(1-r)].       (F2)

Choose N_j after delta so that F2 tends to zero, for example
epsilon_j<=delta^k with k>r/(1-r). All choices are finite.
Only after these choices increase the physical upper row and
shrink the bump/time-out errors. A diagonal sequence of these
honest finite experiments then satisfies

    tau_operation ->0,
    Z_(t+tau_operation) ->z' in probability,
    E F(t+tau_operation,Z_(t+tau_operation)) ->F(t,z'). (F3)

The first convergence may be arranged with a deterministic
timeout tending to zero. The time interval remains within the
original classical interval.

## 3. The flight occupation and the exact source price

On the main flight, sublinear growth gives

    E int_flight F(s,Z_s)ds
        <=C_F[delta+|x'-x|^r delta^(1-r)]+o(1).    (F4)

The fixed-depth tree occupations vanish when their finite rates
are increased; their intended nodes are finite before that limit.
The timeouts and baseline subcritical moments justify the same
claim for the actual approximate trees. Thus the whole operation
satisfies E int F ds ->0. Also E int |A_F|ds ->0 by F1.

Stopped Dynkin, with the TRUE terminal values on all success,
failure and retained baseline branches, gives exactly, first
with compact source stopping,

    E int chi (L_q-L_k)F ds
       =E[chi(t+tau)F(t+tau,Z_(t+tau))]-chi(t)F(t,z)
                     -E int [chi A_F+chi' F]ds.    (F5)

Consequently the actual full source price converges to

    chi(t)[F(t,z')-F(t,z)].                       (F6)

On full space F1 does not separately bound all derivatives of
F. Thus F5 is initially a compact-stopped SIGNED source identity;
its displayed passage is justified by the terminal F values,
the bounded original source A_F, and the occupation and stable
tail estimates just proved. It is not a claim of absolute global
integrability of YF and L_qF separately. At a fixed native source
box their ordinary localized integrals are the ones already used
in GOC/DMC. Any application requiring separate absolute source
terms must state and verify that additional integrability.

The source price is not zero in general. It is favorable only
when the receiving height is lower, and otherwise charges the
complete receiving height difference. No first-increment source
or source-receiver symmetry is used.

The mechanism is specific to sublinear growth. In the first
tree the far branch second velocity moment is of order
|v_c-v|^2/epsilon_1, which diverges as its probability vanishes.
Thus this operation would not have negligible cost under a
uniform quadratic receiving-velocity resource. KAB/KVC bounds
at a FIXED live compact are fully consistent with this fact:
the present comparison expands the allowed balancing velocities.

## 4. A conditional fixed-reward costate consequence

Consider a full-space analogue of GOC with a FIXED bounded
nonnegative reward f, a FIXED multiplier tau>=0, the GOC weight
chi(t)=T_*-t, and the fixed field F satisfying F1. Let v_U be
its finite-control value for

    E int [f-tau chi(L_q-L_k)F]ds,
    psi_U=v_U-tau chi F.

Take the union of the finite bump-control classes, including
their increasing finite mark annuli. Suppose the finite-control
values have their ordinary interior continuity, as holds for
the bounded fixed-stage mild Bellman construction with smooth
spatial rewards and bounded source; local approximation may be
used at a chosen continuity point. The exact gauged formula is

    psi_U(t,z)=sup_q E int [f+tau chi A_F-tau F]ds.

The terminal term vanishes because chi(T_*)=0; there is no
artificial killing in this full-space assertion. Its upper bound is independent
of z and U. The constant baseline also gives a sublinear lower
bound, uniformly in U, by the stable r-moment estimate.

Use the finite operation of Sections 2--3 and then any fixed
finite-control continuation from z'. Its own reward during the
operation tends to zero, while F6 cancels exactly in the gauge.
The continuity of that fixed continuation, and the weighted
rare-branch estimates, imply

    sup_U psi_U(t,z)>=psi_(U_0)(t,z')
                           for every fixed U_0.    (F7)

Taking the supremum on the right and interchanging z,z' proves
that this relaxed fixed-reward gauged value is independent of
the phase point, wherever the full-space comparison is allowed.
This conclusion is obtained from genuine dynamic comparisons;
it is not obtained by claiming that a velocity convex envelope
inherits the original kinetic source. VCE shows that the latter
claim would be false.

## 5. What this does and does not say about the native program

F7 explains why an unrestricted large-upper-row relaxation can
erase the kinetic phase geometry instead of exposing it. The
rare balancing velocities carry the martingale constraint while
their sublinear height contribution tends to zero. The full
source price F6 and, after gauging, the running height price
still remain. Phase-independence of psi therefore does not
imply a cheap native communication path.

Three further passages are NOT proved here: expansion through
the actual native source boxes with all cutoff/source debts;
convergence of the optimizing GOC rewards f_U and multipliers;
and a quantitative comparison of tau with alpha. KVC gives a
useful fixed-box, positive-age compactness input for the second
question, but does not by itself establish all three.

This is an exact operational diagnostic and source ledger. It
does not disprove the finite GOC construction, forbid a more
restricted kinetic control argument, or resolve the Hölder
target. Any use of the relaxed costate must retain F6 and the
original source/running-height terms visible in F5.
