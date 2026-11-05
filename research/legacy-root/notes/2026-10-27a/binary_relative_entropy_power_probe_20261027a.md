# Binary relative entropy: an exact signed identity and the missing small-power gain

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary derivation, author checked; independent review
requested. This does not settle the exact kinetic Holder target.

The local primary source motivating this probe is
https://arxiv.org/html/2610.13921v1 .
Its Gaussian-flow entropy argument was already mechanism-inspected in
source_checks.md S4 and local_source_radial_interface_20261025b.md.
For this probe I read the complete mathematical proof sections, including
the matrix commutator, coefficient perspective, and power-entropy
absorption. This is a mechanism reconstruction, not a claim of a fresh
independent audit of the whole paper.

The source uses a finite matrix of posterior coefficients. A binary
solution/color perspective avoids introducing an infinite family of
coefficient energies, but it retains a signed covariance pairing.
The calculation below identifies that pairing exactly and proves that
the local source's small power-minus-one device does not arise merely
by substituting a binary power entropy.

## BRE1. An exact jump identity for one posterior color

Let P and Q be two finite measures on a phase space, with 0<=Q<=P,
evolving under the SAME even-increment jump kernel
k(z,w) nu(dw), where lambda<=k<=Lambda. We compute only the collision
part at one physical time; transport and any observation commutator
must be retained separately in a kinetic application.

Let S be a positive translation convolution that commutes with the
fixed jump translations. Write

    p=SP,  q=SQ,  b=q/p,
    a_w=S(k_w P)/p,
    c_w=S(k_w Q)/p-a_w b.

Thus c_w is the coefficient/color posterior covariance. Assume first
that all quantities are smooth, p>0, and the integrals below converge.
The formulas extend by ordinary cutoff limits when these conditions
are established. For a convex C2 function Phi on (0,1), define

    I_Phi(p,q)=integral p Phi(b),
    D_Phi(u,v)=Phi(u)-Phi(v)-Phi'(v)(u-v)>=0.

The exact collision contribution is

    d I_Phi/dt
      = - integral dz nu(dw) p(z)a_w(z)
                              D_Phi(b(z),b(z+w))
        + integral dz nu(dw) p(z)c_w(z)
                              [Phi'(b(z+w))-Phi'(b(z))].
                                                        (BRE1.1)

The coefficient field is allowed to depend arbitrarily on w and z.
There is no source--receiver symmetry assumption. The two terms are
one nonnegative dissipation and one SIGNED covariance term. In
particular, one must not silently remove the second term by treating
the posterior ratio as if it evolved under the single kernel a_w.

Proof. The flowed collision equations are

    p_t=integral [(pa_w)(z-w)-(pa_w)(z)]nu(dw),
    q_t=integral [(p(a_w b+c_w))(z-w)
                         -(p(a_w b+c_w))(z)]nu(dw).

