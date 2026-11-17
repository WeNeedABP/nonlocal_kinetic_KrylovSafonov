# Box-only live interval risks and a capped positive native fold

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **BLC28**, version 1.
Status: exact simplification of the candidate law and its native reserve.
The remaining signed tail commutator is open. No target resolution.

## 1. The own-gray stop is optional for the LIVE interval risk

The interval-risk fine proof in RHI uses the actual common field W_j,
its same-time sharp modulus and its raw range on a phase localization.
It does NOT use separation of alive original-color good sets. The
original immutable bit is needed for the initial coarse fidelity and
for the already inherited native CPB estimates, not as the value of
the live loss.

Consequently one may use the original common CPB law until ONLY its
true box exit tau_j. Define the actual subpopulation

    mu_t^box=Law(Z_t,W_j(t,Z_t),I; t<tau_j).             (BLC1)

All original marks remain, including endpoint-to-endpoint jumps and
excursions through the gray region. Every survivor retains its actual
current W_j and its unchanged original I. There is no resetting,
relabeling or replacement transition law.

The native budgets and uniform raw hinge drift were proved on this
full pre-box law in the first place. Restricting to an additional
own-gray stop was not required for them. The expanded-decision coarse
and fine bounds therefore hold for BLC1. Its ONLY sink is the true
box receiver, whose weighted loss is o_j(1) at fixed alpha, decision
range and positive Gaussian floor, by the original M_j R_j^(-beta)
bound. There is no gray or opposite-endpoint sink to price.

The own-gray stopping theorem RHI15--16 remains a valid auxiliary
option. It is simply not an indispensable premise of the current
LIVE-risk route. In particular one cannot keep its receiving zero
while freezing W_j to the original bit; that would be a different
functional and would invalidate the argument.

## 2. A second optional stop also has literally zero loss

If a middle-entry stop is useful for a separate purpose, choose a
fixed g>=d_*=delta+eta and stop at the first ACTUAL entry of W_j into
[g,1-g], together with tau_j. Its actual middle receiver has zero
value for every expanded interval loss. A direct jump from one
endpoint region to the other that skips the middle interval remains
alive, with its actual W_j and unchanged I. It must not be silently
converted into a middle receiver or a tag reset.

For the closed middle interval, right continuity ensures that a finite
first actual-entry time has a receiving value in that interval. An
open-interval convention may land first at its boundary, which also
has zero loss under the declared margin. This stop is fixed independently
of every observation horizon. Box-only stopping is the simpler choice
when no separate purpose for the middle stop has been established.

## 3. Complete central arrivals have a favorable sign

At a fixed current Gaussian output y, hold its active interval a_y
fixed while applying the physical generator. Suppose the sender is
strictly central:

    a_y<W_j(t,z)<a_y+1-delta.

Its active loss and its material label derivative are zero. Hence
its frozen-label physical and covariance contributions are zero.
The actual full arriving loss on a physical jump is

    q(t,z,w) L_(a_y)(W_j(t,z+w))
                              g_Gamma(y-z_T-L_t w)>=0. (BLC2)

Thus its same-output native term and cross term should be kept together
as BLC2; there is no negative central commutator needing separate
payment. Original evenness is retained because this sender decision
does not select individual marks. All original marks are still paired.
At a hinge boundary use the exact nonnegative convex arrival/Tanaka
contribution, or a compact hinge smoothing with an interior zero
margin before its limit. No adverse boundary term is discarded.

Only active TAIL senders can contribute an unpaid negative cross term.
For the expanded decision range a in [-eta,delta+eta], every such
sender satisfies

    H_j(W_j)=min(W_j,1-W_j)<=d_* .                     (BLC3)

This is a statement about the actual common field, independent of I.
It does not assert that every tail sender has the correct original bit.

## 4. A capped fold has exactly the needed native support

Choose g>d_* with g<1/2 and use the timed deterministic barrier from
DFB28 v2. Put

    Z_j(t,z)=min(H_j(t,z),g)+B_(alpha,j)(t,z).           (BLC4)

The barrier dominates the actual raw overshoot plus alpha. Therefore

    alpha<=Z_j<=g+B_(alpha,j),
    E Z_j(t,Z_t)<=E[H_j+B_(alpha,j)]<=C_H alpha+o_j(1). (BLC5)

The middle inequality uses min(H,g)<=H and the positivity of both
quantities. It does not estimate the mean by g; the sharper O(alpha)
mean is preserved. True overshooting values are included.

The cap h->min(h,g) is concave and nondecreasing. Its exact jump/Tanaka
chain rule, followed by the DFB native fold inequality, gives before
the box exit

    (T+L_q)Z_j
       <=-(lambda/4)1_(H_j<g) A_W
          -(lambda/4)1_(H_j<g) int R_w nu
                                      +h_j+eta_alpha(t),
    eta_alpha=O_H(alpha^2).                            (BLC6)

Here h_j in the last line is the classical equation residual. The
additional cap-crossing compensator is nonnegative and occurs with
a minus sign; it may be retained. At H_j=g use the exact concave
Tanaka convention rather than presuming a classical derivative.
The deterministic barrier itself has nonpositive combined drift.

By BLC3, every active tail sender is inside H_j<g. Hence the cap has
not removed the A_W reserve at any sender that can contribute a
negative active-loss cross term. The truncated fold is a single
common phase function and introduces no original-bit dependence in
the row or in its generator.

## 5. The actual box-only current and remaining obligation

Use the same PKC Gaussian family, expanded raw loss family and, if
p<1, deterministic output padding. Replace the alive population in
HGC8 by BLC1. Keep BLC2 intact on central senders and keep the true
box sink separately until the fixed-alpha classical limit. The
remaining signed expression is the original tail part of RHI17 plus
its once-retained native hinge reserves. If the TCB correction is
used, replace its positive height by Z_j and retain BLC6's support;
all its actual killed-height terms still have the favorable sign.

The coarse and fine faces, padding bookkeeping and order of limits
are unchanged. Box-only evolution removes a receiving obligation;
it does not by itself pay the tail Gaussian-label commutator. Its
odd-in-mark first-difference part remains a genuine mathematical
term. A proof must bound that actual signed current or produce a
valid primitive with all parameter faces retained.

Sources: RHI28 v1 `7b8cb6108da54d0dbe763823c233e2c02f381f58`;
HGC28 v1 `d556e8392e794dd2b93f87667571e98fc1be79d0`;
DFB28 v2 `9c1127952e835436345db351fdbb8f8df5760c76`;
TCB28 v1 `2ec49a40bc72a85aa9a84865c764afa0f9173765`;
CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
The box-only simplification and capped-fold proposal are due to root;
the exact common-law and central-arrival checks are recorded here.
Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
