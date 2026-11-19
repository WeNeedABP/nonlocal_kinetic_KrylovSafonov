# Velocity-only envelopes retain the exact original spatial projection

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **VPE32**, version 1.
Status: exact extended-potential reduction. The resulting projected
finiteness propagation is not proved.

The complete EPI32 source
`native_extended_native_potential_supersolutions.md`, frozen blob
`5ff5bb53f8b2224129023dda5f0f5a8d09023981`, was read. This note uses
its precise lower-test convention and full original receiving tails.
The calculation is independent of the optional fixed-metric compactness
claim in EPI Section 8.

## 1. Setup and the exact finite projection

Let H(t,x,v) be nonnegative, lower semicontinuous and extended valued.
At every finite lower-test point assume EPI10, namely the patched
full-tail viscosity inequality for

    T H+P^- H<=A,
    P^- H=(1/2) integral [lambda(delta^2 H)_+
                              -Lambda(delta^2 H)_-] nu(dw),
    T=partial_t+v.grad_x,  nu(dw)=|w|^(-d-sigma)dw,
    0<sigma<2, A>=0.                                  (VPE1)

For b>0 define the infimum ONLY in original velocity,

    V_b(t,x,c)=inf_v [H(t,x,v)+b|c-v|^2].              (VPE2)

No original position or physical time is moved in this definition.
If the infimum is finite it is attained: nonnegativity of H confines
every bounded-cost competitor to a compact velocity ball, and lower
semicontinuity applies. The same argument with converging (t,x,c)
shows that V_b is lower semicontinuous, including its infinite values.

For a fixed pair (t,x), either V_b is infinite for every c, or it is
finite for every c. More precisely

    { (t,x): V_b(t,x,c)<infinity }
       = { (t,x): H(t,x,v)<infinity for some v },      (VPE3)

independently of b>0 and c. On every finite fiber,

    |sqrt(V_b(t,x,c'))-sqrt(V_b(t,x,c))|
                                      <=sqrt(b)|c'-c|,          (VPE4)
    delta_w^2 V_b(t,x,c)<=2b|w|^2.

For VPE4, insert the same minimizing original velocity at both centers
and apply the Euclidean triangle inequality to the vector
`(sqrt(H(v)),sqrt(b)(c-v))`, then reverse the centers. The paired
semiconcavity bound follows from the same fixed competitor.

Thus this partial envelope preserves the ORIGINAL finite spatial
projection exactly. Its cost is a contact-velocity transport term,
rather than the uncontrolled substitution of a nearby original
position for a center position.

## 2. Every lower test supplies a genuine original lower test

Suppose a smooth phi(t,x,c) touches V_b from below at a finite
interior point (t0,x0,c0). Let v* be ANY minimizing original velocity
there, and write

    h*=H(t0,x0,v*)=V_b(t0,x0,c0)-b|c0-v*|^2.

Freezing the center c0, the function

    psi(t,x,v)=phi(t,x,c0)-b|c0-v|^2                  (VPE5)

touches H from below at the literal original point (t0,x0,v*).
Indeed for all nearby (t,x,v),

    phi(t,x,c0)<=V_b(t,x,c0)<=H(t,x,v)+b|c0-v|^2.

Its original material derivative is

    T_(v*) psi=partial_t phi+v*.grad_x phi,           (VPE6)

and its velocity second difference is `-2b|w|^2`. The contact is
also a global velocity minimum in VPE2, so the complete ORIGINAL
second difference at that contact satisfies

    delta_w^2 H(t0,x0,v*)>=-2b|w|^2,
    delta_w^2 H(t0,x0,v*)>=-2h*.

Consequently its negative part is bounded on all marks by

    (delta_w^2 H)_-<=2 min(b|w|^2,h*).                (VPE7)

This uses nonnegativity at the actual original receivers. Infinite
positive receiver values are still allowed provisionally and are
handled by the original patched inequality.

## 3. Full-tail passage and the exact transport inequality

Apply VPE1 with VPE5 patched inside a velocity radius r. The negative
outer part is bounded by VPE7; the inner test contributes
`-Lambda b integral_(|w|<r)|w|^2 nu(dw)`. Let r decrease to zero.
The latter term vanishes. The uniformly integrable negative part
and the viscosity upper bound force the complete positive outer
parts to have a finite limit. Thus the full original paired curvature
is finite at this contact, and

    partial_t phi+v*.grad_x phi+P^- H(t0,x0,v*)<=A.   (VPE8)

In particular, the radial integral in LRS7 gives

    partial_t phi+v*.grad_x phi
           <=A+C_(d,sigma,Lambda) b^(sigma/2)
                                               (h*)^(1-sigma/2). (VPE9)

All positive far receivers have been retained in establishing VPE8;
VPE9 only discards a nonnegative contribution afterward. Also
`|v*-c0|<=sqrt(V_b/b)` and `h*<=V_b`. Eliminating that unknown
contact velocity gives the scalar lower-test inequality

    partial_t V_b+c.grad_x V_b
       -sqrt(V_b/b)|grad_x V_b|
        <=A+C_(d,sigma,Lambda) b^(sigma/2)
                                               V_b^(1-sigma/2). (VPE10)

Its interpretation is exactly the lower-test interpretation already
specified. VPE9 is stronger: it holds for EVERY active minimizing
velocity, with its actual h*, not only for some vector in the ball
used in VPE10.

For completeness, if A_H is the full absolute original paired
curvature at this contact, VPE7--8 imply the explicit bound

    A_H <= (2/lambda)[A-partial_t phi-v*.grad_x phi]
           +C_(d,sigma,lambda,Lambda) b^(sigma/2)
                                               (h*)^(1-sigma/2). (VPE11)

The whole RHS is nonnegative by its derivation; replacing the
bracket by its absolute value is a harmless weaker form. The finite
full positive receiver integral also gives H(t0,x0,v)<infinity for
Lebesgue-almost every v, exactly at this original (t0,x0).

## 4. What this improves and what it does not

VPE2 does not create a new spatial contact image. Its finite spatial
projection is exactly VPE3. VPE10 records explicitly the price for
that preservation: the true material velocity is a minimizer v*,
and the scalar reduction has a velocity uncertainty
`sqrt(V_b/b)` and the finite source `C b^(sigma/2)V_b^(1-sigma/2)`.

For a fixed finite original H(t,x,c), increasing b does make
`V_b(t,x,c)<=H(t,x,c)` while the uncertainty tends to zero. This
pointwise observation does NOT provide uniform height control at
neighboring projected points, nor a transport propagation theorem.
The source coefficient also increases with b.

The original difficulty remains that finite lower-test points can
approximate a prescribed finite point while their times and positions
move. The finite projection is only an F_sigma set, and neither
VPE4 nor VPE10 proves that it is open or has a common positive-measure
part with another such projection. A dense projection alone would
not force the two EPI finite domains to intersect.

A concrete continuation is to analyze the FAMILY VPE9 for all b and
c, together with the exact original velocity-fiber consequence, as
a projected finiteness or viability problem. Any successful use must
retain the unknown contact velocity or prove the needed control of
it; replacing it freely by c would reintroduce the missing transport
term. No such replacement or target conclusion is made here.
