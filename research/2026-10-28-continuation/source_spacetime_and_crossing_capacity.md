# Power capacity bounds for actual spacetime occupation and crossing times

Date: 2026-10-28. Author: /root/l1_quantile; /root/audit_new identified
the spacetime-occupation corollary during the independent PTC audit.
Status: complete corollaries of audited PTC; independent audit requested.

Input: source_power_terminal_projection_concentration.md, Git blob
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, independently audited in
source_power_terminal_projection_concentration_audit.md,
e186a2682c2534d91c2c9efce5d7206a1a6d5408.
Shrink its structural exponent if necessary so that 0<beta<1.

## SPC1. Terminal position estimate and spacetime occupation

For the actual one-dimensional kinetic law, PTC5 with a=1,b=0 has
operational clock t^(sigma+1)/(sigma+1). Hence

    sup_x P(|X_t-x|<=r)
       <= C min(1,(r/t^(1+1/sigma))^beta).              (SPC1.1)

Fix tau>0 and let

    mu_tau(dt,dx)=1_[tau,T](t) dt Law(X_t)(dx).

For every spacetime ball of radius 0<r<=1, its time projection has
length at most 2r and its spatial slices lie in an interval of radius
r. Therefore

    mu_tau(B((t_0,x_0),r)) <= C_tau r^(1+beta).        (SPC1.2)

Every compact restriction of mu_tau has finite Euclidean s-energy for
1<s<1+beta, by the layer-cake formula. It annihilates every Borel set
of Hausdorff dimension less than 1+beta. No ordinary spatial density,
spacetime density, or moment hypothesis was used. This strengthens
the qualitative H^1-diffuseness in CDO at every 0<sigma<2.

In dimension d, applying PTC5 to e dot X_t for one fixed unit vector
e gives the same exponent for the projected spacetime occupation
(t,e dot X_t). The full spacetime occupation then has the same ball
bound, because a full ball projects inside a projected ball. No
exponent d+beta is asserted.

Initially tagged laws retain the original compensator, so the same
statement applies separately to each normalized initial tag law.
Any bounded path weighting preserves the upper bound by domination.

## SPC2. Positive finite-annulus entropy sources

CDO4's projected positive jump-segment source q_A for a fixed annulus
satisfies c_A mu<=q_A<=C_A mu. Thus q_A restricted to [tau,T] inherits
(SPC1.2), finite s-energy for s<1+beta, and the corresponding null-set
property. The same is true for any projected source bounded above by
a constant times mu, including bounded smooth velocity-entropy weights
on a fixed annulus. Its positive quadratic annular part remains
nonzero on every interior open box under the saved actual support
theorem.

This is quantitative support information about the actual source.
It does not prove the missing rectifiability theorem for weighted
pressureless entropy defects. If that rectifiability premise were
established, the contradiction would already follow from CDO.

## SPC3. Past-known targets and independent opposite paths

The conditional PTC theorem after a base time s gives, for t>s and
every finite F_s-measurable target a(t),

    P(|X_t-a(t)|<=r | F_s)
       <= C min(1,(r/(t-s)^(1+1/sigma))^beta).        (SPC3.1)

The target may have arbitrary measurable deterministic-time dependence;
no AC frame is needed for this terminal-position estimate. For an
entire independent second kinetic path revealed at s, its position
a(t)=X^1_t is such a known target for the first law. Independence
preserves the first actual compensator in the enlarged filtration.

Alternatively, for two independent initially tagged actual paths,
their relative process Y=X^0-X^1, U=V^0-V^1 is again an actual scalar
kinetic process. Independence and the dt-diffuse compensators exclude
simultaneous nonzero jumps. The relative increment kernel is the sum
of the two reflected predictable kernels and has stable bounds with
the constants doubled. PTC therefore gives, uniformly for t>=tau,

    P(|Y_t|<=r) <= C_tau r^beta,      0<r<=1.         (SPC3.2)

Neither assertion applies to arbitrary future-coupled path pairs:
their enlarged filtration need not preserve either compensator.

## SPC4. Every bounded-speed selected crossing has positive-dimensional law

Let theta be any measurable selected time in [tau,T] satisfying
Y_theta=0 on the event where it is selected. It need not be the first
crossing or a stopping time. Fix 1<=B<infinity and retain only paths for
which |U_t|<=B throughout [0,T]. One may further multiply by any
weight in [0,1]. Let lambda_theta be the resulting subprobability law
of theta.

For an interval [a,a+h] contained in [tau,T], if theta belongs to that
interval then absolute continuity of Y and the speed bound imply

    |Y_a|=|Y_a-Y_theta|<=B h.

Consequently (SPC3.2) gives

    lambda_theta([a,a+h]) <= C_tau B^beta h^beta,      0<h<=1/B,
                                                               (SPC4.1)

with the trivial mass bound for larger h. Intervals meeting the strip
boundary are handled by shifting their left endpoint to tau, or by
enlarging constants. Thus lambda_theta has finite q-energy for every
0<q<beta and charges no set of Hausdorff dimension less than beta.

Actual cadlag velocities are bounded on each realized compact time
interval. Taking the union over integer B therefore shows that any
such crossing-time law is carried by countably many finite-q-energy
pieces, for any fixed q<beta. In particular it has no atoms and cannot
be supported on a dimension-zero Cantor set. This conclusion survives
future bounded weights by domination; it does not use their law as
an actual semimartingale law.

The statement remains weaker than absolute continuity in physical
time. Singular Cantor crossing laws of positive dimension can satisfy
every estimate displayed here. Thus SPC does not pay the distinguished
zero-level AC crossing trace required by the existing L1 rank route.
It gives a genuine actual-source capacity bound at that interface,
not an assertion that the missing trace has been proved.
