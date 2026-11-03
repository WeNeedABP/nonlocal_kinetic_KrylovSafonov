# Relative-speed matched sources and the exact slow-encounter gate

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: WCR.

This strengthens MCR in two related ways. The common source radius
tracks the RELATIVE velocity, so its matching hazard is proportional
to the inverse sigma power of that speed. The spatial clearance is
chosen at a fixed multiple of the actual sharp phase-separation
scale, not at an unnecessarily smaller exponential scale. A near
encounter whose relative velocity is of that kinetic size then has
a structural positive probability of an actual color exit. The
remaining obligation is to produce enough such slow near encounters
under the same actual-profile coupling.

## WCR1. Full sharp modulus and the actual stopping budget

Retain MCR1--3 and its original-profile joint-law convention. In
addition use the authoritative full same-time eighth gauge:

    |c(t,Z_1)-c(t,Z_0)|
       <=A_alpha [|W|^8+|D|^(8/q)]^(alpha/8),
    D=X_1-X_0, W=V_1-V_0, q=1+sigma.                (WCR1)

Write epsilon for the total initial wrong-color expectation plus
the two expected total variations of the continuous color sources.
For every bounded joint stopping time theta,

    E[q_0(theta)+q_1(theta)]<=epsilon,
    q_0=c(t,Z_0), q_1=1-c(t,Z_1).                  (WCR2)

Fix 0<delta<1/8 and let

    tau_delta=inf{t: max_i q_i(t)>=delta},
    tau=tau_delta wedge T.

The actual stopped postvalue is retained, so

    P(tau_delta<=T)<=epsilon/delta.                 (WCR3)

There is no individual velocity stop in the whole-space sharp-profile
formulation below. On bounded classical cylinders one may add the
actual domain exit, with its separate boundary probability retained.

## WCR2. A variable source ball still has a fixed finite proposal law

Fix a>0. At each prestate set

    R_a(W)=max(a,|W|),  B(W)=4 R_a(W),
    J_W(w)=lambda/[2 B(W)^(d+sigma)] 1_(|w|<B(W)).    (WCR4)

Couple this common source by MCR2 with target b=0. Its two marginal
physical increments remain exactly the uniform ball marks J_W.
The overlap fraction is at least p_d=(3/4)^d, because
|W|<=B(W)/4. Its matched rate obeys

    r_match(W)>=kappa_(d,sigma)lambda R_a(W)^(-sigma),
    kappa_(d,sigma)=(|B_1|/2)4^(-sigma)(3/4)^d.       (WCR5)

This is a literal finite-rate construction for each FIXED a. Indeed
every J_W is bounded by the fixed integrable even density

    J_dom^a(w)=(lambda/2)max(4a,|w|)^(-d-sigma),
    Q_dom^a=integral J_dom^a
       =(lambda |S^(d-1)|/2)(4a)^(-sigma)(1/d+1/sigma).
                                                          (WCR6)

Also J_dom^a<=lambda nu/2. Subtract J_dom^a from each original
constant lower baseline. Add the adaptive nonnegative residual
J_dom^a-J_W separately in the two marginals through finite
J_dom^a proposals. Add one common clock of rate Q_dom^a, accepting
it with probability `(integral J_W)/Q_dom^a` and using MCR2's
uniform-ball postvelocity coupling at an accepted event. The
complete marginal rows are exactly their original rows.

The base with J_dom^a removed still has a constant stable lower
floor. Thus the finite-adaptive classical realization uses only
an additive Levy baseline and finitely many adaptive proposals
on every finite time interval. The function B(W) is continuous
and bounded away from zero. The common marked kernel is weakly
continuous on compact state sets, and both marginal common-mark
tails are dominated by J_dom^a. These facts permit the same joint
MRP passage as MCR7, including its distinguished matched flag.

Construction and passage are performed separately for each a.
No a->0 process limit, explosion assertion, or common path law
for all a is needed. As in MCR, the classical fields are preserved
before relaxation; afterward the original shared profile and
admissible predictable barycenter rows are preserved, not two
arbitrarily preselected infinite-activity laws. The original
moment and color budgets are independent of a, because each
complete marginal still has the original stable upper bound.

## WCR3. Sharper clearance and a weighted tube estimate

Define the exact pre-exit phase-separation scale

    r_delta=[(1-2delta)/A_alpha]^(1/alpha).           (WCR7)

