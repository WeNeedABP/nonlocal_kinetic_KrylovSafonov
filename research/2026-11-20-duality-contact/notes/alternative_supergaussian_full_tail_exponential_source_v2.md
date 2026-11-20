# SXF35 — Full-tail exponential source coercivity for super-Gaussian observers

20 November 2026. Author: /root/duality_alternative.
**Version 2. Proved auxiliary pointwise/source estimate, 1<sigma<2.**
A complete physical/auxiliary kinetic clock is not asserted. The unrestricted
target remains open. Independent audit requested.

This note continues HGR35, blob
809ad71fadd6f63fecc7e025d53e942746e2c86e, but it DOES NOT split or delete the
large original marks. The lower bound H>=0 supplies a nonlinear remainder
which cancels the divergent logarithmic-kernel tail before integration.
The matched super-Gaussian exponent is p=sigma/(sigma-1)>2. The resulting
positive score and its height-dependent coefficient must both be retained.

## S1. Original-row and height assumptions

At a fixed source z=(t,x,v), let the ORIGINAL source row satisfy

    lambda<=k(z,w)=k(z,-w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,       1<sigma<2.             (S1)

Let H>=0 globally at every receiving velocity, with enough classical
regularity and full-tail integrability to apply its original generator.
Write a=theta H(z), theta>0, A=1+a, and g=exp(-theta H).
At an application source assume (D+L_k)H<=A_src, where
D=partial_t+v.grad_x. No receiving/source exchange is made.

For a positive kernel K and R(w)=K(z+(0,w))/K(z), the exact product
increment after subtracting -theta g K Delta H is

    g K [R(w) exp(-theta Delta_w H)-1+theta Delta_w H]. (S2)

The usual linear compensation leaves -g grad_v K.w; its symmetric
principal value is zero for the SAME even source row. Thus the paired
form of S2 is the legitimate source identity for every 0<sigma<2.
The current theorem uses sigma>1 for its coercivity, not for this algebra.

Since theta Delta H>=-a, define

    F_a(t)=min_(s>=-a) [exp(t-s)-1+s]
          = t                         if t>=-a,
          = exp(t+a)-1-a              if t<-a.          (S3)

Consequently S2/(gK)>=F_a(log R). Equivalently

    F_a(t)=t+Psi((-a-t)_+),
    Psi(u)=exp(-u)-1+u.                                 (S4)

Useful exact facts are

    F_a(t)>=-A,   F_a(t)>=t,   0<F_a'(t)<=1,
    F_a(t)=t in a neighborhood of zero.                (S5)

The last neighborhood can be one-sided when a=0, but F_0 is C1 with
F_0'(0)=1 and a locally bounded second derivative. Hence paired
small-mark integration below is legitimate even at H=0.

In contrast with the bare lower bound by log R, S3 remains bounded below
as R tends to zero. Full super-Gaussian tails are therefore legal.

## S2. A full stable integral estimate

Let p>=2, put

    Phi(y)=(1+|y|^2)^(p/2),   y in R^d,

and let ell(w)=ell(-w) lie between lambda and Lambda. Then

    J_(a,ell)(y)
      =PV integral F_a(Phi(y)-Phi(y+w)) ell(w)nu(dw)

is finite and satisfies

    J_(a,ell)(y)
      >=c A^(1-sigma)|grad Phi(y)|^sigma
                        -C A^(1-sigma/p).              (S6)

Constants depend on d,sigma,p,lambda,Lambda. Both signs and every mark
are included. In particular S6 is not a full-tail estimate for
L log K considered separately.

### Proof

First, the negative part is integrable at infinity by F_a>=-A.
The positive part at infinity is bounded as well: since Phi>=1,

    Phi(y)-Phi(y+w)<=Phi(y)-1,
    F_a(Phi(y)-Phi(y+w))<=max(Phi(y)-1,0).

At zero, pair w and -w and use S5, smoothness of Phi, and
|F_a(t)-t|<=C_a t^2 locally. This gives a paired O(|w|^2)
majorant and proves finiteness.

Write r_y=1+|y|. On |w|<=r_y/2 the Hessian of Phi is bounded by
C r_y^(p-2), and F_a>=identity gives

    F_a(Phi(y)-Phi(y+w))+F_a(Phi(y)-Phi(y-w))
                                      >=-C r_y^(p-2)|w|^2. (S7)

On the complement use the lower bound -2A. Thus the total possible
negative part of the PAIRED integrand is at most

    C Lambda [r_y^(p-sigma)+A r_y^(-sigma)].             (S8)

This bound is useful when r_y is large. For a bound adapted to small y,
use instead a splitting radius R=2(1+|y|+A^(1/p)). The Hessian on the
inner ball is at most C R^(p-2), and the outer part is at least -2A.
It follows that

    J_(a,ell)(y)>=-C[R^(p-sigma)+A R^(-sigma)].          (S9)

If |y|<=K A^(1/p), this is at least -C_K A^(1-sigma/p);
also A^(1-sigma)|grad Phi(y)|^sigma<=C_K A^(1-sigma/p).
After enlarging C, S6 follows in this region.

It remains to consider |y|>K A^(1/p), with K a large structural
constant. Put q=|grad Phi(y)| and r=A/q. Here q is comparable with
|y|^(p-1), and 16r<|y|/2 when K is large. On the fixed solid-angle
cone where grad Phi(y).w>=q|w|/2 and 8r<=|w|<=16r, Taylor's theorem gives

    Phi(y)-Phi(y-w)>=4A-C A^2/|y|^p>=3A.               (S10)

Thus the inward member has F_a equal to its argument and at least 3A.
The outward member is at least -A. The paired integrand is at least
2A on this cone/annulus. Evenness of ell is essential here: both
members use the SAME coefficient. Its contribution is at least

    c lambda A r^(-sigma)
                  =c lambda A^(1-sigma)q^sigma.         (S11)

Subtract the possible negative contribution S8 outside this annulus.
The ratio of its first term to S11 is bounded by

    C (A/|y|^p)^(sigma-1),

and the second is smaller in the declared large-y region.
Since sigma>1, increasing K makes both less than half of S11.
This proves S6. This proof also explains precisely why sigma>1 enters.

## S3. A transverse version for a full-phase observer

For xi in R^m and y in R^d put

    Phi(xi,y)=(1+|xi|^2+|y|^2)^(p/2).

Original marks translate y only. The same argument gives

    PV integral F_a(Phi(xi,y)-Phi(xi,y+w))ell(w)nu(dw)
      >=c A^(1-sigma)|grad_y Phi(xi,y)|^sigma
          -C A^(1-sigma/p)-C(1+|xi|)^(p-sigma).        (S12)

Here is the additional case check. Set b=(1+|xi|^2)^(1/2),
R=b+|y|, q=|grad_y Phi|, and H_2=C R^(p-2).
The total possible negative part, split at radius R+A^(1/p), is
bounded by C[(R+A^(1/p))^(p-sigma)+A(R+A^(1/p))^(-sigma)].
If |y| is larger than a sufficiently large multiple of b+A^(1/p),
the proof of S10--11 applies and absorbs this negative part exactly as
in S6.

Otherwise R<=C(b+A^(1/p)). If the annulus radius A/q is sufficiently
small compared with R and satisfies H_2 A^2/q^2<=A, S10--11 still
provides c A^(1-sigma)q^sigma, while the negative part is now at most
C[b^(p-sigma)+A^(1-sigma/p)]. If either smallness condition fails,
q^sigma A^(1-sigma) is itself bounded by this same expression.
For the Hessian condition this follows from

    q^sigma A^(1-sigma)
       <=C H_2^(sigma/2) A^(1-sigma/2)
       <=C b^(p-sigma)+C A^(1-sigma/p),                (S13)

where weighted Young is applicable because p>=2>sigma. For the
radius condition use BOTH q<=C A/R and the trivial q<=C R^(p-1).
If R>=A^(1/p), the former gives q^sigma A^(1-sigma)<=C A/R^sigma
<=C A^(1-sigma/p). If R<A^(1/p), the latter gives the same bound.
Enlarging the splitting radius by the fixed annulus factor only changes
the constants. This supplies the remaining
cases and proves S12.

A fixed invertible linear change in the ORIGINAL velocity increment
only changes lambda,Lambda by the corresponding determinant and norm
bounds. Orthogonally decomposing a full-phase observation variable
into the image of the velocity-increment map and its orthogonal
complement therefore gives S12 for any fixed nondegenerate kinetic
ellipsoid. The condition-number dependence is real.

## S4. The original exponential source estimate

For the velocity observer

    K_e(y-v)=Z_p^(-1)e^(-d)
       exp[-Phi((y-v)/e)],

where e>0 and Z_p=int exp(-Phi), S3 and S6 yield

    (D+L_k)(g K_e)
       >= -theta A_src g K_e + g D K_e
          +e^(-sigma)gK_e[
               c A^(1-sigma)|grad Phi((y-v)/e)|^sigma
                          -C A^(1-sigma/p)].           (S14)

For a kernel independent of t,x, D K_e=0. For a time-dependent or
full-phase observation, its EXACT material derivative is retained.

S14 follows directly from S2; it does not require a bound on L_k log K
or an original large-mark record. The combined F_a integrand is finite.
At a finite classical stage all full-tail product and height terms are
assumed integrable as in S1. A weak application must use the actual
original-law chain/product formula and its declared source domain.

For a full-phase ellipsoidal observer use S12 and add the transverse
term -C e^(-sigma)gK(1+|xi|)^(p-sigma). The physical output transport
and auxiliary noise derivative must then be calculated for that same
observer. They are NOT contained in S14.

The kernel may be integrated against any frozen nonnegative output loss.
Thus S14 applies to the actual nonnegative first variations of a
homogeneous overlap, after the exact original law/source and moving
observer calculus are supplied. It is unnecessary to assume that a
positive mixture of super-Gaussians has the same logarithmic Hessian.

## S5. The critical exponent and honest risk costs

Take

    p=sigma/(sigma-1),    so p>2,
    sigma(p-1)=p,        1-sigma/p=2-sigma.             (S15)

The positive velocity score in S14 has degree p at large noise;
this matches the degree of a super-Gaussian covariance/scale derivative.
For a Gaussian p=2, the positive degree is sigma<2 and that match fails.

Let the actual original latent source mass be at most M, and let
0<=T<=1 be a frozen output loss. Put

    dW=exp(-theta H) K_e T dmu dy,    E=int dW.

The same statements apply after summing finitely many colors with their
actual Euler first variations, with M the summed original source mass.
The elementary exponential-tail/weighted-entropy bound gives, for r>0,

    int (1+theta H)^r dW
                   <=C_r E[1+log(M/E)]^r,              (S16)

with the continuous zero-risk convention and a harmless enlargement of
M when necessary. Indeed the W mass with theta H>s is at most
min(E,M exp(-s)); integration of this bound proves S16. The observation
noise has density proportional to exp(-Phi), so the same proof yields

    int (1+|N|)^(p r) dW
                   <=C_r E[1+log(CM/E)]^r.             (S17)

For the matched exponent, ALL explicit negative terms of S12 therefore
have the bound

    C e^(-sigma) E[1+log(CM/E)]^(2-sigma).              (S18)

This is sublinear in the logarithm because 1<sigma<2. It is a genuine
improvement over estimating the full-tail logarithmic kernel by infinity,
and it retains a positive same-source velocity-score term.

Its positive coefficient is, however,

    (1+theta H)^(1-sigma).                              (S19)

It must not be replaced by a fixed ellipticity constant. If one discards
sources with theta H>L, their noise-polynomial contribution is at most
C M exp(-L), since the observation noise is independent of the source
prior. On the remaining sources S19 is at least (1+L)^(1-sigma).
Choosing L comparable with log(CM/E) is legitimate for this estimate
but produces that SAME logarithmic loss in the positive coefficient.

## S6. Kinetic clock gate, not a hidden resolution

A full kinetic observer with velocity width e and transport age tau
has a material commutator of order 1/tau. Matching it to the positive
source coefficient in S19 at height level L suggests the REAL scale

    tau comparable with e^sigma (1+L)^(sigma-1).        (S20)

At this scale the explicit price S18 becomes

    C E(1+L)/tau.                                       (S21)

This is the familiar linear logarithmic/Osgood size after L is chosen
from the actual risk. It is not a sublinear logarithmic kinetic clock.
Moreover varying L changes the observer shape/age derivative; no such
derivative is silently omitted here.

For comparison, a super-exponential height transform could make the
native fine tail smaller than any fixed power of e. Its product
minimization is DIFFERENT from S3 and must be audited anew: for a
decreasing convex f(H), the exact scalar term is

    R f(H')/f(H)-1-[f'(H)/f(H)](H'-H),  H'>=0.          (S22)

For a globally convex decreasing f with f''(H)>0 and an INTERIOR
source H>0, the minimizing branch through H at log R=0 has second
derivative 1-f'^2/(ff''). This is the actual minimum near zero when
the convexity is strict there. For f(H)=exp[-theta(1+H)^q], q>1,
one sufficient global strict-convexity condition is theta*q>q-1;
under that condition the displayed second derivative is negative.
At H=0 the constraint is one-sided, and no two-sided negative second
derivative is asserted. Local f''(H)>0 alone is not a global minimizing
branch hypothesis for an otherwise nonconvex transform.
Therefore the positive coefficient in S6 cannot simply
be carried over to that transform. No arbitrary fine-power argument
is asserted from S14.

The next concrete obligation is to combine the positive original score
in S14 with the EXACT full kinetic observer derivative and a source-paid
treatment of the height coefficient S19, or to find a new common
potential which cancels S18 without losing that score. The old passive
PKC/CGN Gaussian clocks and HGR's recorded live-tail ledger remain valid
in their own scopes; S14 is a distinct full-tail live source estimate.
