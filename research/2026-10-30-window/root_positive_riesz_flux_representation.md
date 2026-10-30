# A positive matrix flux for supercritical jump order, and the exact recovery debt

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary representation, author reconstructed; independent
audit requested. This is not a regularity theorem for the unrestricted target.
It replaces an infinite mark row by a finite positive matrix only after a
velocity potential of the occupation measure. That change of dependent
measure is essential and remains present in every formula below.

## PRF1. Setting and statement

Fix d>=1 and 1<sigma<2, set a=2-sigma in (0,1), and let

    L_k f(v)=(1/2) integral D_w f(v) k(v,w)|w|^(-d-sigma)dw,
    lambda<=k(v,w)<=Lambda,       k(v,w)=k(v,-w).

Time, position and predictable history may be retained as parameters;
for an actual occupation law first condition the row on its current phase.
This preserves bounds and evenness and gives the usual forward equation.
No regularity in any parameter or mark is imposed.

Normalize the Riesz potential I_a by Fourier multiplier |eta|^(-a),
so its positive kernel is kappa_(d,a)|z|^(a-d), where

    kappa_(d,a)=Gamma((d-a)/2)/(2^a pi^(d/2) Gamma(a/2))>0.

The restriction a<1<=d ensures this is the ordinary positive Riesz kernel.
Let c_sigma=integral(1-cos(w1))|w|^(-d-sigma)dw and fix c=lambda/2.
For a finite nonnegative velocity measure mu, put rho=I_a mu and define

    b(v,z)=integral_0^1 (1-theta) theta^(sigma-2)
                                      [k(v,z/theta)-c]dtheta,

    Q_res(u)=integral (z tensor z)/|z|^2 * |z|^(a-d)
                                      b(u-z,z) mu(d(u-z)),
    Q(u)=c*c_sigma*rho(u)*Id+Q_res(u).                 (PRF1.1)

The last integral is equivalently an integral over departure v, with z=u-v.
All scalar and matrix measures below are locally finite; densities in u
are understood almost everywhere. There is a measurable symmetric matrix A
such that Q=A*rho and

    c*c_sigma*Id <= A <=
      [c*c_sigma+(Lambda-c)/(kappa_(d,a)*sigma*(sigma-1))]*Id. (PRF1.2)

In distributions on velocity space,

    L_k^* mu = sum_(i,j) partial_(u_i u_j) Q_ij
             = sum_(i,j) partial_(u_i u_j)(A_ij rho). (PRF1.3)

For a kinetic occupation measure the exact interior forward equation is
therefore

    (partial_t+v.grad_x) mu = partial_(v_i v_j)(A_ij I_a^v mu). (PRF1.4)

This equation has mu, not rho, in its time and transport terms.

## PRF2. Absolute Taylor formula for the positive remainder

For f smooth and compactly supported, centered Taylor expansion gives

    D_w f(v)=integral_0^1(1-theta) w_i w_j
                    [partial_ij f(v+theta w)+partial_ij f(v-theta w)]dtheta.

The two terms have equal integrals against the even remainder k-c.
The pairing factor one half consequently cancels their multiplicity.
Substitute z=theta*w in the remaining term. The Jacobian, two powers of w
and stable density contribute theta^(sigma-2). Thus exactly

    L_(k-c) f(v)=integral partial_ij f(v+z)
                  (z_i z_j)/|z|^2 * |z|^(a-d) b(v,z)dz. (PRF2.1)

The elementary integral is

    integral_0^1(1-theta)theta^(sigma-2)dtheta=1/[sigma*(sigma-1)].

Hence 0<=b<=(Lambda-c)/[sigma*(sigma-1)]. The absolute Taylor integral
is bounded by a fixed multiple of the convolution of |D^2 f| with
|z|^(a-d). This convolution is bounded on all departure velocities:
the kernel is locally integrable and decreases at infinity, while the
test Hessian is compactly supported. Absolute Fubini is therefore valid
also after integration against any finite mu. Its adjoint is Q_res.

If one applied this Taylor formula to the entire row, the resulting flux
would not be uniformly elliptic relative to its scalar trace. For mu=delta_0,
its matrix at u!=0 is rank one in the direction u. This is why the scalar
baseline is represented differently in the next step.

## PRF3. Isotropic baseline and measure-level ellipticity

