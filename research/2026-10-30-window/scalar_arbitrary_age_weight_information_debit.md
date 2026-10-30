# Arbitrary deterministic age densities have the same information debit

Date: 2026-10-30. Main refinement: /root/fixed_cutoff.
Independent reconstruction and writing: /root/scalar_defect.
The parent also reconstructed the moment bound before writing.
Status: exact numerical certificate theorem; independent audit requested.
This extends RAI3 to unbounded deterministic age densities and leaves
the frozen RAI source unchanged.

Inputs: RAI, scalar_recent_age_information_scale_criterion.md,
ba014eaca171d25c7c966f021132501c2f0f05a8; NPE,
scalar_noisy_position_relative_entropy.md,
0629e97dc8f3dc0944b6c9b93819b0eb84f92ed8. Both were read completely.
The original actual birth kernels must satisfy NPE's stable assumptions;
an optional extra finite-reset spine needs its own comparison debit.

## AWD1. The exact error information retained from population domination

Use the tagged population beta of mass B and the retained birth source
of mass L from RAI. All retained births have admitted continuations
through age H>0. Fix an observation noise width epsilon and a classifier
whose beta/B risk is at most R(epsilon)+zeta. For each age h define
ell(h) as its error under the normalized actual age-h birth cohort.
Then 0<=ell(h)<=1 and positivity of the entire retained born population
inside beta gives

    integral_0^H ell(h)dh <= e,
    e=(B/L)[R(epsilon)+zeta].                           (AWD1.1)

This uses one and the same classifier, tagged source and independent
observation kernel. It does not replace the error-age profile by an
independent random variable.

Let w>=0 be ANY deterministic probability density on (0,H), without
an L-infinity assumption. The sharp worst-case error certificate using
only (AWD1.1) is

    g=g_w(e)
      :=sup{integral w(h)ell(h)dh:
                       0<=ell<=1, integral ell<=e}
       =integral_0^(min(e,H)) w*(u)du,                 (AWD1.2)

where w* is the decreasing rearrangement. The equality follows by
placing ell on the largest values of w, with a fractional part on a
threshold level if needed. Equivalently, on this nonatomic age space
g is the supremum of integral_A w over measurable sets of length at
most e. If e>=H, then g=1 and the certificate is already non-small.

NPE, conditioned on the SAME birth and age, bounds the Gaussian-observed
comparison to the scalar cohort by

    C epsilon^(-sigma/2)
                           [integral_0^H h^p w(h)dh]^(1/2),
    p=1+sigma.

Thus the best guarantee from this error information and that comparison
has numerical upper-certificate value

    F_w=g_w(e)+C epsilon^(-sigma/2)
                                [integral h^p w(h)dh]^(1/2). (AWD1.3)

The actual error can be smaller than g if its age profile has additional
structure. No lower bound on actual risk is asserted.

## AWD2. A concentration-versus-age-moment inequality

Suppose 0<e<H and 0<g<1. Every age set of length at most e has w mass
at most g. Partition (0,h) into at most ceil(h/e) such intervals. Its
cumulative mass therefore satisfies

    F_w^age(h):=integral_0^h w(u)du
                    <=g ceil(h/e)<=g(1+h/e).           (AWD2.1)

The layer-cake moment identity and the positive part of the resulting
tail lower bound yield

    integral h^p w(h)dh
       =integral_0^infinity p t^(p-1)[1-F_w^age(t)]dt
       >=integral_0^[e(1-g)/g]
                          p t^(p-1)[1-g-gt/e]dt
       = e^p (1-g)^(p+1)/[(p+1)g^p].                  (AWD2.2)

Extend w by zero beyond H in this computation. The upper integration
limit cannot exceed H when (AWD2.1) holds and F_w^age(H)=1; alternatively
the same bound follows directly from its nonnegative tail estimate.
The cases g=1 or e=0 are treated separately and cause no division by
zero. This proof uses no boundedness or regularity of w.

For g<=1/2, (AWD1.3)--(AWD2.2) imply the NUMERICAL lower bound

    F_w >=g+c e^(p/2)epsilon^(-sigma/2)g^(-p/2).

Minimizing the right-hand side over g>0 gives

    F_w >=c [e^p/epsilon^sigma]^(1/(p+2)),              (AWD2.3)

as long as a vanishing-certificate regime is considered. If g>1/2,
F_w>=1/2 already prevents vanishing. Therefore a family of arbitrary
deterministic age weights can make this certificate tend to zero only
if e=o(epsilon^(sigma/p)). Letting zeta decrease to zero gives exactly
RAI's requirement R(epsilon)=o(epsilon^(sigma/p)).

Conversely, when that rate holds, uniform ages on (0,delta) with
delta proportional to e^(2/(p+2))epsilon^(sigma/(p+2)) have
g=e/delta<1 for small epsilon and achieve the same order as (AWD2.3).
The interval lies inside every fixed allowable H eventually. Thus
unbounded deterministic age weights do not improve the optimized
exponent of the certificate.

## AWD3. Precise remaining freedom

The theorem concerns the worst-case guarantee based only on total
population error, positivity of the retained birth decomposition, and
NPE's age-moment comparison. Actual correlations between the classifier
error and birth age could improve it; they are additional dynamics,
not consequences of rearranging a deterministic weight. Future-dependent
age selection also needs a new law comparison and is not covered by
NPE conditioning on initial information.

The calculation therefore closes an unbounded-weight loophole in this
specific certificate, while leaving the source/transport commutator
and uniform recent-base integrability as the unresolved interfaces.
