# A fixed singular-base source has no velocity-scale logarithmic birth loss

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary proof; independent reconstruction requested.
This uses the actual PSH hyperplane structure and retains a FIXED source.
It does not assume phase density, global monokineticity, or a continuity
equation restricted to the singular component. The spatial transport
gradient remains unresolved.

## HSC1. A probability lemma on one receiving fiber

Fix `d>=1` and use the isotropic IMO probability density

    p_R(y)=c_d' R^3/(R^2+|y|^2)^p,
    p=(d+3)/2,           0<R<=1.                    (HSC1)

Let pi and eta be probability measures on velocity space. Suppose eta
is supported in one affine hyperplane

    H={v:n.v=b},       |n|=1.

Pi need not be supported in H. Let kappa be a receiving probability
whose one-dimensional normal projection `n.Y-b` has a density bounded
by a finite M, and assume pi and kappa have finite logarithmic moments.
Write

    a_R=p_R*pi,       b_R=p_R*eta,       kappa_R=p_R*kappa.

There is a constant depending only on d and M such that

    integral kappa_R(y) log_+(b_R(y)/a_R(y))dy
       <=C[1+integral log(1+|v|)pi(dv)
                           +integral log(1+|v|)kappa(dv)].      (HSC2)

The bound is uniform in R, eta, the hyperplane offset b, and the
hyperplane direction n. It has no inverse-age cap, recent moment,
or `log(1/R)` loss.

To prove it, hyperplane support gives

    b_R(y)<=c_d' R^3/[R^2+dist(y,H)^2]^p.