Differentiate the perspective:
I'_Phi=integral [Phi(b)-bPhi'(b)]p_t+Phi'(b)q_t.
Transfer each incoming translation to its test function and collect
the a_w terms. They equal -pa_w D_Phi(b,b'). The c_w terms give
the second line of BRE1.1. No coefficient is differentiated.

For Phi(b)=b^2, this is exactly the relative-variance collision
identity behind relative_variance.md RV7. For an even kernel,
c_w=c_{-w}; consequently the covariance term may be written with
one half of the centered second difference of Phi'(b). This
cancellation is required near w=0 when first absolute differences
are not Levy-integrable.

## BRE2. Normalized binary powers have a nondegenerate entropy limit

For 1<p<=3/2 use the normalized binary power

    Phi_p(b)=[b^p+(1-b)^p-2^(1-p)]/[p(p-1)].

Its curvature is

    Phi_p''(b)=b^(p-2)+(1-b)^(p-2).

As p decreases to one, Phi_p and its derivatives converge on every
compact subinterval of (0,1) to the binary relative entropy

    Phi_1(b)=b log b+(1-b)log(1-b)+log 2.

Both the dissipation and the covariance term in BRE1.1 therefore
have nonzero limits. If unnormalized binary powers are used, BOTH
terms and the information itself acquire the same p(p-1) factor.
Dividing the eventual estimate by the information normalization
removes that factor. There is no smaller curvature prefactor on
the covariance term in this identity.

The next example proves this is a real signed term, not merely a
failure of a chosen absolute-value estimate.

## BRE3. A full-stable scalar example with positive signed covariance

Work on the velocity circle with normalized Haar measure dv/(2pi).
Fix 0<sigma<2 and constants a>delta>0. Use the admissible generator

    Lg(v)=[a+delta cos(2v)]
                integral_R [g(v+w)-g(v)] |w|^(-1-sigma)dw,

interpreted by the symmetric second difference. Its kernel is even
and lies between a-delta and a+delta times the full stable density.
It is a scalar-amplitude subclass, not a proposed target counterexample.

At physical time zero let P be Haar and let
dQ/dP=1/2+epsilon sin v, with 0<epsilon<=1/8.
These can be propagated by the same bounded positive scalar time
change of the circle stable process. Only their initial weak
generator derivatives are needed here. Apply the periodic Gaussian
observation S_h=exp(h partial_vv), for a fixed h>0. Then

    p_h=1,
    b_h=1/2+A sin v,       A=epsilon exp(-h),
    a_h=a+delta exp(-4h)cos(2v),

and direct Fourier multiplication gives

    c_h=(delta epsilon/2)
       [(exp(-9h)-exp(-5h))sin(3v)
                         +(exp(-5h)-exp(-h))sin v].         (BRE3.1)

Because the original coefficient is independent of w, so are a_h,c_h.
Set

    J_sigma=integral_R (1-cos w)|w|^(-1-sigma)dw>0,
    kappa_p=Phi_p''(1/2)=2^(3-p).

Let D_p be the positive dissipation in BRE1.1 and C_p its signed
covariance term. Uniformly for 1<=p<=3/2, as epsilon tends to zero,

    D_p=(kappa_p A^2 J_sigma/2)
          [a+(delta exp(-4h)/2)(2^(sigma-1)-1)]
             +O(epsilon^4),                               (BRE3.2)

    C_p=(kappa_p delta A^2 J_sigma/4)(1-exp(-4h))
             +O(epsilon^4).                               (BRE3.3)

The error constants may depend on the fixed a,delta,h,sigma, but not
on p near one.

To check BRE3.2, the normalized Haar averages are

    integral (sin(v+w)-sin v)^2 dv =1-cos w,

    integral cos(2v)(sin(v+w)-sin v)^2 dv
                                   =(1-cos w)cos w/2.

The stable scaling identity gives

    integral (1-cos w)cos w nu(dw)
                           =J_sigma(2^(sigma-1)-1).

Symmetry about b=1/2 implies
Phi_p''(b_h)=kappa_p+O(epsilon^2), uniformly with its needed
derivatives. The Bregman integral formula gives an O(epsilon^4)
error after integration, since min(|w|^2,1) is Levy-integrable.

For BRE3.3 use the eigenvalue identity
L_0 sin v=-J_sigma sin v and the fundamental sine coefficient in
BRE3.1. The third harmonic is orthogonal to sin v. In the remainder,
Phi_p'(b_h)-Phi_p'(1/2)-kappa_p A sin v has C2 norm O(epsilon^3).
Its centered stable operator is therefore O(epsilon^3), while
c_h=O(epsilon), proving the stated O(epsilon^4) remainder without
integrating a nonintegrable first absolute difference.

In particular,

    lim_(epsilon->0) C_p/D_p
       = delta(1-exp(-4h))
          /[2a+delta exp(-4h)(2^(sigma-1)-1)] >0,            (BRE3.4)

uniformly as p decreases to one. The denominator is positive
because a>delta and 2^(sigma-1)-1 lies in (-1/2,1).

Thus, with a fixed sufficiently small epsilon, the ratio remains
strictly positive as p decreases to one. There cannot be a
coefficient-uniform estimate of this signed term by
C(p-1) times the dissipation on this family, with C bounded as
p decreases to one. The same obstruction holds for an added
C(p-1) times a bounded fixed mass budget after normalization.

## BRE4. What remains possible

BRE1 is a finite-color signed identity valid before any radial-label
summation. It is compatible with FCE's and HCF's covariance/Hessian
residuals and does not replace their kinetic commutators, actual
color currents, omitted-copy charge, or local exit record.

BRE3 rules out only the direct small-power absorption trick for
this binary perspective. It does not rule out a different signed
functional, a compensating cross term, or an estimate using the
opposite near-extremal fibres of CSO. The example is intentionally
a scalar, position-independent setting where regularity is
available; it is not a negative result about the target estimate.

The distinction from the primary local density argument is precise:
a binary information normalization shrinks with p-1, whereas the
density argument uses an unbounded density power and finitely many
posterior coefficient perspectives. A full-class extension must
supply a new estimate of the signed covariance contribution or
a new compensating structure; the power parameter alone supplies
none.

