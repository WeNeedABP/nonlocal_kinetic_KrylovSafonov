# A one-sided frequency energy and its exact signed collision question

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: exact smooth-scope identities and an UNPROVED potential premise.
Scope: d=1, 0<sigma<1, periodic mass label, spatially constant mass and
conditional mean at the instant of the transport calculation. The scalar
source-rate collision identity below is not a theorem for arbitrary radial
stable-like kernels. The original target remains unresolved.

## QEC1. The threshold TCH mixture is a nonnegative quadrant energy

Throughout this note the mass-label circle has length M=2pi, its Fourier
indices n are integers, and spatial Fourier coefficients are normalized
by (2pi)^(-1). Velocity Fourier transform is integral exp(-i xi v)f(v)dv.
Thus the spatial Parseval factor cancels the velocity inverse-transform
factor in the physical quadratic energy. A general circle length would
require the corresponding physical wave number 2pi n/M in QEC2.

Use spatial mass-label Fourier modes n and real velocity Fourier variable
xi, with transform exp(-i xi v) in velocity. For a smooth compact-velocity
posterior field pi_a, let Pi_n(xi) be its double Fourier transform. Its
nonzero spatial modes have Pi_n(0)=0. Write

    W_sigma(xi)=|xi|^(-1-sigma),
    E_rel=sum_(n!=0) integral |Pi_n(xi)|^2 W_sigma(xi)d xi,
    E_quad=sum_(n!=0) integral
       [1-sign(n)sign(xi)] |Pi_n(xi)|^2 W_sigma(xi)d xi. (QEC1.1)

Both are nonnegative, and 0<=E_quad<=2E_rel. Constants from the Fourier
normalization are omitted consistently in these definitions.
The even-power identity shows that E_rel is a positive multiple of

    M E_(pibar tensor pibar)|V-W|^sigma
                -integral_a E_(pi_a tensor pi_a)|V-W|^sigma da,

where pibar=M^(-1)int pi_a da. Thus its endpoint is paid by the global
second moment. The subtraction removes the spatial zero mode; it is not
an assumption that the global posterior has zero velocity mean.

At nonzero xi, the ordinary power kernels have transforms

    Fourier(|A|^sigma)=-C_even |xi|^(-1-sigma),
    Fourier(sign(A)|A|^sigma)
                 =-i C_odd sign(xi)|xi|^(-1-sigma),
    C_even=2 Gamma(1+sigma)sin(pi sigma/2),
    C_odd=2 Gamma(1+sigma)cos(pi sigma/2).           (QEC1.2)

These formulas follow by an exponential cutoff in the elementary cosine
and sine integrals, then removal at xi!=0; polynomial terms at xi=0 pair
to zero with the nonzero spatial modes. Hence C_even/C_odd=tan(pi sigma/2).
For the pair normalization P_h=(1/2)int K(a-c)E h(V_a-W_c)dcda, the
transport-canceling local-entropy/primitive mixture uses coefficient
2 C_even/C_odd=2 tan(pi sigma/2). After dividing by C_even its symbol is
exactly the bracket in E_quad. This fixes the mixing threshold rather
than treating two unrelated Cauchy constants as a sharp calculation.

## QEC2. Exact transport sign

At constant mass m0 and conditional mean b0, shift the mean to zero.
Physical transport is pi_tau=-m0 v partial_a pi, so

    partial_tau Pi_n=m0 n partial_xi Pi_n.

Integration by parts in xi yields

    (E_quad)_transport'
      =-m0(1+sigma)sum_(n!=0)|n| integral
         [1-sign(n)sign(xi)]|Pi_n(xi)|^2
                                      |xi|^(-2-sigma)d xi<=0. (QEC2.1)

The boundary term at xi=0 vanishes: Pi_n(xi)=O(xi), so its squared value
multiplied by W_sigma is O(|xi|^(1-sigma)). Its derivative integral is
locally integrable because sigma<1. Smooth compact-velocity data justify
the other operations; the identity then has the usual extended-energy
interpretation. The favorable sign is for the whole nonlinear posterior
field, not only an infinitesimal perturbation, because this energy is
quadratic in the field.

This is the unregularized constant-mass/mean shape calculation only.
A common regularization and the variable mass/mean terms remain obligations.

## QEC3. Scalar-rate stable collision: an exact negative-part reduction

