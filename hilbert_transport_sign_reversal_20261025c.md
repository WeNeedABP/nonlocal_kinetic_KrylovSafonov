# Opposite physical transport signs for the two-copy Hilbert primitive

Date: 2026-10-25. Author: /root. Status: complete auxiliary candidate;
separate review pending. This diagnoses MHP's variable-mean interface,
not the target estimate.

## HSR1. Exact finite-part identity

Fix 1<sigma<2, p=sigma-1. Work on a mass-label circle of length 2pi,
whose normalization does not affect signs. Smooth positive posterior
velocity laws pi_a have means b_a; m_a>0 is the physical spatial density.
In Lagrangian mass coordinates pure kinetic transport is exactly

    pi_tau(a,v)=-partial_a[m_a(v-b_a)pi_a(v)].              (HSR1.1)

Let h(z)=sgn(z)|z|^p, K(r)=cot(r/2)/(2pi), and
W(r)=-K'(r)=csc(r/2)^2/(4pi). Define

    P(pi)=(1/2)PV int_a int_c K(a-c) E h(V_a-W_c) dc da.

Up to a positive constant this is the two-copy zero-regularizer MHP
functional: Gaussian-center integration in MHP yields
(v-w)int_0^infinity t^(-sigma/2)exp(-t(v-w)^2/2)dt, a positive multiple
of h(v-w). Smooth rapidly decaying posteriors suffice for this limit.
Alternatively the pair formula defines P directly.

Set, using independent samples of pi_a,pi_c,

    D(a,c)=E[(m_a(V-b_a)-m_c(W-b_c))h(V-W)].

Differentiating P with (HSR1.1) and integrating by parts gives

    P_tau=-(1/2)int_a int_c W(a-c)
                [D(a,c)-(D(a,a)+D(c,c))/2] dc da.          (HSR1.2)

The derivative of PV K is the finite part of -W. It annihilates
constants, and symmetry of D permits exactly the displayed diagonal
subtraction. Equivalently use H partial_a=|D_a| in Fourier series.
For the examples below the bracket is O(|a-c|^2); thus its product with W
is locally integrable. Omitting the subtraction would create a false
positive divergent term.

## HSR2. A full nonlinear sign when both mass and mean are constant

Suppose m_a=m0 and b_a=b0. Then D(a,c)=m0 E|V-W|^sigma. For two
probability laws P,Q with sufficient moments,

    E_PQ|V-W|^sigma
       -(E_PP|V-W|^sigma+E_QQ|V-W|^sigma)/2 >= 0.          (HSR2.1)

Indeed |z|^sigma=c_sigma int_R(1-cos(xi z))|xi|^(-1-sigma)d xi
gives the left side as

    (c_sigma/2)int_R|P_hat(xi)-Q_hat(xi)|^2|xi|^(-1-sigma)d xi.

The identity follows first with truncated xi integrals and then by the
finite moment limit. It is strict for distinct laws. Hence P_tau<=0,
strict unless the posterior is spatially constant. This is nonlinear
for k=1, beyond SNT's general-k quadratic result.

For a concrete smooth field let pi_a=pi0+delta cos(na)mu, where pi0 is
even, mu is a nonzero smooth even signed density of total mass zero,
and delta is small enough for positivity. Such fields can be made from
two centered Gaussian mixtures and their positive dominating mixture.
The mean is zero. Equation (HSR1.2) is exactly quadratic in delta and
the half-derivative Fourier energy gives

    P_tau=-c delta^2 |n| < 0,

with c independent of n. All fixed velocity moments stay bounded.

## HSR3. A varying mean produces the opposite sign

Take m_a=m0 and pi_a=N(b(a),S), S>0 constant, with b smooth periodic
and nonconstant. For Z~N(0,2S), put

    G(z)=E h'(z+Z)=p E|z+Z|^(p-1).

Gaussian integration by parts gives

    D(a,c)=2m0 S G(b(a)-b(c)),    D(a,a)=2m0 S G(0).

The convolution G is even and strictly decreasing on the positive
half-line. To verify this without differentiating the singular power,
write |z|^(p-1) as its positive layer-cake mixture of centered interval
indicators. The Gaussian probability of each such interval is strictly
decreasing as its center moves positively. Integrate. The local
singularity p-1>-1 and Gaussian tails give finiteness; Gaussian
convolution also gives smoothness.

Therefore the exact physical transport is

    P_tau=m0 S int_a int_c W(a-c)
                  [G(0)-G(b(a)-b(c))] dc da > 0.          (HSR3.1)

Smoothness and evenness of G imply an O(|a-c|^2) bracket. For
b(a)=B cos(na), B!=0, the expression equals |n| times its value at n=1.
This follows from the Fourier scaling of |D_a|, or the identity obtained
by summing W over preimages under the covering a->na. Thus positive
transport is unbounded in frequency despite uniformly bounded mass,
variance, and all fixed-order velocity moments.

These are instantaneous free-transport data; no claim is made that the
full evolution stays Gaussian or solves a specified jump equation.

## HSR4. Consequence for a single instantaneous correcting primitive

The instantaneous integrated transport derivative of a differentiable
local posterior functional invariant under reflection and translation,
with a spatial weight depending only on m, is zero on each of these
two families:

- In HSR2, the posterior is even, its transport derivative
  -m0 v partial_a pi is odd, and the functional differential is even.
  Moreover m_tau=-m0^2 partial_a b=0.
- In HSR3, at the indicated instant the posterior derivative is tangent
  to the Gaussian family with S_tau=-2m0 S b'(a) and b_tau=0.
  Also m_tau=-m0^2 b'(a). The local functional derivative is a constant
  multiple of b'(a); its circle integral vanishes.

The assertions are in this smooth differentiable scope, including the
smooth critical/spread regularizations, not arbitrary nonsmooth
functionals. The pressure int(m+m^2)S is bounded uniformly in n.

Consequently adding a fixed nonzero scalar multiple of P alone cannot
produce a universal instantaneous upper bound for the combined
transport by a frequency-independent mass/pressure budget: use HSR3
for a positive multiple, HSR2 for a negative one, then increase |n|.

This does not exclude a physical-time cancellation, a mean/pressure
correction, a stopped argument, a higher-copy functional, or a
solution-specific estimate. It is not a counterexample to projected
occupation or Hölder regularity. Real-line endpoints and killing are
outside this periodic functional calculation.

## Next action

Keep SNT's favorable constant-mean shape form, but add a correction
accounting for m_tau=-m^2 b_a and b_tau=-partial_a(mS). A functional
of b alone has zero derivative in HSR3 and cannot cancel its positive
production there. Dependence on mass or on the posterior shape is
therefore necessary for that kind of instantaneous repair.