Before tau_delta, the two wrong-color errors are smaller than
delta, so their actual value difference is greater than 1-2delta.
Consequently WCR1 forces

    [|W|^8+|D|^(8/q)]^(1/8)>r_delta.                (WCR8)

Fix theta in (0,1), for example theta=1/4, and put

    ell=(theta r_delta)^q,
    c_theta=(1-theta^8)^(1/8),
    a=(c_theta/2)r_delta.                           (WCR9)

At every pre-exit source with |D|<=ell, WCR8 gives
`|W|>c_theta r_delta>a`; hence the floor in WCR4 is inactive
throughout this tube.

A matched source there puts the two actual receiving velocities
at the SAME value. Their receiving color gap is at most

    A_alpha ell^(alpha/q)
                    =(1-2delta)theta^alpha<1-2delta.

Their postvalue wrong-color sum is therefore strictly larger
than 2delta, and at least one posterror is strictly larger than
delta. This causes the genuine color stop. There is no need to
demand a 4delta margin or to shrink the tube by a factor that
itself deteriorates exponentially in delta/alpha.

Let N count these tube-matched sources with the predictable
before-stop flag. Pathwise N<=1, and its sole possible event is
at tau_delta. Compensation and WCR2 give

    E integral_0^tau 1_(|D_t|<=ell)
                          r_match(W_(t-))dt
                =E N<=epsilon/(2delta).

Combining this with WCR5 and the inactive floor proves

    E integral_0^tau 1_(|D_t|<=ell)|W_t|^(-sigma)dt
             <=epsilon/[2 kappa_(d,sigma)lambda delta].  (WCR10)

More generally the same argument, with any a>0 and a clearance
satisfying `A_alpha ell^(alpha/q)<1-2delta`, bounds the weight
`max(a,|W|)^(-sigma)`. Formula WCR10 uses the exact phase geometry
to remove that floor on the relevant sources. Neither a velocity
moment nor deletion of a velocity exit is needed for this bound.

For delta=K alpha with alpha<=1/(8K), A_alpha<=exp(C_0 alpha),
the scale r_delta is comparable, at its logarithmic order, to
exp(-2K-C_0): explicitly

    exp(-4K-C_0)<=r_delta<=exp(-2K)

when A_alpha>=1 (the lower bound is the only one needed if the
given A_alpha is smaller). With epsilon<=C_T alpha the right
side of WCR10 is at most C_T/(lambda K).

## WCR4. A slow near encounter has a structural conditional exit probability

Fix L>=1. Let S be ANY joint stopping time with S<tau_delta,
S+h<=T, and, on a specified event in F_S,

    |D_S|<=ell/4,
    |W_S|<=L r_delta.                              (WCR11)

The lower velocity size imposed by WCR8 is automatic. Choose

    h=c_L r_delta^sigma,
    0<c_L<=theta^q/[4(L+1)],

and decrease the structural c_L below as required. Define zeta
as the first elapsed time u after S for which

    |W_(S+u)-W_S|>=r_delta.

The original marginal upper maximal estimates, applied conditionally
at S and combined by a union bound, give for 0<=u<=h

    P(zeta<=u | F_S)<=C_(d,sigma)Lambda u r_delta^(-sigma).
                                                          (WCR12)

This uses the two ORIGINAL even marginal rows; it does not assume
that the coupled difference row is even. Common unmatched events
are included in the same marginal estimate.

Before zeta and for u<=h, the speed is at most (L+1)r_delta.
Since D is continuous with derivative W, the choice of c_L gives

    |D_(S+u)|<=ell/4+(L+1)r_delta h<=ell/2.

Before a color exit, every matched source in this whole time
range is consequently a genuine color exit. WCR5 bounds its
rate below by

    k_L r_delta^(-sigma),
    k_L=kappa_(d,sigma)lambda (L+1)^(-sigma),

because a<r_delta and |W|<=(L+1)r_delta. Count the first such
matched event with the predictable before-stop flag for h, zeta,
and the color exit. A matched event can itself cause zeta and
the color exit simultaneously; that actual postevent is INCLUDED.
Conditional compensation therefore gives

    p:=P(tau_delta<=S+h | F_S)
       >=k_L r_delta^(-sigma)
                   E[min(h,zeta,tau_delta-S) | F_S].

