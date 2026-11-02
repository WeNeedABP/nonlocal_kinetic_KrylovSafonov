# A paid actual residual gives a direct modulus of the envelope maximizer

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: written proof, self-checked; independent review requested.
This complements RNC's inverse/no-compression estimate. It is an
actual receiving-residual statement and supplies no unpaid spatial
or temporal derivative estimate.

## RMM1. Setup and the actual self-envelope residual

Fix dimension n>=1, stable order 0<sigma<2, B>0, and a bounded
function F:R^n->R with oscillation at most L. Put

    g(c)=sup_v {F(v)-B|v-c|^2}.

Assume the maxima used below are attained. At center c, select a
maximizer v. At any other center c+h, select a maximizer v'. These
are actual maximizers for the same F. Set delta=|h| and A=|v'-v|.
The trial v=c gives |v-c|<=sqrt(L/B), and similarly at c+h, so

    A<=delta+2sqrt(L/B).                                    (RMM1.1)

The simultaneous translation comparison gives

    F(v+w)-F(v)<=g(c+w)-g(c).

Thus the actual self-envelope residual

    R_self(c,w)=exp(F(v)-F(v+w))-exp(g(c)-g(c+w))>=0         (RMM1.2)

is nonnegative. Let K_c(w)>=lambda |w|^(-n-sigma), and suppose

    E(c)=integral R_self(c,w)K_c(w)dw<infinity.              (RMM1.3)

It is enough instead to have a paid QLE upper receiving test phi
at c, with phi>=g at EVERY receiving center used by the all-mark
energy and phi(c)=g(c). Its actual residual then satisfies
R_test>=R_self>=0 pointwise, so its paid full energy bounds E(c).
The original QLE glued receiving extension is an admissible way to
ensure this global comparison. A merely local upper test does not
give this all-mark domination. For such a test only the corresponding
truncated-energy statement is available, and the cone's upper radius
in RMM2.5 must be further restricted to that receiving neighborhood.
No upper bound on phi's gradient or Hessian is required by the
full-energy argument below.

The bounded F hypothesis is natural for F=-log(u+delta0) with a fixed
positive floor delta0 and bounded u. The floor and log oscillation
must not be changed silently during a limiting argument.

## RMM2. Two maximizing inequalities yield the decisive cone estimate

The source maximum at c gives, with p=2B(v-c),

    F(v+w)-F(v)<=p.w+B|w|^2.                               (RMM2.1)

