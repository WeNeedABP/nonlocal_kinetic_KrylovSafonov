# Why the high-contrast phase feedback is not an automatic pair feedback

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: proved scope constraints. This does not prove pair polarity
for arbitrary contrast and does not resolve the Holder target.

The actual hitting construction in
`carrier_packing_high_contrast_phase_hitting.md` supplies a single
kinetic law with scalar stable amplitude depending on its own phase.
This note makes precise two obstructions to simply calling that
phase the difference of independent particles for a common field.

## IPC1. The exact full-history pair coefficient

Let two independent particles have the same deterministic scalar
field `a(t,z)`, `lambda<=a<=Lambda`, multiplying the normalized
velocity stable generator. Write `z=(x,v)` and
`Delta=z-z'=(D,Y)`. Independence and absence of simultaneous jumps
give the relative velocity row, in the complete pair history,

    [a(t,z)+a(t,z')] j_sigma(w).

The second particle's reflected increments have the same row by
increment evenness. This formula is exact, including for merely
measurable scalar fields. The coefficient generally retains the
center variable as well as the difference.

If one demands a pointwise autonomous relative coefficient
`A(t,z-z')` for all incoming pairs (or for Lebesgue-almost every
pair), then a must be spatially and velocity constant at almost
every fixed time. Indeed suppose on R^m x R^m

    a(z)+a(z')=A(z-z')                             (IPC1)

almost everywhere, where a and A are locally integrable. Applying
`partial_z_i+partial_z'_i` in distributions yields

    partial_i a(z)+partial_i a(z')=0.

Test against `eta(z)theta(z')` with integral(theta)=1. First choosing
eta of integral zero shows that `partial_i a` is a constant
distribution. Then choosing eta and theta both of integral one
shows that this constant is zero. Thus a is constant, and A is twice
that constant almost everywhere. This argument does not assume a
value of A on the diagonal, which is a Lebesgue-null set.

The time-dependent constant is harmless: the conclusion is that
an exact common-field scalar pair row cannot equal a nonconstant
autonomous feedback of the difference for all incoming pairs.
This is only a full-history closure obstruction, not an obstruction
to conditional averaging over a hidden center.

## IPC2. Current-state projection under an L2 phase density

At a fixed time suppose the common one-particle phase law has a
probability density `p in L2(R^m)`. Put

    c(d)=integral p(z)p(z-d) dz,
    b(d)=integral [a(z)+a(z-d)]p(z)p(z-d) dz.

Then c is the relative-phase density and `b/c` is the current-state
conditional amplitude wherever c>0. This is a current-time
conditional expectation, not an assertion that the relative process
is Markov or that its complete-past compensator equals b/c.

Translation continuity in L2 proves that c and b are continuous.
For b, use `ap in L2` and the two scalar products

    b(d)=<ap,p(. -d)>+<p,(ap)(. -d)>.

Since `c(0)=||p||_2^2>0`, the projected amplitude is continuous near
the origin and

    lim_(d->0) b(d)/c(d)
       =2 integral a(z)p(z)^2 dz / integral p(z)^2 dz. (IPC2)

In particular this limit is independent of the direction of
approach. The high-contrast feedback from HPH has distinct limits
along kinetic rays approaching the origin, because its angular
amplitude is nonconstant. It therefore cannot be identified with
this projected coefficient on a neighborhood of the origin under
an L2 phase density.

The L2 assumption is explicit and is not supplied uniformly by the
current research state. It is not legitimate to use IPC2 on a
possibly singular terminal phase law, or to infer a uniform modulus
for the projected coefficient from a qualitative L2 assumption.
It also does not eliminate history-dependent pair feedback.

## IPC3. A quantitative Gaussian incoming-law test

There is a simple quantitative version of the hidden-center debt
for a Gaussian incoming phase law. Let Z,Z' be independent standard
Gaussian vectors in R^m, let `a in L2(gamma_m)`, and put

    D=(Z-Z')/sqrt(2), C=(Z+Z')/sqrt(2),
    F=a(Z)+a(Z').

Then C and D are independent standard Gaussian vectors and

    E Var(F|D) >= Var(a(Z)).                      (IPC3)

To verify this, subtract the mean of a and expand in orthonormal
multivariate Hermite polynomials. If `a_n` denotes the component
of total degree n, conditional Gaussian integration gives

    E[a(Z)|D]=sum_(n>=1) 2^(-n/2) a_n(D),
    E[a(Z')|D]=sum_(n>=1) (-1)^n 2^(-n/2) a_n(D).

These identities follow directly from the Hermite generating
function and extend by L2 approximation. Hence

    ||E(F|D)||_2^2
       =sum_(n>=2, n even) 4*2^(-n)||a_n||_2^2
       <=sum_(n>=1)||a_n||_2^2=Var(a(Z)).

Independence gives `Var(F)=2 Var(a(Z))`; orthogonal projection proves
IPC3. Thus even the best autonomous current-difference approximation
has a nonzero L2 error whenever the common incoming amplitude is
nonconstant. The bound is sharp for a degree-two Hermite component.
For bounded positive amplitudes the same inequality applies without
any polynomial assumption.

These constraints explain a precise limitation of the new HPH
calibration. They neither exclude a more elaborate independent-pair
construction with singular or rough conditional centers, nor supply
the missing source-to-crossing-trace domination for the target.
