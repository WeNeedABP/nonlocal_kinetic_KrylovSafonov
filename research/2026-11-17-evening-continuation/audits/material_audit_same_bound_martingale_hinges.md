# Independent audit of MBH28: same-bound row and terminal martingale repair

Date: 2026-11-18 UTC. Reviewer: /root/material_time.
Status: **NO_GAP_FOUND within the stated auxiliary scope.**

Reviewed source: ../notes/product_bounded_hinges_on_same_bound_martingale_row.md,
MBH28 version 1, blob 072c669347fa61c169ac385316850b074375b551.

I read the complete source, GEC27's continuous-row construction, and its
matching audit at the exact hashes listed in MBH. The claimed martingale
repair uses the actual filtration and does not require a new Markov
selection or a deterministic phase representation.

## 1. The GEC row is used at its actual scope

The regularized curvature A_eps is nonnegative, and the clipping
denominator c A_eps+eps_j is strictly positive. The row is even and
belongs to the original interval [lambda,Lambda]. When c=0, its value
is simply lambda. Fixed-j second-difference and full-tail domination
give the stated continuity at each nonzero mark.

The exact residual is -N+c b_j A_eps. In the unsaturated quotient
case its magnitude is at most eps_j; in the saturated case it is
at most h_j+c(A-A_eps). The bound on A-A_eps proves MBH2 with no
inverse curvature or derivative constant.

GEC's baseline/interlacing construction produces a law from the
specified tagged compact prior. The uniform generator convergence,
upper-row moment bounds, and continuous limiting generator are the
needed inputs. Neither Markov uniqueness nor a simultaneous
all-birth selection is claimed. The source correctly refrains from
transferring CPB/OHR absolute-curvature and transport budgets.

## 2. Barrier and original shifted hinges

The BSH kinetic cutoff uses only the row upper bound for its full
stable generator and transport estimates. Replacing its selector
residual by eta_j and enlarging the deterministic time coefficient
therefore gives bB_j<=-eta_j on the actual pre-exit box.

The global range domination includes the entire receiving strip.
At a true velocity or position exit its cutoff is at least 2M_j.
The first moment remains O(alpha)+o_j(1), with j taken at fixed
alpha. These are row-uniform facts and do not import future
fidelity from another law.

At an active hinge, the unfavorable raw drift has magnitude at
most eta_j and is canceled by -bB_j. The complete convex remainder
is nonnegative. Inactive senders have zero current loss and
nonnegative actual arrivals. Hence both bounded disjoint coordinates
are submartingales, with exactly zero true receiving values.
The full square identities and the initial correct-coordinate
deficit give MBH7. No strict A_W term follows, as the source states.

## 3. Conditional terminal-martingale repair

Let R_t be the actually stopped raw field. Its drift is bounded by
eta_j and its fixed-j stopped martingale is uniformly integrable.
Thus the conditional stopped equation used in MBH9 is valid in the
actual filtration, including the original bit.

The terminal variable clip(R_H,0,1) lies in [0,1], so its conditional
expectation F_t is a bounded martingale. It is constant after the
true stop because R_H is then already known.

The positive process

    B_(t wedge tau)+eta_j(t wedge tau)

is a supermartingale. Conditional optional sampling from
t wedge tau to H wedge tau gives

    E[B_S+eta_j(S-t wedge tau)|F_t]<=B_(t wedge tau).

Since dist(R_H,[0,1])<=B_S, the two terms in MBH9 are paid by this
same inequality. The pathwise conditional bound |F_t-R_t|<=B_t
therefore holds almost surely. No conditioning on a reselected
future law occurs.

For a bounded martingale,

    E([F]_s-[F]_t|F_t)
       =E(F_s^2|F_t)-F_t^2
       <=F_t-F_t^2.

This proves the exact conditional future bracket in MBH10. The
initial estimate follows from H_F(0)<=|F_0-I| and
|F_0-W_j(0)|<=B_j(0). The full optional quadratic variation is
appropriate: no representation by the velocity jump measure alone
has been assumed.

## 4. Features from the repaired martingale

Both delta-F-B and F-1-B+delta are submartingales, because F is a
martingale and -B is a submartingale. Increasing convex positive
part preserves submartingality; its outputs are bounded by delta.
Nonnegative B and delta<1/2 give disjoint supports.

At a true box receiver B>=2M_j>=2 and F is in [0,1], so both
features are exactly zero. Their stopped versions remain zero.

The support implications follow directly from MBH9:

    F+B<delta implies W<=F+B<delta;
    F-B>1-delta implies W>=F-B>1-delta.

They hold pathwise on the actual augmented law even if F is not
determined by the current phase. Consequently the original sharp
raw modulus still excludes simultaneous opposite positive supports
on the same good Gaussian latent set.

Initial deficits cost |W_j(0)-I|+2B_j(0), as stated. The usual
bounded disjoint-square reservoir therefore has initial mean
O(alpha delta) and pays the full repaired-feature bracket.

## 5. Important retained scope

The repaired martingale may contain a continuous martingale component
or label jumps with zero phase increment in the chosen actual
filtration. The source explicitly retains these. Convex powers have
favorable births from such extra label noise, but a joint
phase/label current still needs its actual characteristics.
It would be invalid to replace every repaired-feature jump by a
deterministic function of the original velocity mark.

The phase law remains the original GEC full stable law in
[lambda,Lambda]. Its compact prior and initial bit are unchanged.
The construction adds a legitimate bounded terminal martingale and
conditional bracket reserve; it does not imply a conditional
Gaussian score estimate, spatial density, or normal trace.

No repair is requested.

Inherited sources read at their actual use points:
GEC27 candidate 7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50;
matching audit abc62cd66bbd85e3256911a916c2abb0bc53ad0a;
BSH28 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
