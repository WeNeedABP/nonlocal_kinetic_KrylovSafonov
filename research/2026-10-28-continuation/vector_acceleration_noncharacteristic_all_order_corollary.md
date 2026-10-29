# All-order vector acceleration away from phase-characteristic velocities

Date: 2026-10-28. Author: /root/lph_audit.
Status: complete proper-class corollary; independent audit requested.
Dependencies: VAP3--5 in `vector_acceleration_bounded_ratio_holder.md`,
QPU's original-classical failure/LSP bridge, and DMT.
The unrestricted target remains unresolved.

## VAC1. Statement

For a real a and q=(q1,q_perp), define the deterministic phase-speed gap

    m(a,q1)=inf{|a+q1 t+u|: 0<=t<=1, |u|<=1}.

Equivalently this is the distance of the interval
a+q1[0,1] from [-1,1], with value zero when they intersect. Fix B<infinity
and assume

    |q_perp| <= B[|q1|+m(a,q1)].                         (VAC1.1)

For EVERY 0<sigma<2, the authoritative target's classical Holder estimate
holds for the coefficient class

    K(t,x,v,v+w)=kappa(x1+a t+q1 t^2/2, v+qt, w),         (VAC1.2)

with constants depending only on d,sigma,lambda,Lambda,B. The function
kappa is arbitrary measurable in exactly the displayed arguments and
satisfies the original increment evenness and stable bounds.

This includes the exact-ratio class |q_perp|<=B|q1|. It also includes
genuinely transverse accelerations when q1=0, provided |a|>1 and

    |q_perp|<=B(|a|-1).

Those parameters cannot be reduced to longitudinal acceleration by the
phase-preserving simultaneous shear used in VAP1, because q1=0 but
q_perp need not vanish. The strict phase-speed gap pays their blowup
control instead.

## VAC2. Parameter control at every stable order

Consider the total original-cylinder kinetic rescaling from QPU/VAP,
with r<=1 and original center satisfying 0<=t0<=1 and |v01|<=1. Its
parameters are

    a_r=(a+q1 t0+v01)/r,   q_r=q r^(sigma-1).

By the definition of m,

    m(a,q1)<=|a+q1 t0+v01|=r|a_r|.

Consequently (VAC1.1) gives the exact estimate

    |q_perp,r|
      <=B[|q1,r|+m(a,q1)r^(sigma-1)]
      <=B[|q1,r|+r^sigma |a_r|]
      <=B[|q1,r|+|a_r|].                               (VAC2.1)

No inequality r^(sigma-1)<=1 was used. This is precisely why the
subcritical obstruction of VAP6 does not occur in this class.
If the unrescaled realization is retained (r=1), the same conclusion
follows by taking an admissible original center; alternatively
m(a,q1)<=|a| immediately bounds |q_perp| by B(|q1|+|a|).

Thus every normalized classical-failure sequence has either bounded
L_n=|a_n|+|q1,n| and bounded full q_n, or L_n tending to infinity with
delta_n=q_perp,n/L_n bounded. The total rescaling from the original
equation is used; no invariance of m on a repeatedly renamed enlarged
coordinate cylinder is asserted or required.

## VAC3. Apply the already proved two parameter alternatives

VAP3's bounded-parameter clock, smooth triangular drift cancellation,
nondegenerate arrival transport, and specific killed-law identification
use DMT at every order 0<sigma<2. Likewise VAP4--5's large-L energy and
transverse correction require only bounded delta_n; their proofs and
the actual truncation-drift estimate hold at every such order.

For each alternative those arguments give smooth densities for the two
specific confined tagged marginals of the same actual LSP law Q. The
original actual velocity-tube argument gives full support in a common
open arrival ball, while the arrival coordinates retain the spatial
binary label. The open dense positivity sets of the two continuous
densities contradict their required mutual singularity.

The sole use of sigma>=1 in the affine-cone theorem VAP1.2 was VAP2's
rescaling inequality for its additive constant. Equation (VAC2.1)
replaces that inequality without an order restriction. The same
quantitative compactness contradiction therefore proves the stated
Holder estimate with B-dependent structural constants. There is no
new approximate-solution hypothesis or hidden original time argument.

## VAC4. Boundary of the conclusion

When m(a,q1)=0 this corollary reduces to the all-order exact-ratio
condition. It does not cover fixed transverse acceleration at a
phase-characteristic center with q1=0, nor arbitrary uniformly growing
transverse acceleration. The latter family contains the unrestricted
lower-dimensional problem by
`phase_perpendicular_acceleration_full_target_reduction.md`.

The gap m is not assumed positive uniformly over the family: it may
decrease to zero, in which case (VAC1.1) reduces the permitted transverse
acceleration accordingly. The constants do not separately depend on
1/m, a, or q.
