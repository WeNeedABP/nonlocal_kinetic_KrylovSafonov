# Original-profile matched resets: color filtering and a stronger spatial-tube hazard

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: MCR.

The finite source in MSI/PVT can be coupled to an arbitrary prescribed
relative postvelocity. Its unfavorable color receivers are paid by the
ACTUAL marginal profile budgets. Matching the postvelocities exactly
also improves HFE's small-spatial-tube hazard: the receiving-rate factor
is independent of the exponentially small spatial clearance. A short
post-meeting residence time remains, so this improvement alone does
not close the unrestricted sharp-profile contradiction.

## MCR1. Actual joint-law hypotheses and the non-uniqueness distinction

Use the forward reflected convention `X_i'=V_i`, i=0,1, on a finite
interval [0,T]. Let the SAME deterministic continuous field c satisfy
0<=c<=1 and the same-time spatial modulus

    |c(t,x,v)-c(t,y,v)|<=A_alpha |x-y|^(alpha/q),
    q=1+sigma,  0<sigma<2,  A_alpha<=exp(C_0 alpha).    (MCR1)

The exact clipped MRP profile has A_alpha=1. Let I_0=0,I_1=1 and
write q_i(t)=|c(t,Z_i(t))-I_i|. Because the color takes values in
[0,1], q_0=c_0 and q_1=1-c_1 are affine functions of the colors.
Assume in the JOINT past filtration that

    c(t,Z_i(t))=c(0,Z_i(0))+N_i(t)+B_i(t),

where N_i are true square-integrable martingales and B_i are continuous
predictable finite-variation processes. Put

    epsilon=sum_i [E q_i(0)+E TV(B_i;[0,T])],
    E_col=sum_i E integral_0^T Gamma_(K_i)c(t,Z_i(t))dt. (MCR2)

The two actual predictable marginal rows are increment even and have
the original bounds lambda nu<=K_i<=Lambda nu, where
nu(dw)=|w|^(-d-sigma)dw. All color jumps are the actual receiving
increments of this same c. MRP supplies epsilon+E_col<=C_T alpha
for the sharp family, with the profile itself retained exactly.

For EVERY joint stopping time theta<=T, optional sampling gives

    E[q_0(theta)+q_1(theta)]<=epsilon.                (MCR3)

This follows from affinity of q_i, the two martingale identities,
and total variation of their sources. It includes simultaneous
common-source jumps, true velocity exits, and continuous color exits.

The joint construction below is not obtained merely by declaring
compensators for two arbitrarily preselected infinite-activity history
laws. At the finite-adaptive classical approximation stage of MRP,
it is a literal replacement of a common finite baseline channel and
retains the original marginal kernel fields and profile actions.
The JOINT relaxed MRP limit then retains the same continuous profile
as a true marginal martingale and admissible predictable even
barycenter rows. It need not retain a previously selected Borel field
or either previously selected history law when uniqueness is absent.
This is exactly the scope used in MSI7 and PVT2, detailed in MCR7.

## MCR2. A finite common source with any target relative postvelocity

Fix B>0 and use the even channel

    J(w)=j_0 1_(|w|<B),
    j_0=lambda/(2 B^(d+sigma)),
    Q=j_0 |B_B|=(lambda |B_1|/2)B^(-sigma).          (MCR4)

It is at most half the original lower stable row on its support.
Remove J from both marginal rows and replace their two J channels
by one common rate-Q clock with the following coupled poststates.
Both residual rows remain even, have lower bound lambda nu/2,
and retain their full original small marks and tails.

At the pre-source velocities v_0,v_1 and a prescribed predictable
relative target b, let

    I_0=B(v_0,B),  I_1=B(v_1,B),
    a_b(u)=|B_B|^(-1)1_(I_0 intersect (I_1-b))(u),
    p_b=integral a_b(u)du.

Place the joint mass a_b(u)du on poststates (u,u+b). Couple the
remaining two postvelocity densities by their normalized product.
Explicitly the residual densities are

    r_0(u)=|B_B|^(-1)1_(I_0)(u)-a_b(u),
    r_1(u)=|B_B|^(-1)1_(I_1)(u)-a_b(u-b),

