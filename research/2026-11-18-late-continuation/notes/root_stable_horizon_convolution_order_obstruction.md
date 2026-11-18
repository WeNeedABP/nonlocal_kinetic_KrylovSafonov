# Stable kinetic horizon extension does not dominate amplitude in convolution order

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **HCO31**, version 1.
Status: proved observer-law obstruction; independent audit requested.
This is neither a target counterexample nor an obstruction to all
nonlocal occupation estimates.

## 1. The exact issue in a local-to-nonlocal transfer

The primary-source check of Hao--Zhang,
[arXiv:2609.15534v1, Section 2.1](https://arxiv.org/html/2609.15534v1),
read the displayed derivation of (2.19)--(2.22). There the covariance
comparison between a larger Gaussian amplitude and a longer kinetic
horizon supplies a convolution ordering used in a logarithmic
telescoping estimate. No theorem from that paper is imported here.

For a full stable kinetic copy, the analogous convolution ordering
fails for every horizon extension, at every strictly nonlocal order.
The reason can be seen directly in the true jump geometry. The proof
below does not assume that a prospective convolution factor is
infinitely divisible.

## 2. Precise statement with the full physical marks

Fix d>=1, 0<sigma<2, r>0, kappa>1, and finite R>=r. Let P_r be
the full stable kinetic observer law on R^(2d), with characteristic
function

    P_r hat(xi,eta)=exp[-Psi_r(xi,eta)],
    Psi_r(xi,eta)=a int_0^r int_R^d
       [1-cos((-u xi+eta) dot w)] |w|^(-d-sigma)dw du,
    a>0.                                               (HCO1)

Equivalently this is the law of
`(-int_0^r u dL_u, L_r)` for a full symmetric isotropic stable L.
Let P_(kappa,r) have characteristic function `exp(-kappa Psi_r)`;
this multiplies the stable noise intensity, with r unchanged.

There exists NO probability measure eta on R^(2d) such that

    P_R=P_(kappa,r)*eta.                                (HCO2)

The statement concerns an independent additive convolution factor.
It does not assert failure of pointwise density comparison, a
different Markov randomization, an inequality for a particular test,
or a telescoping argument with a different observer.

## 3. Direct positivity proof

Write nu_r for the symmetric Levy measure

    nu_r(E)=a int_0^r int_R^d
          1_E(-u w,w)|w|^(-d-sigma)dw du.               (HCO3)

It satisfies the usual integral of `min(1,|z|^2)` condition. If
(HCO2) held, its unique characteristic quotient would be

    eta hat(zeta)=exp[-F(zeta)],
    F=Psi_R-kappa Psi_r.                               (HCO4)

Necessarily F>=0, since a characteristic function has modulus at
most one. F is sigma homogeneous. Thus for every t>0 the function
`exp[-t F(zeta)]=eta hat(t^(1/sigma) zeta)` is again a characteristic
function, that of the scaled probability eta_t.

Let f>=0 be smooth and compactly supported away from the origin.
Fourier inversion, f(0)=0, and dominated convergence imply

    lim_(t down to0) t^(-1) int f(z) eta_t(dz)
       =int f(z)[nu_R-kappa nu_r](dz).                 (HCO5)

Here the Fourier integrand is dominated by
`C |f hat(zeta)| |zeta|^sigma`, because
`|(exp(-t F)-1)/t|<=F<=C|zeta|^sigma`. To identify the limit,
insert the cosine integral in (HCO1). The inner and outer mark
integrals are justified by the second-order Taylor bound near zero
and the finite tail mass; symmetry replaces the average of f(z)
and f(-z) by f(z). This gives the signed measure on the right of
(HCO5) directly, without invoking an unproved convolution-factor
representation.

Choose nonnegative f with positive nu_r integral, supported where
the second component v is bounded away from zero and

    0< -x dot v/|v|^2 <r.

Such an f exists near any point `(-u_0 w_0,w_0)` with 0<u_0<r
and w_0 nonzero. On the support of every measure in (HCO3), the
displayed ratio is EXACTLY u. Consequently, on this chosen support,

    nu_R=nu_r,
    int f[nu_R-kappa nu_r]=(1-kappa)int f nu_r<0.        (HCO6)

But the left side of (HCO5) is a limit of nonnegative numbers.
This contradiction proves (HCO2) impossible. The argument works
also when the Levy measures are supported on lower-dimensional
kinetic cones in phase space; f is an ambient smooth test and has
positive integral on that cone.

## 4. Consequence and remaining possibilities

Adding later stable increments adds new kinetic jump directions;
it does not increase the Levy intensity of earlier directions.
Multiplying amplitude increases those earlier intensities as well.
That is the precise obstruction in (HCO6). A fixed shear of all
phase coordinates preserves this conclusion, so changing the
starting kinetic frame does not remove it.

The local Gaussian covariance argument therefore cannot be
transferred by simply replacing its Gaussian kernel by the full
stable kinetic kernel and extending its horizon. This observation
does not contradict the audited full-stable observer and entropy
identities already in this repository: those identities do not
assert (HCO2). It also leaves open the actual-history PES/CRV
covariance estimate, nonconvolution comparisons, and source-sensitive
native receiving arguments. No new range of the unrestricted Holder
theorem follows from this obstruction.
