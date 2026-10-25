# Clock-measurable killing preserves conditional products and finite noise time

Date: 2026-10-25. Author: `/root/rank_spread`.
Status: complete auxiliary candidate, author checked; separate review requested.
Dependencies: TTC/LTB and CCS. This is a simpler alternative reference law
for the conditional-clock entropy route, not a proof of its transport bound.

## BCK1. A permitted common killing rule

Use the actual LTB construction with 0<a<1, scalar velocity, and the
identical own-state kernel rule in each coordinate. Initial states are iid
and independent of the common clock and all fresh coordinate marks, as in
CCS1/LTB6. Let

    tau_*=inf{t: the common clock has a jump q>1 at time t},
    Q_*=c_sigma integral_1^infinity q^(-1-sigma/2)dq
                         =2c_sigma/sigma.

Kill the entire ensemble at tau_*. This is a common stopping, but it is
measurable with respect to the clock alone. Conditional on the entire clock,
each coordinate is either alive under its independent own-state evolution
or is deterministically in its cemetery state. Thus the conditional paths
are still iid. The conditional surviving mass is exactly

    M_t^S=1_(tau_*>t),

so (M_t^S)^N=M_t^S. Conditional product identities remain valid. This
argument does not permit a common spatial-domain exit or a first-coordinate
velocity exit; those events depend on the coordinate marks and generally
destroy the product property.

Before killing, retain all q<=1 updates, including their Gaussian marks of
arbitrarily large magnitude. The rule is not an actual-increment cutoff.
Nevertheless the retained velocity second-moment rate is bounded:

    c_sigma integral_0^1 E|T^(a,q)(sqrt(q)G)|^2
                                         q^(-1-sigma/2)dq
       <=c_sigma L^2/(1-sigma/2).                  (BCK1.1)

Every retained increment has zero mean, and the cemetery killing subtracts
Q_* v^2. Thus from bounded initial velocity,

    E[|V_t|^2 1_(tau_*>t)]<=R_0^2+C t.            (BCK1.2)

The retained operational clock has finite expectation:

    E sum_(r<=T wedge tau_*, q_r<=1) q_r
       <=c_sigma T/(1-sigma/2).                   (BCK1.3)

No moment of the omitted q>1 marks is needed.

## BCK2. Pressure and bounded entropy

For the actual pair test Theta_delta(X_1-X_2)(V_1-V_2), the retained
simultaneous collision mean is zero because each marginal mark is centered.
Common killing contributes exactly -Q_* times the test. The endpoint and
killing terms are bounded by BCK1.2. Conditional iid therefore gives the
same averaged pressure bound as CCS2:

    E integral_0^T integral(m+m^2)S_v dxdt<=C(T,R_0), (BCK2.1)

where m and S_v are computed from the conditionally surviving smoothed law.
The fact that the pair is commonly killed causes no product error here:
the killing indicator is already a deterministic 0 or 1 given the clock.

For the bounded entropy Phi_e from CCS3/BCS, a live q event preserves the
spatial mass and updates all N posterior samples. The full LTB collision
estimate applies before restricting q. Since 0<=H_e<=1/kappa, deleting
q>1 changes the joint entropy compensator by at most Q_*m/kappa.
The actual killing event sends Phi_e to zero and is favorable. Thus

    (expected entropy rate)_(q<=1+killing)
       <=-c_beta N^(sigma/2) E integral D_e dx+C E integral m dx. (BCK2.2)

No finite-event local-mass normalization estimate is needed in this version:
live events preserve every local mass and death sends the whole law to zero.
The density coercivity and conditional implication in CCS5 are unchanged.
The signed physical transport estimate is still unproved.

## BCK3. Restart and why this is a legitimate auxiliary cutoff

The omitted q>1 event rate is the fixed finite constant Q_*. For a full
LTB path stopped on exiting a bounded comparison box, split the path at its
successive q>1 events. Each segment before the next such event is exactly
a BCK reference segment, conditionally restarted from its current state and
time. The clock has independent future increments, and the Gaussian marks
use the same own-state rule. The expected number of segments up to T is at
most 1+Q_*T. Exit-causing events create no later segment.

Consequently any uniform projected occupation estimate for BCK segments,
valid from all starting positions and velocities in the comparison box and
all required initial time offsets,
would transfer to the full stopped LTB marginal by this renewal. One can
construct a fresh conditional-iid ensemble for each segment from the given
restart state; an arbitrarily commonly stopped original ensemble need not
be reused for the pressure proof.

Alternatively, deleting the q>1 part of the scalar generator changes its
action on bounded tests by at most 2Q_*||phi||_infinity. This is a bounded
finite-rate perturbation, not a modification of the singular small-jump
mechanism. The true small-clock LTB approximation error still tends to
zero as a->0 by LTB3.

The two-clock formulation for BCK has finite expected noise-clock duration
as well as finite physical duration. That helps justify finite-energy
intermediate calculations, but does not establish the needed comparison
between posterior information at different Gaussian smoothing scales.