and the residual joint measure is `r_0(u)r_1(u')du du'/(1-p_b)`,
understood as zero when p_b=1. This has EXACT uniform marginals
on I_0,I_1. Each physical marginal increment therefore has density
J/Q and is centered and even; adding the residual row recovers
its original full row.

If W=v_1-v_0 obeys |W-b|<=B/2, the intersection contains the ball
of radius 3B/4 at the midpoint of its centers. Consequently

    p_b>=(3/4)^d=:p_d>0.                            (MCR5)

The construction is Borel and weakly continuous in (v_0,v_1,b):
translated ball indicators are continuous in L1, and the residual
product has total mass 1-p_b when its denominator tends to zero.
The matched component has a distinguished source mark, so it
is retained separately in the classical approximation and limit.

## MCR3. An actual receiving-energy filter, without changing a row

At a pre-source state with q_i<=delta/2, call a matched target-b
receiver good when both postvalues obey q_i<=delta. A bad receiver
has an actual color increment of magnitude at least delta/2 for
at least one marginal. Since each matched marginal subdensity is
at most J, its bad matched rate satisfies the POINTWISE inequality

    r_bad <= (4/delta^2) sum_i Gamma_(K_i)c.

Hence whenever |W-b|<=B/2,

    r_good >= Q p_d-(4/delta^2)sum_i Gamma_(K_i)c.     (MCR6)

Use the nonnegative part if the displayed lower bound is negative.
With any predictable activation/before-stop flag, compensation
and the actual original energy give

    E N_good >=Q p_d E integral flag dt
                                      -4 E_col/delta^2,       (MCR7)

provided the flag includes q_i<=delta/2 and the target-gap condition.
This counts actual matched source events; no future survival event
or new-law occupation is inserted into the integral.

There is also a useful linear-error alternative when only the first
selected matched event is used. Stop at that event or at T. On a
bad matched event the sum of its true postvalue errors is at least
delta, so MCR3 gives

    P(first selected match has a bad postcolor)<=epsilon/delta.
                                                          (MCR8)

The same argument permits arbitrary prior adapted restart attempts
if the final selected event is a bounded stopping time. It does
not provide an independent geometric success probability for those
attempts. Equations MCR6--8 preserve the original rows; they do not
replace the invisible jumps by a reference law.

## MCR4. A matched velocity reset has a width-free color-exit rate

Fix R>=1 exceeding both initial velocity norms and take B=4R in
MCR4, now with target b=0. The common source can run throughout
the whole finite interval; it need not have a discontinuous spatial
activation rule. Let

    tau_delta=inf{t: max_i q_i(t)>=delta},
    tau_R=inf{t: max_i |V_i(t)|>=R},
    tau=tau_delta wedge tau_R wedge T,

where 0<delta<1/8. Choose a spatial clearance ell>0 such that

    A_alpha ell^(alpha/q)<=1-4delta.                (MCR9)

At a matched source with t<=tau and |D_(t-)|<=ell, the two true
postvelocities are equal, while their spatial gap is unchanged.
MCR1 gives

    |c(t,Z_1(t))-c(t,Z_0(t))|<=1-4delta.

Therefore their postvalue wrong-color sum obeys

    q_0(t)+q_1(t)
          =1-[c(t,Z_1(t))-c(t,Z_0(t))]>=4delta.      (MCR10)

At least one posterror is at least 2delta, so this is a strict
actual fidelity exit, even if it is also a velocity exit. The
count N of these indicated matched events before the genuine
pair stop is at most one. Its sole possible event is at tau,
and MCR3--10 imply

    4delta E N<=epsilon.                            (MCR11)

Use the predictable before-stop flag 1_(t<=tau); it retains an
exit-causing jump. Compensation of the distinguished common
source gives EXACTLY

    E N=Q E integral_0^tau 1_(|D_t|<=ell)
                                   p_0(V_0(t-),V_1(t-))dt.

Before tau, |W|<=2R=B/2, so p_0>=p_d. Thus

    Q p_d E integral_0^tau 1_(|D_t|<=ell)dt
                                      <=epsilon/(4delta).    (MCR12)

