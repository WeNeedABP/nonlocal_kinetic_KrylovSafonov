# Long one-sign logarithmic blocks require exponentially large contrast

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written auxiliary estimate; independent audit requested.
Abbreviation: LSB.

CED controls opposite radial extrema at comparable radii. This note
tests a different situation: a zero phase followed, toward larger
receiving radii, by a very long interval of one sign. The exact radial
logarithmic jump measure has an exponential tail. The first opposite
sign can then contribute exponentially less curvature than an earlier
nontrivial same-sign interval. A fixed upper ellipticity ratio cannot
compensate that loss.

In particular, stretching one fixed sign-changing periodic shape to
longer and longer logarithmic periods cannot evade the degree floor.
This is a concrete radial-profile result, not a general kinetic theorem.

## LSB1. Exact local-in-phase statement, including the actual source

Fix d>=1, 0<sigma<2, q=1+sigma, and fixed cutoff functions as in UPD.
Let chi be C2, globally valued in [-1,1]. It need not be periodic.
For A>0, 0<p<=sigma/2, and r>0, use the complete stationary profile

    f_r(x,v)=A rho_r(x,v)^p chi(log(1/rho_r(x,v)))
                                             eta_x(x)eta_v(v),
    rho_r(x,v)=[|x|^2+(|v|^2+r^2)^q]^(1/(2q)).          (LSB1)

Suppose an actual radius rho>=r has phase theta=log(1/rho) with

    chi(theta)=0,
    chi(theta-tau)<=0                 for 0<tau<B,
    chi(theta-tau)<=-eta              for T<=tau<=T+1, (LSB2)

where eta>0 and 1<=T<T+1<B. The same assertion holds with all signs
reversed. At velocity zero take the actual source

    x=sqrt(rho^(2q)-r^(2q))e_1.                         (LSB3)

Assume this source and all receiving velocities corresponding to
T<=tau<=T+1 lie in the cutoff-one region. A sufficient condition is

    rho e^(T+1)<=c_q,                                  (LSB4)

with c_q>0 fixed sufficiently small. It also places the source in the
original spatial/velocity interior. No cutoff-one condition is needed
for the remote positive receiving tail.

For every admissible realization of LSB1, with actual essential source
bound H and any Borel increment-even row lambda<=k<=Lambda,

    H >= A rho^(p-sigma)
        [c_(d,sigma) lambda eta e^(-(sigma-p)T)
                   -C_(d,sigma) Lambda e^(-(sigma-p)B)]. (LSB5)

The right side may be negative, in which case it is only a trivial
inequality. Its force is quantitative when B-T is large. All constants
are independent of r,rho,p,chi and its derivatives, T,B, and eta.

## LSB2. Exact log-radius measure and its uniform exponential tail

At the source in LSB3 put a=r/rho in [0,1], and write w=rho y.
The actual receiving radius is rho Phi_a(y), with

    Phi_a(y)=[1-a^(2q)+(a^2+|y|^2)^q]^(1/(2q)).

Both receiving values agree at zero velocity. Set tau=log Phi_a.
As reconstructed in UPD, polar integration of the full stable measure
gives |S^(d-1)| W_a(tau)d tau, where

    B_a(tau)=e^(2q tau)-1+a^(2q),
    W_a(tau)=e^(2q tau)B_a(tau)^(1/q-1)
                    [B_a(tau)^(1/q)-a^2]^(-(sigma+2)/2). (LSB6)

Uniformly in 0<=a<=1 and tau>=1,

    c_(q,sigma)e^(-sigma tau)<=W_a(tau)
                                <=C_(q,sigma)e^(-sigma tau). (LSB7)

Indeed B_a is comparable to e^(2q tau), with fixed positive comparison
constants because tau>=1. Its 1/q power is comparable to e^(2tau),
and subtracting a^2<=1 preserves comparable positive bounds there.
Substitution into LSB6 gives the exact exponential power
`2q+(2-2q)-(sigma+2)=-sigma`. This proof is uniform as a tends to zero.

Since p<=sigma/2, write delta=sigma-p in [sigma/2,sigma). Then
the integral of e^(p tau)W_a over [b,infinity), for b>=1, is at
most C_sigma e^(-delta b), and its integral over [t,t+1], t>=1,
is at least c_sigma e^(-delta t). The bounded factors 1/delta and
1-e^(-delta) have been absorbed into constants depending only on sigma.

## LSB3. Keep the whole positive and negative curvature

At the source the departure value is zero. Thus every receiving
increment is exactly the receiving value, including its true cutoff:

    A rho^p e^(p tau)chi(theta-tau) eta_v(w),

with eta_x(x)=1. For tau<B this increment is nonpositive by LSB2;
multiplication by eta_v in [0,1] preserves that sign. Consequently
the complete normalized positive curvature P obeys

    P<=|S^(d-1)| integral_B^infinity e^(p tau)W_a(tau)d tau
                                      <=C e^(-delta B). (LSB8)

This includes the entire true remote velocity exterior. No positive
curvature was discarded or replaced by a selected leading interval.

On the controlled receiving interval [T,T+1], the cutoff is exactly
one and the value is at most -eta. The complete negative curvature N
therefore obeys

    N>=eta|S^(d-1)| integral_T^(T+1)e^(p tau)W_a(tau)d tau
                                  >=c eta e^(-delta T). (LSB9)

All additional negative curvature only strengthens this estimate.
The masses are normalized by A rho^(p-sigma). Because at v=0 both
receivers coincide, there is no missing factor one-half in LSB8--9.