Suppose, only in this subsection, the backward velocity generator is

    L_a phi(v)=a(a,v) L0 phi(v),
    lambda<=a(a,v)<=Lambda,
    Fourier(L0 phi)(xi)=-c_sigma |xi|^sigma phi_hat(xi).

The source rate may be arbitrary measurable in the mass label and velocity.
For smooth compactly supported data the forward collision tangent is
L0(a pi). This is a genuine source-dependent nondivergence kernel, but it
is the radius-independent scalar subclass, not the full target class.

Let P_quad have multiplier 1-sign(n)sign(xi) on n!=0 and zero on n=0,
and define the real potential

    U=|D_v|^(-1) P_quad pi.                        (QEC3.1)

Then the exact collision derivative is

    (E_quad)_collision'=-2 c_sigma integral a(a,v)pi_a(v)U(a,v) da dv.
                                                               (QEC3.2)

Indeed differentiate the positive quadratic energy and use the self-adjoint
Fourier multiplier. The |xi|^sigma collision factor changes the weight
|xi|^(-1-sigma) to |xi|^(-1), with no absolute value or discarded source
commutator. In particular,

    integral pi U=sum_(n!=0) integral
       [1-sign(n)sign(xi)]|Pi_n(xi)|^2 |xi|^(-1)d xi>=0.

Consequently

    (E_quad)_collision'
       <=-2c_sigma lambda integral pi U
          +2c_sigma(Lambda-lambda) integral pi U_-.        (QEC3.3)

The concrete unresolved premise is a bound for integral pi U_- in terms
of the fixed global mass and velocity moments, or another already paid
quantity. Such a bound is NOT proved here. Positivity of the quadratic
form integral pi U does not imply a bound for its negative part weighted
by an independently chosen source rate.

There is an explicit physical form of the potential. Let
F_a(v)=pi_a((minus infinity,v]) and use the periodic Hilbert transform
in a. Up to the fixed Fourier normalization,

    U(a,v)=-(1/pi)integral log|v-w|[pi_a-pibar](dw)
                                      +H_a F_a(v).        (QEC3.4)

This follows from the kernels of |D_v|^(-1) and
H_v |D_v|^(-1)=partial_v^(-1); H_a kills the velocity-primitive constants
and the global posterior term. Formula QEC3.4 isolates a local logarithmic
potential and a signed Hilbert transform of the posterior distribution
function. It is a specific potential inequality, not a renamed completed
occupation estimate.

For arbitrary radial kernels the Fourier source symbol depends on xi as
well as a,v. It cannot be pulled outside the xi integral to obtain QEC3.2.
One would need a scale-resolved signed estimate for the actual increments;
the scalar calculation alone does not cover the exact target.

## QEC4. Numerical diagnostic and its limited scope

probe_quadrant_collision_20261025c.py evaluates QEC3's positive and negative
weighted potential parts on a periodic velocity grid, for Gaussian and
Gaussian-mixture posterior fields. The saved output is
quadrant_collision_probe_output_20261025c.json. In the tested shrinking-width
families, the positive part generally grew logarithmically, while the
negative part stayed bounded near the tested values. This motivated QEC3's
negative-part question but proves no uniform inequality.

The calculation uses a periodic velocity approximation, finite spatial and
velocity grids, and finitely many prescribed profiles. The smallest
changing-width case is underresolved at its narrowest point and must not
be used quantitatively without refinement. No all-profile extremum,
continuum certificate, or full radial-kernel statement is inferred.

## QEC5. Why the simple subcritical exponent knob did not settle contrast

Replacing the critical cusp exponent sigma by beta=sigma-p, p>0 small,
changes the high-feature TCH bound to a scale integral of the form

    integral_1^infinity e^(-epsilon^2 t)t^(p/2-1)
                         Phi(sqrt(t)|V-W|)dt.

Its inverse-power coefficient has Gamma(p/2) behavior, hence is of order
1/p as p decreases to zero. The favorable even collision source gains the
same 1/p factor. Therefore the currently proved absolute feature estimate
does not improve the Lambda/lambda mismatch by this parameter choice.
This is a limitation of that bound, not a no-go theorem for a sharper signed
collision argument. QEC3 deliberately retains the sign discarded there.

## Next executable question

Prove or refute a moment-paid bound for integral pi U_- in QEC3.3 using the
explicit logarithmic/CDF potential, first for centered smooth posterior
mixtures. Any positive result must then be extended to radius-dependent
source symbols before it can apply to the full kernel class. Variable mass,
mean, regularization, and actual-law limiting interfaces remain independent
obligations throughout.