Here

    Q p_d = c_(d,sigma) lambda R^(-sigma).

In particular the hazard carries NO factor ell or other small
receiver width. The simultaneous source matches a full overlapping
postvelocity ball, not an independently sampled ball of radius
ell^(1/q) around the other prevelocity.

For the sharp family set delta=K alpha, K>=1, alpha<=1/(8K), and
choose `ell=exp(-q C_0-8qK)`. Since exp(-x)<=1-x/2 for 0<=x<=1,
MCR9 holds. With epsilon<=C_T alpha, MCR12 yields

    E integral_0^tau 1_(|D_t|<=ell)dt
                             <=C_T R^sigma/(lambda K).       (MCR13)

This improves the rate in the independent-path HFE receiver test.
It is a statement for the newly constructed original-profile
coupling, not for every previously specified independent pair law.

## MCR5. True post-meeting opportunity and the remaining scale loss

Let S be a stopping time with S<tau, D_S=0, and S+h<=T, where

    h=ell/(4R).

While the pair survives, its two velocities are bounded by R.
Consequently |D_t|<=2R(t-S)<=ell/2 throughout this interval.
Every matched source then causes a genuine stop, at conditional
rate at least Q p_d. Other deaths only strengthen the bound.
The usual killed-indicator compensator inequality, or predictable
thinning of the marked common source, gives

    P(tau>S+h | F_S)<=exp(-Q p_d h)  on {S<tau}.     (MCR14)

This proof retains the true receiving value at a stop; it does
not condition a compensator on future survival. Its opportunity
size is now

    Q p_d h=c_(d,sigma)lambda R^(-1-sigma)ell.        (MCR15)

For fixed R and delta=K alpha this is still exponentially small
in K, whereas the available fidelity loss bound is of order 1/K.
Thus the improved hazard removes HFE's additional receiving-width
loss, but not the short duration of the spatial tube. A scalar
meeting or an isolated near encounter is not by itself sufficient
to contradict MCR13. In higher dimensions this note does not
assert that a spatial meeting occurs at all.

## MCR6. An inward reset does not remove subsequent geometric noise

For a separate single attempt, choose target `b=-D_S/h` at a
successful source time S, then continue the full original rows
for duration h. Regardless of how their future jumps are coupled,
the two marginal stable upper maximal estimates and a union bound
give

    P(sup_(0<=u<=h)|W_(S+u)-b|>a | F_S)
                                      <=C Lambda h a^(-sigma).

Since `D_S+h b=0`, it follows that

    P(|D_(S+h)|>eta | F_S)
                            <=C Lambda h^(1+sigma)eta^(-sigma).
                                                          (MCR16)

This is the actual original-noise scale h^(1+1/sigma), not a
new bound improved by the color energy. It has no hidden removal
of small jumps. The relative final velocity still contains b;
MCR16 alone is not full phase coalescence.

For example, with initial spatial gap of order one and bounded
initial velocities, a short activation interval of length h/4
can use B of order 1/h so MCR5 applies to b=-D/h. Its successful
matched-source probability is of order at least h^(1+sigma),
by the same predictable-good-flag integration as MSI5. The
pre-source velocity-exit loss is O(h) INSIDE that time integral,
so it loses only a relative O(h), not an unqualified O(h) mass
subtracted from the rarer source probability. After the source,
MCR16 puts the position in a ball of radius C h^(1+1/sigma)
with a fixed positive conditional probability. The original
linear fidelity payment MCR8 costs at most epsilon/delta if
good colors are also required.

At delta=K alpha, reaching the exponentially small clearance in
MCR9 by this elementary short-flight estimate requires h itself
exponentially small in K. The corresponding source mass is then
also exponentially small. No favorable comparison with 1/K is
obtained. This is the explicit remaining tradeoff of this attempt,
not a theorem excluding every solution-dependent restarted scheme.

There is a simple actual-solution check on any proposed stronger
inference from color energy alone. Take a smooth bounded spatial
function c(x) that is identically zero on one open core and one
on another, independent of velocity and time. Let the single
original kernel field be lambda nu in the first core and Lambda nu
in the second, with any admissible interpolation elsewhere. Then

    L_K c=0,   h=v.grad_x c,

