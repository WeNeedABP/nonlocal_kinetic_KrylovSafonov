# Independent audit of rank-pressure compression

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Result: **NO_GAP_FOUND** in the exact identities and actual initial-time
diagnostic, with the integrated-trace limitation retained.

Frozen source: `rank_derivative_pressure_compression_probe.md`, blob
`6d48ad15f2256321d113b11809d76e6f1729c8f2`.
The entire source was read and its algebra was independently reconstructed
from RDM, including the numerical coefficient in RPC2.1.

## RCA1. Exact pair drift

Swapping the independent copies changes phi_r'(Y) to its negative and
leaves W^2 unchanged. Averaging the two expressions gives exactly one
half of the difference of Phi'(q) values. For quadratic Phi the stated
independent-third-copy expression is the difference of the two conditional
first moments defining q. It carries no sign determined by Y alone.

## RCA2. Actual-law high-frequency example

The prescribed initial X density and conditional two-point velocity law
have uniformly compact support. Adding the fixed symmetric truncated
stable process gives a genuine kinetic law with positive finite
quadratic source independent of k; no auxiliary process replaces it.

For the periodic initial moment fields, Gaussian convolution gives
p=c0, j=c0 a A sin(kx), and
P=c0[theta0+a^2/2+b A cos(kx)-(a^2/2)B cos(2kx)].
Thus q=c0(V-a A sin(kx)) and

    a_(r,x)=c0 k[-b A sin(kx)+a^2 B sin(2kx)
                                            -2a A V cos(kx)].

The first product contributes
-pi c0^3 a b A(1-A)k after averaging V. The final product contributes
-2pi c0^3 a b A k; all terms with theta0, sin(kx)sin(2kx), or
cos(kx)sin^2(kx) integrate to zero. Their sum is precisely
-pi c0^3 a b A(3-A)k. This checks the coefficient, sign and density
normalization in the frozen source.

For the real-line compact initial law, truncating a bounded periodic
field to [0,2pi] changes its Gaussian convolution in L1 on that interval
by O(r), and its differentiated convolution by O(1). These follow by
integrating the omitted tails over distance to the two endpoints. The
periodic derivatives are O(k), while q and V are uniformly bounded at
the initial time. Every product error is therefore O(1)+O(kr)=O(1).
The previously absent term V^2 p_x is included in this derivative-error
bound. Consequently the leading O(k) result holds for the actual law.

For Phi=q^2/2 the actual jump contribution is exactly
(a_2/2)E[p_r(X_0)^2], uniformly bounded since p_r<=c0. A fixed smooth
convex truncation of Phi can agree with the quadratic on all initial
q values and all q+p_r w for |w|<1, preserving both initial terms while
making derivatives bounded. Thus the right entropy derivative exists
and can have either transport sign of size k. This refutes a universal
instantaneous sign or uniform absolute bound by the fresh source alone.

## RCA3. Pressure identity and scope

The exact moment equations yield Dp=-p u_x and
Dtheta=a/p-2theta u_x-(C3)_x/p. Applying the product rule to
H=p^b theta^aExp, then adding H u_x to pass to conservative form,
gives compression coefficient b+2aExp-1 exactly. Integrating the cubic
flux produces the derivative of p^(b-1)theta^(aExp-1) with the displayed
positive sign. Thus b+2aExp=1 is the precise cancellation line.

A rank derivative of degree ell has density scaling
p^(ell+1)theta^(ell/2), giving coefficient 2ell. For ell=2 its energy
has a factor one half, so the resulting zero-blur compression agrees
with the independently checked quadratic example. For other degrees
the source correctly calls this a moment-scale proxy, not an exact
identity for arbitrary conditional velocity distributions.

The diagnostic is only at the initial instant. It does not show that
the O(k) rate persists for a fixed time interval, violates the desired
product-space uniform integrability, or supplies an immutable tag.
The natural compression-canceling family still has the wrong density
scaling and an uncontrolled cubic flux; no impossibility of all other
corrections is inferred.
