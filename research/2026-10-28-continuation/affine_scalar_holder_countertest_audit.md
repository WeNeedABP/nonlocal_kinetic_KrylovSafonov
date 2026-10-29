# Independent geometric and clock-interface audit of affine-scalar Holder rigidity

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Candidate: `affine_scalar_exact_holder.md`, complete source inspected
at Git blob `057585e7da4b220762ed0883627d86c75bc4adcd`.
Verdict: **NO_GAP_FOUND** in the interfaces and exact proper class
specified below.

The reviewer read the complete ASC source, reconstructed VCF in the
separate `coupling_vector_clock_counter_audit.md` (blob
`4c028665f2ff6d9ad10678dc59e074c9d4220b38`), read NMC, and read the
complete TFS source at inherited blob
`4485189182ba4780faeb435e6d169f94bf32ab90`. XIH was read in full, with
the existing ROR and NDF audits. The inherited STF/STE/DSC/MRP/LSP
sharp-failure chain and XIH's marked-count passage retain their own
separate audits; this is not a new independent derivation of every
inherited lemma. The principal new checks here are class preservation,
the raw diagonal, vector killed-arrival continuity, tag transfer, and
the common open support of the retained measures.

## 1. The coefficient class and failure quantifier

For b!=0, a simultaneous orthogonal change of space, velocity and
increments puts b/|b| along e1. The radial stable upper and lower bounds,
increment evenness, target balls, and Euclidean Holder norms are
preserved. Absorbing |b| and an additive scalar into kappa leaves
k(x1+c t,v,w). Under the kinetic Galilean map

    t_old=t_*+r^sigma t,
    x_old=x_*+r^(1+sigma)x+r^sigma t v0,
    v_old=v0+r v,

the affine argument is a constant plus

    r^(1+sigma)[x1+((c+v0,1)/r)t].

Thus the stated enlarged class is invariant. The b=0 case is already
covered by XIH, including a=b=0. The class does not allow an additional
independent physical-time argument once x1+c t is present.

If a structural estimate failed uniformly over this class, the sharp
failure reduction can be run within the class and its original
classical sequences retained. Diagonal approximation of the actual
Q_alpha limits in a metric for weak tagged-path convergence gives raw
finite-interlacing laws Q_n converging to the SAME exact-label law Q.
No Markov or coefficient-class closure assertion for Q is needed.
Every real parameter sequence c_n has a subsequence with finite limit
or diverging absolute value, exactly the two cases treated. A
contradiction for each such subsequence yields constants uniform over
a,b; the intermediate support constructions may depend on a finite
limiting c without affecting that compactness quantifier.

## 2. Original coefficients and almost-everywhere equations

Extending and repairing coefficients as functions of (Y,v,w), where
Y=x1+c t, preserves the affine form. Fubini along the nonzero linear
map (t,x)->Y permits the stable/even representative repairs on these
sections. The original equation is still needed only almost everywhere
in its stopped region. The finite-interlacing phase-density argument
pays any remaining equation/source null base set without making an
x-dependent repair. The coefficient may be extended by the baseline
outside the needed Y and velocity regions; no additional spatial
cutoff is inserted into it.

Replacing small increments by the additive even baseline and subtracting
the one fixed finite even J both preserve dependence only on (Y,V).
The same marked-count construction as XIH therefore produces raw
residual Markov laws in this class approximating the prescribed LSP
residual limits. The final actual-law and label properties belong to
the already constructed Q, so choosing the raw diagonal does not have
to reconstruct those properties from scratch.

At any positive deterministic t0, TFS1.2 gives full PHASE support under
each original initial tag. Hence both tagged laws put positive mass in
one common arbitrarily small phase box. Choosing its boundary with zero
Q mass licenses restriction of convergent raw laws at t0. The lack of
fixed-time velocity jumps pays state evaluation there. The restriction
is a sublaw defined by information known at t0, so it preserves future
actual characteristics; no future-event conditioning is used.

## 3. Generic-radius killed-arrival passage

For finite c choose the ball with c+v1 bounded strictly above zero,
with margins valid also for all sufficiently large n. The unrestricted
first arrival at a plane, capped at a terminal time, is independent of
the candidate killing radius. Therefore its pre-arrival maximal velocity
distance has only countably many atoms in that radius. Fubini permits
one radius in any prescribed interval of geometric margins for which
the equality event is null at almost every plane. The same choice
works for both tags by using the full restricted Q.

For each path the plane values Y at velocity jumps form a countable
set. Fubini in the plane coordinate therefore excludes arrival jumps
at almost every plane, without requiring an endpoint density. This is
stronger than making an unsupported first-hit continuity assertion.

Use a Skorokhod realization of the tagged path convergence. Positions
converge uniformly because their limits are continuous; velocities
converge with matched time changes. On strict limiting survival, the
clock is strictly increasing with uniform positive speed before and
for a short interval after arrival. This ensures convergence of the
arrivals and, with the strict velocity margin, survival of the
approximants. Conversely, surviving approximants have arrival times
in a fixed compact time interval. Any subsequential limit is an arrival
of the uniformly converging clocks. The positive speed on every
pre-arrival prefix makes it the unrestricted first arrival. Matched
velocities put the limiting prefix in the closed ball; absence of a
jump at arrival handles the endpoint. If strict survival failed, the
maximal distance would consequently equal R, the excluded event.
This proves convergence of the killed arrival submeasures at almost
every plane, including absence of spurious survivors on no-hit paths.