so this is a bounded classical solution with bounded h in the
original source cylinder. Every actual receiving color increment
and its jump energy are IDENTICALLY zero. Before either path
leaves its own spatial core, its color and source are constant.
Nevertheless both original velocity noises remain fully present.

More quantitatively, for any unit direction e and any small mark
cutoff a>0, the two compensated small-mark velocity martingales
have bracket rates

    A_0=lambda C_(d,sigma)a^(2-sigma),
    A_1=Lambda C_(d,sigma)a^(2-sigma),
    C_(d,sigma)=|S^(d-1)|/[d(2-sigma)].

For ANY coadapted coupling, positivity of the joint quadratic-
variation matrix bounds its cross rate by sqrt(A_0 A_1). Their
difference therefore has bracket rate at least

    C_(d,sigma)(sqrt(Lambda)-sqrt(lambda))^2 a^(2-sigma)>0
                                                          (MCR17)

when Lambda>lambda, throughout the two cores. This retains full
original marginals and a common deterministic classical color.
It disproves a pointwise deduction that small receiving-color
energy suppresses high-contrast velocity disagreement. It does
NOT provide the vanishing full-source, ancient exact sharp-contact
family required to refute the target: leaving these cores and
crossing the actual transition region remain unpaid.

## MCR7. Realization, source versions, and exact scope

The construction is implemented at MRP's finite-adaptive classical
stage. Subtract the fixed finite even J from each original baseline,
run the residual original proposals, and use the common rate-Q
clock with the explicit kernel of MCR2. On a bounded interval this
adds only finitely many marked common events. Each marginal's
complete row is its original classical row at every history, so
its actual smooth profile keeps the same source/martingale action
in the joint filtration. The distinction between the common event
and its matched component is part of the retained marked process.

Take the joint MRP subsequence of both paths, both relaxed control
measures, and the finite common marked process. The common kernel
is weakly continuous, its increment size is bounded by 2B for a
relative mark, and its rate is fixed and finite. Its marked
components pass exactly as in MSI7. The residual controls retain
their compact weak-star bounds. Full marginal upper moments,
compact containment, vanishing approximation sources and uniform
square integrability are unchanged because the complete marginal
rows have not changed. MRP5 consequently passes the ORIGINAL
continuous profile as a true martingale in the JOINT filtration.
Clipping after this passage gives precisely MCR2, by MRP6.

For MCR4--5 the target is the constant b=0 and the source is run
throughout [0,T]; hence no discontinuous activation surface or
new measurable-control convergence issue is introduced. After
the joint law is built, the genuine stopping and compensation
arguments use that law directly. A bounded continuous target
feedback may be retained in the same way for the local steering
probe; alternatively fix and freeze the target at each prescribed
attempt. No convergence assertion for arbitrary Borel target
feedback is needed for the width-free hazard theorem.

Exact source versions, read in full for this deduction:

* MRP: `sharp_profile_relaxed_martingale_realization_20261027a.md`,
  Git blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, especially
  MRP2--6 for the classical approximation, joint control limit,
  original profile martingale and continuous BV clipping source.
* MSI: `research/2026-11-02-evening/trace_matched_source_inward_log_contraction.md`,
  Git blob `3b51179ae6c543a3ec7ed5bb7137ad8f79b9ea39`, especially
  MSI2 and MSI7 for the actual common source and marked joint limit.
* PVT: `trace_terminal_velocity_contact_coupling.md`, same directory,
  blob `2e91057004fdc1cba94da1710de88024d41aadd3`, for the
  all-dimensional translated-ball source and full-row continuation.
* HFE: `trace_full_row_forced_fidelity_exit.md`, same directory,
  blob `982ef28e96d2decbb1bde639ccf0f25a133f5433`, for the
  comparison independent-path receiver hazard and its scale loss.

The three prior source imports were saved byte-exactly and their
Git hashes verified. MCR adds a different actual coupling and
its rate improvement, not a claim that the inherited independent
pair laws can be silently spliced. A complete favorable repeated
spatial approach estimate using the same original profile remains
unproved. The unrestricted mathematical target remains unresolved.