The expected stopped length is at least

    h[1-C_(d,sigma)Lambda c_L-p].

Choose c_L also so C_(d,sigma)Lambda c_L<=1/4. Then

    p>=k_L c_L(3/4-p),
    p>=p_L:=3 k_L c_L/[4(1+k_L c_L)]>0.             (WCR13)

All constants depend only on d,sigma,lambda,Lambda,theta,L.
They do NOT depend on alpha, delta, K, or r_delta. The good
geometric flag is integrated inside the source compensator;
an O(h r_delta^(-sigma)) noise probability has not been naively
subtracted from a source probability of the same order.

Combining WCR13 with WCR3 proves that every such honestly stopped
slow-encounter event E satisfies

    P(E)<=epsilon/(p_L delta).                      (WCR14)

For the sharp family with delta=K alpha this is C_T/(p_L K).
This is the exact new necessary condition: before a genuine color
exit, low-relative-speed spatial encounters at the matching
kinetic scale are rare under the constructed coupling. The
argument works in every dimension and requires a near encounter,
not an assertion that a multidimensional spatial point is hit.

## WCR5. What the inherited first-passage bounds do and do not supply

FPM1 gives, for a SCALAR relative process with a full predictable
EVEN stable row,

    E |W_(first spatial hit)|^beta
                  <=C (|D_0|^(1/q)+|W_0|)^beta.      (WCR15)

If the starting relative radius is already comparable to r_delta,
this controls the upper crossing-velocity scale by a fixed
multiple of r_delta. It does not place the crossing velocity
at that exponentially small scale when the starting separation
is macroscopic. For D_0 of order one its bound only gives a
structural order-one crossing velocity.

The proof of FPM3 deliberately launches a velocity jump of size
K_* times the CURRENT kinetic radius. It therefore supplies a
positive crossing probability at that current scale, not a
scale-independent lower bound for the much smaller band in
WCR11. NIP improves a fast inward flight's first-hit power cost
to `v^alpha[1+C alpha D_0/v^q]`; it retains the initial speed v
to leading order and likewise does not create the desired small
crossing speed from a macroscopic one.

There is a further row-scope distinction. Through the common
matched events of WCR2, the RELATIVE jump row need not be even.
FPM/NIP may therefore be used on a separately independent/even
phase before the common channel is launched, or after such a
channel is stopped and its exceptional faces are paid. They may
not be applied directly across the adaptive common sources by
calling the difference row even. WCR12 deliberately avoids
that mistake by using only the individual marginal estimates.

Thus WCR supplies the favorable original-law implication from a
slow near encounter to a color exit, but leaves the following
concrete mathematical gate:

    construct, from the actual macroscopic opposite anchors,
    a coupling preserving the same original profile whose
    probability of an event WCR11 is larger than C_T/K
    for some large K, within its paid finite time horizon.

No such probability is asserted here. Generic one-scale large
jump steering only gives a probability polynomial in r_delta,
which is exponentially small in K and does not close WCR14.
The actual receiving-energy constraints may impose further
structure, but the current argument has not converted them into
the needed frequency of slow encounters.

## WCR6. Dependencies and exact scope

The fixed-ball source, original optional-stopping color budget,
and marked joint approximation are MCR, frozen at
`counter_matched_color_reset_hazard.md`, Git blob
`8291bda505087ab187b27f5a13252153690d857b`.
Its original MRP/MSI/PVT source versions are retained there.
The present note proves its variable-ball proposal domination,
sharper clearance, weighted hazard and conditional opportunity
explicitly, for each fixed positive cutoff a.

FPM and NIP were read completely, imported byte-exactly, and
checked against the actual crossing-velocity question:

* `research/2026-11-02-evening/trace_uniform_scalar_first_passage_moments.md`,
  Git blob `8d8ed2e85857faf6f2289a7b5880daeb467aba7a`;
* `research/2026-11-02-evening/trace_complete_fast_inward_passage.md`,
  Git blob `d13b495b3a2ba7c363a1b4df7fe12872bd1bb115`.

This is a solution-dependent original-profile source estimate.
It neither asserts a universal homogeneous kinetic coupling cost
nor contradicts the inherited obstruction to that strategy. A
full sharp-profile contradiction and the unrestricted saved
regularity target remain unresolved.