The terminal buffer is available because alive clock speeds have a
fixed positive lower bound and the chosen planes are a bounded distance
ahead of every starting position. Thus the limiting argument need not
deal with a hit exactly at the artificial terminal cap.

For |c_n|->infinity, the same generic-radius argument at a fixed
physical time uses sup_(t0<=r<=t)|V_r|. Its discontinuity from a jump at
the endpoint is absent at deterministic times. NMC4's O(1/|c_n|)
inverse-time discrepancy then identifies the clock-arrival sublaw with
the desired confined fixed-time positional sublaw. First-exit-time
convergence is not being silently assumed.

## 4. Smooth vector arrival laws and spatial-tag transfer

For finite c the clock-time velocity kernel of every raw law is
k_n(y,v,w)/(c_n+v1). Its common continuation depends only on clock y
and velocity. The additive arrival coordinate is

    U=(physical time,perpendicular position),
    F_n(v)=(1/(c_n+v1),v_perp/(c_n+v1)).

This is a local diffeomorphism on the velocity ball; its inverse is
v1=1/F1-c_n, v_perp=F_perp/F1. Derivative, inverse derivative, Hessian,
and stable constants are uniform in n there. VCF gives an integrable
Fourier majorant against every polynomial, with a positive lower bound
on elapsed clock length for all initial states in the chosen compact
box. Initial physical time and transverse position contribute unit
phases. Passing the killed-arrival weak limit preserves smooth densities
for both tagged sublaws at almost every plane.

The tag transfer is a valid change of variables, not a hitting-time
trace assumption. On each path before killing, Y is absolutely
continuous, strictly increasing, and m<=Y'<=M. Thus dt times Q
almost-everywhere visibility implies dy times Q almost-everywhere
visibility at its inverse arrivals. The classifier there is exactly

    (u0,u_perp) |-> chi(u0,y-c u0,u_perp).

It is one common measurable classifier for both arrival laws at that
plane. Consequently their densities are segregated almost everywhere.
Restriction to the initial box and survival only reduces the original
zero-deficit occupation, so both restrictions preserve this conclusion.

## 5. Common open vector support: explicit construction

Fix an interior velocity subball D' with positive boundary margins.
The inverse of F above shows that F(D') is open. Choose a compact
ball of target arrival vectors strictly inside

    (t0,x_*,perp)+l_* F(D')

for some positive reference clock length l_*. Shrink the initial
position box and the interval of planes. Then the initial transverse
offsets U0 and the elapsed clock lengths l=y-Y_(t0) vary so little
that one smaller open ball O lies inside U0+l F(D') for EVERY initial
state in that box and every plane in the interval. This is elementary
continuity of the explicit inverse on compact interior sets. Choose
the initial velocity box inside D with a fixed margin as well.

For any target point in O, the corresponding constant target velocity
w=F^-1((target-U0)/l) lies in a common compact subball of D'. Start
with the given initial velocity, make a transition to w over an
arbitrarily short clock interval, then remain near w. One can use a
Lipschitz ramp, so NDF4 applies literally. Its time integral differs
from U0+l F(w) by at most the transition length times a fixed bound
on the variation of F across D. Choosing that length small and then
the tube radius small places the entire arrival vector in any prescribed
neighborhood of the target. The ramp stays inside the convex ball D,
and all tube radii can be chosen below the geometric margins.

Only the conditional tube estimate is used under Q. Its proof in NDF4
uses actual predictable stable compensators and conditional maximal
estimates, not a Markov or affine coefficient for the LIMIT law. In
clock time these bounds remain valid since the inverse clock derivative
lies between 1/M and 1/m. Target controls chosen from the starting
state are known at t0; on the compact parameter sets the same finite
tube construction gives a positive uniform conditional probability.
Integrating under either positive tagged initial sublaw gives positive
mass to every nonempty open subset of O.

Thus both smooth limiting arrival densities have full support on the
SAME open set O. One of them is positive on a nonempty open subball;
the other's full support forces positive mass there, and continuity
gives an open overlap. This contradicts the a.e. segregation proved
in the preceding section. Positivity everywhere or a quantitative
uniform lower density is not required.

## 6. Large drift and exact scope

For divergent c_n, VCF3 supplies the uniform vector-clock majorant
for U=(-X1,X_perp) at inverse time. Its derivative and inverse derivative
bounds are independent of c_n. The generic-radius and deterministic
comparison arguments above transfer it to the confined fixed-time
position sublaw of the SAME exact-label Q. A constant interior target
velocity gives the affine physical-position map x0+h w. After shrinking
the initial phase box this map has a common open image for both tags.
The same short-ramp actual tube construction gives full support there,
with all paths strictly inside the killing ball. Thus smoothness again
contradicts the inherited label segregation.

These arguments pay the new geometric interfaces in both parameter
cases. Subject to the stated separately audited reduction inputs, the
proper-class Holder conclusion follows for all d and all sigma in
(0,2). Its exact extra hypothesis remains dependence on ONE affine
scalar spacetime combination (and arbitrary v,w dependence). It does
not cover general k(t,x,v,w), nor general autonomous k(x,v,w) in
dimensions above one, nor an additional independent time variable.
