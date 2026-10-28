# A positive Hamiltonian chain defect for the finite actual hinge source

Date: 2026-10-28. Author: `/root/final_minty_audit`.
Status: exact source-sensitive auxiliary lemma; independent audit requested.
The lemma proves a sign and a finite measure, not the zero defect required
for level preservation or a tangential Minty lift.

## PCD1. Statement

Let U be convex and locally C1 and W2,1 in a planar domain with coordinates
`z=(t,y)`. Put

    H=U_t,   r=H_t>=0,   p=H_y,
    C+=(p_+, -r 1_{p>0}).

Assume the distribution `div C+=q` is a locally finite signed Radon
measure. Then the distribution

    D := div(H C+) - H q                              (PCD1.1)

is a NONNEGATIVE locally finite Radon measure. Products in this formula
are legitimate: H is continuous and locally bounded, C+ is locally L1,
and q is a locally finite measure. No product of two L1 Hessians is used
to define D. Neither positivity of q nor the rank-one Hessian assumption
is needed for this sign lemma.

Set `J grad H=(p,-r)` and `C-=C+-J grad H`. Then `div C-=q`, and

    div(H C-) - H q = D.                              (PCD1.2)

In the actual whole-graph setting, `p=r=0` wherever the threshold
velocity is attained, so `C-=(p_-,r 1_{p<0})` is the other forward-time
quadrant hinge current. Thus both actual hinge currents have the SAME
nonnegative chain defect. This equality supplies no cancellation of D.

## PCD2. Convex C1 controls the localized pair error

Let `mu=trace D²U` be the nonnegative locally integrable Hessian trace.
On a fixed compact set with a buffer, positivity of the Hessian gives
`r<=mu` and `|p|<=mu`. Let omega be a modulus of continuity of grad U
on this buffer. A smooth radial cutoff equal to one on B_epsilon(z)
and supported in B_(2epsilon)(z) gives

    integral_(B_epsilon(z)) mu
      <= C epsilon omega(2epsilon).                  (PCD2.1)

Indeed integrate `Delta U` against the cutoff, subtract the constant
vector grad U(z) in the integration by parts, and bound the cutoff
gradient by C/epsilon on an area O(epsilon²). The left side is bounded
by this cutoff integral because mu is nonnegative. Therefore, for a
nonnegative symmetric smooth convolution kernel eta_epsilon supported
in B_epsilon,

    sup_z (eta_epsilon * mu)(z)
       <= C omega(2epsilon)/epsilon.                  (PCD2.2)

All suprema concern the smaller compact set. This is the extra estimate
which a generic pair of L1 Hessian entries would not provide.

## PCD3. Exact symmetrization and positivity

Write `H_epsilon=eta_epsilon*H`. For a nonnegative smooth compactly
supported test chi, let

    I_epsilon = integral chi C+ dot grad H_epsilon.

This integral is finite for each epsilon. The distributional identity
for q, tested against the smooth function chi H_epsilon, gives

    I_epsilon = -integral H_epsilon C+ dot grad chi
                -integral chi H_epsilon dq.

Local uniform convergence of H_epsilon to H identifies its limit with
`<D,chi>`. To determine its sign, symmetrize in two points z,z' using
eta_epsilon(z-z'). Write primes for values at z'. The integrand before
the symmetric average is

    chi(z) [p_+(z) r(z') - r(z) 1_{p(z)>0} p(z')].

When both p and p' are positive, its symmetric average is

    1/2 (chi-chi') (p r' - r p').                     (PCD3.1)

When exactly one is positive and the other is nonpositive, the
symmetric average is nonnegative, because r,r' and chi,chi' are
nonnegative. When neither is positive it is zero. This includes the
case p=0 with r possibly positive; no rank-one identity is needed.

The absolute value of the potentially negative same-sign term is bounded
by

    C ||grad chi||_infinity epsilon
      integral_K mu(z) (eta_epsilon*mu)(z) dz
       <= C ||grad chi||_infinity ||mu||_(L1(K'))
                   omega(2epsilon),                 (PCD3.2)

where K' is one fixed buffered compact set. The bound tends to zero.
Consequently `<D,chi>>=0` for every nonnegative chi. A positive
distribution is a locally finite nonnegative Radon measure. A cutoff
equal to one on a smaller compact set also gives the finite local bound

    D(K) <= ||H||_infinity
        (integral |grad chi| |C+| + integral chi d|q|).

This proves PCD1. The last bound follows directly from (PCD1.1), after
the nonnegativity has been established; it does not assume an a priori
bound for a Hessian-product integral.

## PCD4. The opposite hinge gives the same defect

The continuous locally bounded W1,1 function H obeys the ordinary
Sobolev chain rule

    H J grad H = J grad(H²/2).

Its distributional divergence is zero. Since `C+-C-=J grad H`, both
currents have the same divergence q, and subtracting their two
expressions (PCD1.1) gives zero. This proves (PCD1.2).

When q is the actual positive absolutely continuous hinge source,
the formula is a source-sensitive normal-current identity

    div(H C±) = H q + D,   D>=0.

If H has one sign on a patch, this also determines a one-sided source
inequality there. It does not imply that D vanishes. The two signs of
the hinge do not provide opposite inequalities: they produce the same
positive defect. Thus invoking both hinge currents does not close the
level-preservation gap.

## PCD5. Exact remaining obligation

MTL's path criterion requires H constant on the normal-current curves,
or an alternative construction of a finite tangential lift. The sign
estimate above permits positive continuous singular variation and does
not prove this criterion. One needs an additional estimate forcing D=0
and a justified chain rule or curve-disintegration consequence of that
zero defect; these steps are not supplied here. In particular neither
positivity and absolute continuity of q alone, nor cancellation between
the two hinge orientations, has been shown to eliminate D.