The Fourier identities on compact smooth tests are

    L_0=-c_sigma*(-Delta)^(sigma/2),
    Delta I_a=-(-Delta)^(sigma/2).

Thus the c-baseline contributes the isotropic positive flux
c*c_sigma*rho*Id, not its alternative rank-one Taylor flux. The residual
in PRF2 is positive semidefinite and, because theta tensor theta<=Id,

    0<=Q_res<=
       (Lambda-c)/(kappa_(d,a)*sigma*(sigma-1))*rho*Id.

This proves the positive matrix bounds and the exact adjoint identity.
The two representations of the baseline have the same second divergence;
matrix fluxes themselves are not unique.

For a finite measure in (t,x,v), disintegrate with respect to its spacetime
projection. Convolving each conditional velocity probability with the
positive Riesz kernel defines rho relative to that same projection and
Lebesgue velocity. Integration over any compact velocity set is uniformly
bounded in the departure velocity, so rho and Q are locally finite. The
matrix Radon--Nikodym derivative A=dQ/d(rho) has PRF1.2 on its full-measure
domain. It may be defined arbitrarily inside those bounds elsewhere.
This gives the measurable matrix statement without assuming a phase density
or a velocity moment for mu.

The spacetime projection of rho restricted to ANY nonempty open bounded
velocity ball has exactly the same null sets as the spacetime projection
of mu: the positive kernel has a finite strictly positive integral over
that ball from every finite departure velocity. There is no uniform lower
comparison constant over arbitrarily large departure velocities. If phase
AC of rho could be proved, spatial AC of mu would follow; that implication
alone supplies no quantitative communication bound.

## PRF4. The conjugated transport is a principal-order term

Recovering mu from rho requires the distributional identity

    mu=(-Delta_v)^(a/2)rho.

The potential equation is therefore a fractional-mass equation,

    (partial_t+v.grad_x)(-Delta_v)^(a/2)rho
                                  =partial_(v_i v_j)(A_ij rho). (PRF4.1)

Even formally applying I_a to this equation does not produce the local
kinetic adjoint equation for rho. To specify the commutator unambiguously,
use the Fourier convention hat f(eta)=integral exp(-i eta.v)f(v)dv,
initially for smooth functions with velocity Fourier support away from zero.
Multiplication by v_j is i partial_(eta_j), and a direct calculation gives

    I_a (v_j partial_(x_j)) I_a^(-1)
      =v_j partial_(x_j)+a partial_(v_j)(-Delta_v)^(-1) partial_(x_j).

Consequently the formal equation for rho is

    [partial_t+v.grad_x
           +a grad_v(-Delta_v)^(-1).grad_x]rho
                    =partial_(v_i v_j) I_a(A_ij rho). (PRF4.2)

This displayed Fourier identity is not asserted without low-frequency
localization for an arbitrary probability measure. Its point is the
principal symbol and the missing term, not an unproved global inverse
Laplacian on an infinite-mass potential.

Under the target kinetic dilation, grad_x has order 1+sigma and
grad_v(-Delta_v)^(-1) has order minus one. Their product has order sigma,
the SAME order as the diffusion. It is not a lower-order remainder for LFC.
The right side is also nonlocal; positive A alone does not turn it into
the local matrix diffusion used in the Gaussian adjoint argument.

## PRF5. Exact scope and limits

The representation is valid for every measurable increment-even row when
sigma>1, with constants depending only on d,sigma,lambda,Lambda. It does
not require a raw radial or Hilbert factorization. Its finite matrix acts
on I_a mu and cannot be silently substituted for a coefficient acting on
mu. The HPS phase-singular actual examples are consistent with PRF1.4:
regularity of a potential does not imply regularity of its fractional
derivative. In particular the representation supplies no universal phase
density theorem, scalar forward defect or classical Holder estimate.

At sigma<=1 the positive absolute Taylor rearrangement used here has a
divergent integral at theta=0. The original stable generator is still
well defined on compact smooth tests by cancellation, but that cancellation
does not justify this positive-flux Fubini argument. No extension to those
orders is claimed.

The concrete remaining analytic question is whether the positive pair
(mu,rho=I_a mu) and PRF1.4 supply a spatial estimate without recovering
full phase regularity of mu. Any such argument must retain the critical
transport commutator or work directly with the fractional-mass equation.
