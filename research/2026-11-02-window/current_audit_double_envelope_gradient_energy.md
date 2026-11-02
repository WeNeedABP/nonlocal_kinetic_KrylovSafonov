# Independent audit of the double-envelope gradient energy

Date: 2026-11-02. Auditor: /root/signed_current.
Candidate read in full: `direct_double_envelope_gradient_energy.md`,
frozen Git blob `30be3a5598846d3e0362e7fbee3fc6a0adba2a24`.

Verdict: **NO_GAP_FOUND in DEG1--6.** The hypothesis is payment of the
actual coarser residual against the original row at its original winner.
No global paid-contact family or physical overlap result was assumed.

## 1. The same-winner composition and actual residual telescope

Completing the two penalties gives

 B|v-z|^2+B|z-c|^2
   =(B/2)|v-c|^2+2B|z-(v+c)/2|^2.

Thus S_B S_B F=S_(B/2)F. If v is an attained original winner of the
coarser envelope, z=(v+c)/2 realizes both intermediate maxima. The
source lower support and receiving upper support for g then have the
same linear part p=2B(v-z)=2B(z-c), establishing differentiability at z.

All three exponent differences in DEG2 have identical intermediate
terms. Their telescope is exact, and positivity follows separately
from the two translated competitors. In particular the payment uses
the physical row at v throughout. It does not presume any PDE or
physical kernel at z, c, or a newly selected receiving velocity.

## 2. Nonsmooth descent and the exact constant

Since g+B|.|^2 is finite convex, every chosen semiconvex subgradient
xi(a) gives the global upper quadratic bound for H_g=B|.|^2-g with
coefficient 2B|u|^2. At a=z+w and P=2B(c+w), its linear part after
subtracting P.y is xi(z)-xi(z+w). The trial displacement
u=-[xi(z)-xi(z+w)]/(4B) lowers H_g-P.y by at least
|xi(z)-xi(z+w)|^2/(8B).

The resulting Fenchel gap is

    B|z-c|^2-g(z+w)+h(c+w)
      =g(z)-h(c)-g(z+w)+h(c+w)=r_gh(c,w).

The bound exp(h(c)-h(c+w))>=exp(-L) then gives DEG4.1 with constant
8B exp(L). It applies to every receiving semiconvex subgradient, and
therefore to the almost-everywhere gradient when integrating the
original Lebesgue-density kernel. Dividing by (2B)^2 gives the exact
2exp(L)/B constant for the finer-maximizer mismatch.

No positive lower Hessian bound or smoothness at a receiving point
was needed. The actual first envelope supplied the required global
semiconvex inequality; it was not assigned to the original F.

For unequal coefficients, the support linear parts agree at
z=(a v+b c)/(a+b). The upper quadratic coefficient for b|.|^2-g is
a+b, yielding gradient-square constant 4(a+b)exp(L), as stated.

## 3. Intermediate geometry and its exact limitations

The original coarse maximizing inequalities imply
(v1-v0).(c1-c0)>=0. With z_i=(v_i+c_i)/2 and p_i=B(v_i-c_i),

    (z1-z0).(c1-c0)>=(1/2)|c1-c0|^2,
    (v1-v0).(c1-c0)
       =|z1-z0|^2-|p1-p0|^2/(4B^2).

These prove both bounds in DEG5.1. In particular z determines c
uniquely and with inverse Lipschitz constant two, even when the
original argmax is not unique. The gradient is already 2B-Lipschitz
between intermediate contact points. The fractional energy's new
content is its control of all receiving points from each paid contact.

The lower image-volume bound follows by the ordinary Lipschitz volume
estimate for that inverse. It gives neither a lower receiving-density
bound nor common image coverage for different potentials. In
particular, excluding an unpaid null set of coarse centers need not
remove positive gaps in an intermediate image.

One further consequence, suggested during this audit, is valid and
may be added separately: if a measurable selected coarse-center law
has density at most A, its pushforward to z has density at most 2^d A.
For a Borel subset E of the image, its preimage is the image under the
two-Lipschitz inverse, of volume at most 2^d|E|. This is a one-step
upper receiver bound. It neither gives a physical-velocity density nor
permits freezing a state-dependent future residual after changing a
mark.

## 4. PDE scope retained

A local receiving test pays only its actual receiving domain, unless
a justified global/glued comparison is supplied. Bounded T F does not
by itself pay the coarser envelope's full residual. The candidate keeps
these qualifications, the fixed original row, and the source winner.
No spatial or temporal derivative of selected maximizers, independent
center channel, or complete Holder proof follows from this audit.
