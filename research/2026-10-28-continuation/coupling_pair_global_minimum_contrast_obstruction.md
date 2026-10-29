# A curvature-independent angular oscillation requirement

Date: 2026-10-28. Author: /root/final_coupling_audit.
Status: exact necessary condition for the PCS/PSR safe smooth log
generator criterion; not an obstruction to the unrestricted PDE.

Use S, theta, H, and the radial clock of
`coupling_pair_strict_log_power_equivalence.md`. Let

    H(z)=log S(z)+psi(theta(z)),
    M=max psi-min psi.

Since H is coercive, it has a finite global minimizer z_*. At such
a point H'(z_*)=0. Every centered jump increment is nonnegative,
every selected two-point increment is nonnegative, and the favorable
reflection term is exactly zero. Thus only transport can make the
safe generator strictly negative at z_*.

The exact transport formula, equivalent to PPB2, is

    D_H(z)=beta z S(z)^sigma [1-z H'(z)],
    beta=1/(1+sigma).

Consequently every global minimizer of a strict log profile must be
negative. In particular, an even psi cannot work: H is then even,
and its minimum set contains a nonnegative point. Together with
`coupling_pair_even_depression_obstruction.md`, this shows that neither
an arbitrary pure odd angular correction nor an arbitrary pure even
angular correction can provide the strict criterion. Both a skew
and an even depression are needed.

There is also a quantitative obstruction that does not use any
derivative bound on psi. Write z_*=-r, r>0. Because H(z_*)<=H(0),

    log S(z_*)<=psi(0)-psi(theta(z_*))<=M,
    r S(z_*)^sigma<=S(z_*)^(1+sigma)<=exp((1+sigma)M).

For every z and |eta|>=2, the inequalities |z|<=S(z) and
S(a)>=|a| give

    H(z+S(z)eta)-H(z)>=log(|eta|/2)-M,
    H(z-S(z)eta)-H(z)>=log(|eta|/2)-M.

Hence the centered log increment is at least
log(|eta|/2)-M on |eta|>=2exp(M). Its positive stable integral
is bounded below by

    2 integral_{2exp(M)}^infinity
           log(eta/[2exp(M)]) eta^(-1-sigma)deta
       =2^(1-sigma) exp(-sigma M)/sigma^2.

At the global minimum, all remaining jump contributions are
nonnegative. Every admitted PCS or PSR action therefore satisfies

    L_H(z_*,action)
      >= -exp((1+sigma)M)/(1+sigma)
         +(Lambda-lambda)2^(1-sigma)exp(-sigma M)/sigma^2.

Strict negativity forces the necessary condition

    Lambda-lambda
       < [sigma^2 2^(sigma-1)/(1+sigma)]
                                      exp((1+2sigma)M). (GMO1)

Thus, with lambda fixed, no uniformly bounded angular oscillation
can supply strict safe profiles at unbounded contrast, even if the
angular curvature is allowed to become arbitrarily large. Whenever
the logarithm below is positive, (GMO1) implies

    M > log((Lambda-lambda)(1+sigma)
                         /[sigma^2 2^(sigma-1)])/(1+2sigma).

The bound uses Lambda-lambda in the chosen radial/transport
normalization, not only the dimensionless contrast ratio; it is
not invariant under an unrecorded rescaling of velocity or time.
It applies to the safe operator with the displayed structural
upper residual coefficient. It does not assert that an actual
pair of kernel rows realizes that upper bound at all states.

This obstruction still permits contrast-dependent logarithmic
angular oscillation, so it neither rules out a full-contrast profile
construction nor provides one. It gives an analytic scaling condition
for the next search: large contrast must change the amplitude of the
angular correction, not merely refine its curvature or its numerical
resolution.
