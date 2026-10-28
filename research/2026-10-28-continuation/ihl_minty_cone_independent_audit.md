# Independent audit of the Minty cone cancellation example

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in MCB's scoped positivity countertest.

Audited file: `minty_boundary_cone_cancellation.md`, Git blob
`44c6fe4230faea8fbfa29a2620c3ca7176ee152e`.

For U(t,y)=a sqrt(t^2+y^2), the displayed Hessian is O(1/r), hence
locally integrable in the plane. The integration-by-parts boundary
term from a deleted radius-epsilon disk is O(epsilon), so no Hessian
atom is missing. Its rank-one pressureless representation is exact
away from the null line t=0.

With theta the polar angle, H_y=-a cos(theta)sin(theta)/r and
H_t=a sin(theta)^2/r. On the two active quadrants, the current is
indeed radial with coefficient g=-a sin(theta); its time component
is nonnegative. Radiality removes normal jumps across sector rays.
The only possible physical divergence is at the origin, and its
mass is integral g dtheta=-a+a=0. Thus the global divergence is
exactly zero, not merely zero off the origin.

The explicit prox map is G(s)=(1-a/|s|)_+s. Its complement P is the
identity inside the disk and a times the radial unit vector outside.
Inside, the hinge current built from P_1 is zero because its second
coordinate derivative is zero. Outside, direct differentiation gives
the same radial expression g(theta)e_r/|s|. Testing against a compact
smooth phi leaves the inner boundary term

    integral g(theta) phi(a e_r) dtheta.

This is the asserted circle density -sin(theta) on the active sectors
with respect to arc length. Its positive and negative masses are
both a. The circle collapses to the origin under G, so its signed
pushforward vanishes exactly. There is no omitted exterior boundary
or sector-ray contribution.

The example therefore refutes positivity of the canonical lifted
boundary inferred solely from positivity of the physical boundary.
It has finite lifted variation 2a and zero physical source, so it
does not refute existence of a finite Radon lift or the regular-part
identity sought in MAR. It also does not satisfy positive stable
hinge production. The fixed-time focusing atom at t=0 is an explicit
additional obstruction to interpreting it as an actual stable law.