Using v as a competitor at c+h, and then the maximizer v' at c+h
as a competitor at c+w, gives

    g(c+w)-g(c)
       >=p.w-B|w|^2+2B(v'-v).(w-h).                       (RMM2.2)

This follows by expanding the two quadratic penalties. It does not
require differentiability of g, uniqueness of its maximizers, or
convexity of F. Subtract (RMM2.1) from (RMM2.2):

    r(c,w):=g(c+w)-g(c)-F(v+w)+F(v)
       >=2B(v'-v).(w-h)-2B|w|^2.                          (RMM2.3)

When A>0, take the unit direction e=(v'-v)/A. On the cone
e.w>=3|w|/4 with

    4delta<=|w|<=A/8,

one has (v'-v).(w-h)>=A|w|/2. Hence

    r(c,w)>=(BA/2)|w|.                                    (RMM2.4)

Since inf F<=g<=sup F, exp(g(c)-g(c+w))>=exp(-L), and
R_self=exp(g(c)-g(c+w))(exp(r)-1). Polar integration therefore gives

    E(c)>=k_n lambda B exp(-L) A
                       integral_(4delta)^(A/8) rho^(-sigma) d rho,
    k_n=(1/2) surface_measure{theta in S^(n-1):theta.e>=3/4}>0,
                                                               (RMM2.5)

whenever A>32delta. The n=1 sphere is counted with its ordinary
counting measure, so k_1=1/2. This is a positive solid-angle argument
in every dimension, not a velocity-line integral.

## RMM3. Uniqueness and a direct Holder modulus when sigma>1

If h=0 and c has two distinct maximizers, then A>0 and the integral
in (RMM2.5) starts at zero. It diverges for every sigma>=1. Thus
finite E(c) forces uniqueness of the maximizer at that center.

Now 1<sigma<2. Write gamma=sigma-1, k=k_n lambda B exp(-L), and
M0=1+2sqrt(L/B). For 0<delta<=1, (RMM1.1) gives A<=M0.
When A>32delta, (RMM2.5) yields

    A(4delta)^(-gamma)
       <=gamma E(c)/k+8^gamma A^(1-gamma)
       <=gamma E(c)/k+8^gamma M0^(1-gamma).

When A<=32delta, use delta<=delta^gamma. Combining both cases,

    |v'-v|
      <=[32+4^gamma{gamma E(c)/k+8^gamma M0^(1-gamma)}]
                                                    |h|^gamma. (RMM3.1)

Only the energy at the original center c is used; a bound at c+h
is not needed. Thus any open uniformly paid family with attained
maxima at every center has a unique maximizer map beta with a
structural C^(sigma-1) modulus. The two competitor inequalities give

    p.h-B|h|^2<=g(c+h)-g(c)
       <=p.h-B|h|^2+2B[beta(c+h)-beta(c)].h.

The modulus makes the remainder o(|h|), proving directly
grad_c g=2B(beta-c), and hence center C^(1,sigma-1) regularity of g.
This does not rely on a bare uniqueness-to-Danskin inference for an
arbitrary bounded non-upper-semicontinuous F. The conclusion concerns
the center variable, not physical position.

## RMM4. The order-one logarithmic modulus

At sigma=1 and A>32delta, the exact bound is

    E(c)>=k A log[A/(32delta)].                             (RMM4.1)

For 0<delta<=32^(-4), either A<=sqrt(delta), or
log[A/(32delta)]>=(1/4)log(1/delta). Therefore

    A<=sqrt(delta)+4E(c)/[k log(1/delta)].                  (RMM4.2)

Together with A<=M0 on the remaining fixed delta interval, this gives
for some universal numerical C

    A<=C[1+M0+E(c)/k]/log(e/delta),   0<delta<=1.           (RMM4.3)

Finite energy still forces uniqueness at sigma=1. Below order one,
the cone integral no longer diverges at zero; this proof gives neither
uniqueness nor a uniform direct modulus from bounded residual alone.
The smooth actual-PDE example in
`direct_subcritical_tied_maximizer_calibration.md` shows this energy-only
threshold is sharp: it has tied maxima and a finite self residual
precisely below order one. At a smooth QLE upper contact uniqueness
already follows algebraically from the joint center derivative at
every order; the energy-only statement covers a broader interface.

## RMM5. Exact Fenchel-gap interpretation

Let H(v)=B|v|^2-F(v), and let H* be its Legendre-Fenchel conjugate.
No convexity of H is required for the following algebra. One has

    g(c)=H*(2Bc)-B|c|^2,
    H(v)+H*(2Bc)=2Bc.v

at any actual maximizer v. The logarithmic receiving defect is exactly

    r(c,w)=H(v+w)+H*(2B(c+w))
                                -(v+w).2B(c+w).             (RMM5.1)

It is therefore the Fenchel-Young gap at the shifted primal/dual pair.
The gap contains both the failure of H to agree with its convex
envelope and the displacement between the translated source maximizer
and a receiving-center maximizer. This identity keeps the actual
receiving F; replacing it by an arbitrary center transport loses it.

If in addition H is globally m-strongly convex, m>0, and differentiable,
then the unique receiving maximizer beta(c+w) gives

    r(c,w)>=(m/2)|beta(c+w)-beta(c)-w|^2.

Consequently, writing b(c)=beta(c)-c,

    integral |b(c+w)-b(c)|^2 |w|^(-n-sigma) dw
                    <=2 exp(L) E(c)/(lambda m).             (RMM5.2)

For a uniformly paid set of centers, with the needed neighboring
centers included, the elementary averaging argument gives a local
C^(sigma/2) modulus of b: for two centers a distance r apart, average
|b(c)-b(z)|^2+|b(z)-b(c')|^2 over a common ball of radius comparable
to r. Each integral is at most C r^(n+sigma) times the right side of
(RMM5.2); division by the ball volume yields
|b(c)-b(c')|^2<=C r^sigma sup E. Strong convexity of H already makes
beta globally 2B/m-Lipschitz, so this weaker Holder consequence alone
is not an improvement over that assumption. The useful extra content
of RMM5.2 is the pointwise fractional square-energy payment for the
shift b. The strong-convexity assumption is additional and is not
inferred from the original kernel hypotheses.

## RMM6. Exact PDE scope and next obligation

The direct modulus above is complementary to RNC: RNC forbids a fixed
center segment from collapsing into a tiny velocity image, while RMM
forbids a large maximizer jump across a tiny center displacement. RMM
uses bounded log height and the actual energy, with no test-Hessian
bound. Neither result pays that energy along an arbitrary physical
family; QLE's modified transport and normalized source must still be
controlled at the correct contact.

In particular, a bound at one contact does not become a global energy
bound for all centers. Center regularity does not supply a physical
x derivative, nor does it automatically justify applying Ito to the
center Hessian. QFD's general nonquadratic q_vv/F_vvv and jump debts
remain unproved. These are possible uses for the new Fenchel-gap
identity, not established consequences of it.