Jensen applied to the logarithm of the positive pi convolution gives

    log a_R(y)>=log(c_d' R^3)
                           -p integral log(R^2+|y-v|^2)pi(dv).

Thus the common `3 log R` cancels EXACTLY:

    log(b_R/a_R)(y)
      <=p{integral log(R^2+|y-v|^2)pi(dv)
                                     -log[R^2+dist(y,H)^2]}.
                                                               (HSC3)

For R<=1 the first logarithm is bounded above by
`log 2+2 log(1+|y|)+2 log(1+|v|)`. The negative second logarithm is at
most `2 log_+(1/|n.y-b|)`. These upper bounds are nonnegative, so they
also bound the positive part on the left of (HSC3).

The normal projection of kappa_R still has density at most M, since
convolution with a probability measure cannot increase that bound.
Consequently

    integral kappa_R log_+(1/|n.y-b|)
       <=2M integral_0^1 log(1/u)du=2M.             (HSC4)

The logarithmic moment of p_R is bounded uniformly over R<=1, and
`log(1+|v+z|)<=log(1+|v|)+log(1+|z|)`. Integrating the remaining terms
of (HSC3) proves (HSC2). In particular, no lower density for eta and no
absolute continuity of either old or recent conditional velocity law
was used.

If both pi and eta are supported on the same hyperplane, the lemma
applies in particular. In d=1 that hyperplane is one point, so then
`a_R=b_R` exactly. This exact equality is asserted only where both
conditional probabilities are defined; it is not an assignment of a
conditional recent law on a zero-recent-mass fiber.

## HSC2. The actual GMS source satisfies the normal density condition

Use the fixed GMS law, its uniformly comparable population mu, base
projection m, and source `lambda B`, with `lambda<=A0 m`. Its compact
smooth increment receiver is

    B_z=pi_z^W*Gamma,       z=(t,x).

For every unit vector n, the normal projection of Gamma has a bounded
density, uniformly in n. Indeed, if Gamma is supported in the ball of
radius R0, its hyperplane slice integral is at most
`||Gamma||_infinity` times the `(d-1)`-dimensional volume of that ball.
For d=1 this is the ordinary density bound. Convolution with any incoming
probability pi_z^W preserves this projected-density bound, as does the
additional velocity observation p_R. Translating by the offset b does
not change it.

GMS also pays the integrated logarithmic moments of the old population
and of the receiving source. The same argument works with a fixed
nondegenerate Gaussian absolute receiver, since its one-dimensional
projected densities and logarithmic moment have fixed bounds.

## HSC3. Retain the source on the singular base, not a restricted equation

Let S be the PSH singular base component on which the conditional
velocity law of mu is supported in a measurable affine hyperplane H_z.
Its normal can be normalized to have unit velocity component: a null
normal with zero velocity component would contradict the positive
weighted zeroth moment of a nonzero conditional probability.

Choose one fixed finite positive retained source

    lambda0 B,       0<=lambda0<=lambda restricted to S,

with the usual interior physical-time window and positive future
horizon. Keep the WHOLE denominator population mu and its whole source
lambda B. Let nu_h be the actual normalized recent cohort from this
retained source. Then `h nu_h<=mu` and its mass is bounded by a fixed L.
The exact RAD phase equation has numerator source `(lambda0 B-nu_h)/h`.
No derivative of `1_S` is taken and no equation is restricted to S.

Disintegrate over m at the exact base:

    mu=m pi_z,
    nu_h=m q_h(z) eta_(h,z),       0<=q_h<=1/h.

For m-almost every z in S with q_h(z)>0, eta_(h,z) is supported in
the SAME H_z because nu_h is dominated by mu. On fibers where q_h=0,
the observed recent phase density is identically zero and the positive
birth test below is zero; no conditional eta is needed there.

After velocity observation alone, write

    m_R(z,y)=m(dz)a_(R,z)(y),
    n_(h,R)(z,y)=m(dz)q_h(z)b_(h,R,z)(y),
    r_(h,R)=q_h b_(h,R)/a_R,
    S0_R(dz,dy)=lambda0(dz)(p_R*B_z)(y)dy.

For every fixed truncated entropy threshold A>=1, use OCE's smooth
convex entropy with `0<=Phi_A'(r)<=log_+r`. The probability lemma and
`log_+(q b/a)<=log_+q+log_+(b/a)` give

    integral S0_R Phi_A'(r_(h,R)) <= C_*             (HSC5)

uniformly in h and `0<R<=1`. Here one may take

    C_*=A0 L+C[lambda0(all)
           +A0 integral log(1+|v|)mu(dz,dv)
           +integral lambda0(dz)integral log(1+|v|)B_z(dv)],
                                                               (HSC6)

with C depending only on d and the fixed receiver's projected-density
bound. The base term is paid by
`integral lambda0 log_+q_h<=A0 integral m q_h<=A0 L`.
The old conditional logarithmic moment is paid by `lambda0<=A0 m`.
All remaining terms are precisely the finite GMS source moments.

This is a bound for the FULL positive phase birth test. It does not
define or separately bound a signed conditional KL difference on a
fiber where the recent base mass is zero. Thus that genuine conditional-
trace issue does not invalidate (HSC5).

## HSC4. Legitimate removal of common base observation at fixed h and R

The entropy identities use common smoothing in the base. The following
elementary observation argument proves that their source term has the
limit just bounded, in the REQUIRED fixed-parameter order.

Let `0<=nu<=M mu` be finite measures on a Euclidean space, and let S be
a finite measure absolutely continuous with respect to mu. Pass all
three through the same approximate-identity observation, adding a small
Gaussian only in designated base coordinates and retaining the other
coordinates exactly. If r_e is the observed density ratio and r0=dnu/dmu,
then for every continuous bounded F on [0,M],

    integral (observed S) F(r_e)
                         -> integral S F(r0).       (HSC7)

Here is a proof that does not require a density for the raw base measure.
Under mu, r_e is the conditional expectation of r0 given the noisy
observation. Approximate r0 in L1(mu) by a bounded uniformly continuous
function g. The conditional-expectation contraction and
`E|g(U+eG)-g(U)|->0` show

    E_mu |r_e(U+eG)-r0(U)|->0.

The same convergence in probability holds under `S(dU) law(G)`, by
absolute continuity. Boundedness of F then gives L1 convergence under
that finite measure and proves (HSC7). This also proves the statement
for arbitrary approximate-identity observations for which the displayed
uniformly continuous test convergence holds.

Apply this lemma AFTER fixing h and R and performing velocity
observation. The measures mu_R and nu_(h,R) obey the cap M=1/h.
Moreover `S0_R<<mu_R`: its base lambda0 is dominated by m, and a_R is
strictly positive at every velocity. Its phase density ratio need not
be uniformly bounded; absolute continuity is sufficient for (HSC7).
Use the bounded continuous test F=Phi_A' on [0,1/h]. A compact continuous
physical-time cutoff can be included and passed through the observation
in the same argument. Thus the source term converges to (HSC5), and
its LIMIT is bounded by C_* independently of h and R.

The equal vanishing positive background used by RAD/OCE is harmless in
this fixed-parameter passage. If b_e is added to both observed priors,
the new ratio is `(n_e+b_e)/(m_e+b_e)` and remains bounded by
`max(M,1)`. Its L1(m_e) difference from the original ratio is at most
`C_M mass(b_e)`, which tends to zero. The observed source measures are
uniformly absolutely continuous relative to m_e for fixed h,R: truncate
the FIXED density dS0_R/dmu_R at K before observation, bound that part
by K m_e, and make the remaining source mass small. Thus the same source
limit holds with this background. Its other equation corrections remain
exactly those retained in RAD; this assertion concerns the birth test.

On a fixed positive age interval `[a,b]`, one may take `R=R(h)>0` and
integrate this convergence in age. The birth test is bounded by the
fixed cap `log_+(1/a)` (or the corresponding fixed smooth-truncation
bound), and the source has fixed finite mass. Dominated convergence
therefore gives the age-integrated source limit with the SAME order:
first remove base observation on `[a,b]`, then allow a to decrease.

This is not a uniform estimate at a joint base-blur/velocity/age scale.
No rate of this convergence is asserted. Different base fibers can have
different hyperplanes, so the raw hyperplane support is not inherited
by a positive-width base mixture. Reversing the order in HSC4 would
require a separate quantitative estimate.

## HSC5. Consequence and remaining transport obligation

On this one FIXED retained singular-base source, OBE's former
`log(1/R)/h` positive birth loss can be replaced, AFTER fixed-h,R base
smoothing removal, by `C_*/h`. The numerator damping remains `-H/h`
by convexity, and the whole nonnegative denominator source is still
favorable. OCE pays the signed collision by `C R^(-sigma)L`, even for
different history-conditioned rows. IMO's increasing observation scale
has favorable entropy sign. At `R(h)=h^(1/sigma)` both the collision
and the positive birth budgets are therefore of order `1/h` in this
precisely ordered limit.

The signed spatial transport production is still present. The current
is the observed ORIGINAL velocity current, and its VOC coefficient is
at most `C h^(2/sigma-1)`. There is still no bound for the spatial
logarithmic gradient in the fixed-age zero-base-blur limit. HSC4 cannot
be used as a uniform source bound along an artificial spatial heat
trajectory without a quantitative base-mixing estimate.

This result explains exactly where the PSH singular-base hypothesis
enters and why the unconditional velocity-only FLC obstruction does
not refute it. It pays a fixed-source birth interface needed by the
actual RSE contradiction; it does not yet prove the required spatial
production upper bound or the original Holder estimate.