The source is stationary with v=0, so its material derivative is
zero. The maximal possible full generator is

    A rho^(p-sigma)(Lambda P-lambda N).

Since the actual generator is -h, its lower bound -H gives LSB5.
For the sign-reversed block, use the minimal generator and its upper
bound H instead. This proves both versions with the same constants.

The essential-source issue is treated exactly as in UPD and CED:
the full extremal operators of each fixed smooth bounded profile,
and its classical material derivative, are continuous. Their
almost-everywhere inequalities therefore hold at the chosen actual
source. No pointwise representative of h is being sampled on a
null set without this extension.

## LSB4. Necessary contrast for a fixed block before the scale limit

Suppose B,T,eta,p are fixed, and the same sign-block geometry occurs
at source radii rho_j decreasing to zero, with LSB4 holding. If A>0
is fixed and H is uniformly bounded, LSB5 forces

    Lambda/lambda >= c_(d,sigma) eta
                         exp[(sigma-p)(B-T)].           (LSB10)

For strict failure of this inequality the source norm diverges at
least as a positive multiple of A rho_j^(p-sigma). Equivalently,
the contrast must grow exponentially in the log-distance from the
controlled negative interval to the first possible positive phase.

The finite-H assertion LSB5 is the primary result when B,T,eta or A
vary with the family. LSB10 must not be applied after silently changing
those parameters with rho. In particular an adverse phase that has
moved outside the cutoff-one region is not covered by this test.

## LSB5. Stretching one fixed periodic shape cannot bypass the floor

Let phi be any fixed C2 periodic function of period P>0 with range
[-1,1] and attained extrema +1,-1. Let

    chi_L(theta)=phi(theta/L),       L>0.               (LSB11)

Choose a connected negative component (alpha,beta) of {phi<0}
which contains a point where phi=-1, using a real-line lift of the
periodic variable. Its endpoints are finite, with phi(beta)=0,
because phi takes positive values elsewhere in each period.
Set b=beta-alpha>0. Choose fixed 0<a_1<a_2<b and eta>0 so that

    phi(beta-u)<=-eta for a_1<=u<=a_2.

At every phase theta=L(beta+nP), chi_L(theta)=0, and the receiving
shape is nonpositive for 0<tau<bL. For all sufficiently large L,
the unit interval [a_1 L,a_1 L+1] lies in [a_1 L,a_2 L], and its
left endpoint is >=1. Apply LSB10 with

    B=bL,          T=a_1 L.

At every fixed L and p, these zero phases are attained at actual
source radii tending to zero as n increases, for instance at the
center with r_n=exp[-L(beta+nP)] and rho=r_n. More generally, for
each sufficiently small r a zero phase lies at rho in [r,e^(LP)r],
so no special center-phase sequence is essential.

For a bounded-forcing full small-r realization at fixed L,p, the
necessary contrast is therefore

    Lambda/lambda >= c_(d,sigma)eta
                        exp[(sigma-p)(b-a_1)L]
                    >=c_(d,sigma)eta exp[c_(sigma,phi)L]. (LSB12)

Here c_(sigma,phi)=(sigma/2)(b-a_1)>0. All cutoff conditions hold
at sufficiently small r for each fixed L; no interchange of L and r
limits has been used. Thus at one fixed ellipticity ratio, all
admissible fixed-stretch full families have L bounded above by a
finite constant depending only on that ratio and the fixed shape.
The bounded-period floor CED then gives a positive degree threshold
for this entire fixed-shape stretching strategy. Shortening the
period is already included by CED, which needs no lower period bound.

This conclusion concerns the full small-r families at each fixed L.
For a diagonal family L=L_r, one must use LSB5 with its actual
source radius and verify the cutoff condition and source normalization.
There is no blanket conclusion for arbitrary diagonal nonperiodic
shapes whose only adverse phases have escaped to macroscopic radii.

### A quantitative sharpening at a transversal zero

If phi(beta)=0, phi'(beta)>0, and phi(beta-u)<=0 for 0<u<b,
then for some fixed m,b_0>0,

    phi(beta-u)<=-m u for 0<=u<=b_0.

For large L, on 1<=tau<=2 this gives
`phi(beta-tau/L)<=-m/L`, while positive receiving curvature remains
confined to tau>=bL. The same proof gives the stronger restriction

    Lambda/lambda >= (c_(d,sigma)m/L)
                                      exp[(sigma-p)(bL-1)]. (LSB13)

This uses an exact one-sided derivative bound from continuity of
phi', not a truncated expansion of the full generator. Flat or
infinitely flat zeros are already covered by LSB12 without any such
derivative hypothesis.

## Scope and dependency record

Dependencies: the exact zero-velocity radius and log-measure formulas
in UPD, frozen Git blob d95f58a5f56bb4957548c0ca8de47575e15177dc,
independently audited in counter_audit_uniform_periodic_shape_floor.md;
and the bounded-period consequence of CED, frozen Git blob
223462b64756c5c681e7b71b45977a926076a07f, independently audited in
counter_audit_comparable_extrema_floor.md. LSB2 reconstructs the
measure formula and proves the new global tail bound directly.

The result is not an unrestricted renewal theorem for arbitrary
one-sided log-radius equations. In particular it does not prove an
oscillation-decay estimate when signs alternate in increasingly small
or differently normalized blocks, nor when no controlled negative
receiver interval remains below the cutoff scale. It gives a proved
large-period obstruction for a concrete proposed fixed-contrast
counterexample mechanism and an exact finite-H inequality for future
diagonal designs.
