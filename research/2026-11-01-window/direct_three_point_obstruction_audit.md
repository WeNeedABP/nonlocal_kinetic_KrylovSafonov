# Independent audit of the kinetic midpoint-contact obstruction

Date: 2026-11-02. Auditor: `/root/direct_route`.
Source: `direct_three_point_midpoint_obstruction.md`, blob
`ddee517e77432bf4447b8b843e19a0ea4b2fd79e`.
Verdict: PASS TPM1--7 as a contact-coupling obstruction.

The triple transport identity has the stated sign: the two endpoint
transport errors are -h.grad_x f_++h.grad_x f_-=-partial_tau F.
Keeping scalar tau fixed also keeps the spatial offset fixed, so an
admissible receiving triple then requires the common synchronous jump.
Allowing tau to vary only removes this restriction in the precise
collinear situation stated; it does not remove the midpoint velocity
constraint. The enlarged independent-(Y,H) parameterization is correctly
distinguished from the scalar-tau family.

The key logarithmic moment identity is valid for completely arbitrary
joint Levy couplings. On the joint annulus, the extra coordinate moment
below epsilon costs at most epsilon^sigma times the OTHER-coordinate
tail rate; the omitted coordinate moment below R with another coordinate
above R costs at most R^sigma times that tail rate. Both are O(sum a_i).
Thus the leading coefficient is exactly a_i |S^(d-1)| log(R/epsilon).
Pointwise subadditivity for sigma<=1 and convexity for sigma>=1 give
the threshold 2^(max(1-sigma,0)). The displayed synchronous, axis, and
antithetic couplings prove its sharpness for the stated constant rows.

Above that threshold, the same annular identity plus the appropriate
triangle inequality forces a positive critical sigma-moment of the
midpoint defect on every sufficiently wide logarithmic annulus. In the
sigma>=1 case Minkowski is being used on a finite measure annulus with
finite moments, so there is no subtraction of separate infinite stable
moments. The bound remains uniform in scale and in the choice of coupling.

For the regularized alpha-power penalty, discarding |D|<=delta costs
only a structural constant in the critical moment. The fixed annular
width can be enlarged to dominate that cost, leaving |D| in
(delta,2Ldelta]. Comparing alpha and sigma powers there gives exactly
c delta^(alpha-sigma). Its gradient at zero is zero, so the original
coordinate compensation adds no missing term. Its full integral is
finite at each positive delta by the small quadratic and large
alpha-power bounds, while the lower bound diverges as delta decreases.

This is a rigorous failure of the obvious exact/soft midpoint
nonlocal-contact mechanism, despite its exact transport cancellation.
It is not a classical solution violating Holder regularity. In
particular the new CCE separate nonlinear energies could only be used
here after an explicit estimate paying this stable-order defect;
the audit neither supplies nor assumes that estimate.
