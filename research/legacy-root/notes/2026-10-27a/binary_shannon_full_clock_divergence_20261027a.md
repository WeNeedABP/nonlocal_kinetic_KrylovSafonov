# Binary Shannon concavity does not give a finite full-clock passive budget

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary calculation, author checked; independent
review requested. The favorable two-atom concavity was considered by
the near-local worker; this note supplies its full-clock integrability
boundary. It is not an obstruction to every possible entropy argument.

Use the scalar stable copied covariance and Gaussian observation
conventions of APB, `arbitrary_phase_binary_clock_bound_20261027a.md`
(`95b50583ea127d988977468f96264ce5605df4ee`). All calculations below
are explicit for two atoms and the common ADDITIVE current map.

## BSD1. The two-atom Shannon first variation is nonpositive

For two Gaussian phase components with binary labels I=0,1, the posterior
log odds l(O)=log(m(O)/(1-m(O))) are affine in the observation O.
The convex binary Shannon perspective has first-variation expectation

    T_Sh=E[psi_I(l(O_post))-psi_I(l(O))],
    psi_1(l)=-log(1+exp(-l)),
    psi_0(l)=-log(1+exp(l)).                              (BSD1.1)

Both functions are concave, have derivative of absolute value at most
one, and have second derivative -m(1-m). Conditional on the hidden
atom and the original observation, an independent centered velocity
mark changes l by a centered scalar random variable. Jensen therefore
gives T_Sh<=0 whenever the relevant expectation is finite. At a fixed
Gaussian current size q it is finite and the conclusion applies even
to different centered mark distributions at the two atoms.

This sign is stronger than the corresponding quadratic statement for
some frozen experiments. It does not by itself justify integrating
the Shannon first variation over every q and copied horizon h.

## BSD2. An explicit additive two-atom experiment

Take equal prior probabilities at phase points (-d,0),(d,0), d>0,
with their binary labels, and take the same additive mark B_q at both
atoms. Let sigma in (0,2), alpha=sigma/2, and
nu(dq)=c_alpha q^(-1-alpha)dq. Fix an amplitude a>0.

At copied horizon h write its scalar Schur quantities as B_h>0 and
mu_h>0. For Gaussian covariance 2a C_h, the sufficient statistic is
S=O_x+mu_h O_v. The log odds and its velocity coefficient are

    l=d S/(a B_h),       b_h=d mu_h/(a B_h).

At the positive atom the random log odds have law

    l=D_h+sqrt(2D_h) Z,       D_h=d^2/(aB_h),             (BSD2.1)

where Z is standard Gaussian. At the negative atom the law is reflected.
The current changes l by b_h B_q.

For each fixed positive h, the complete q integral is already minus
infinity if 0<sigma<=1. Indeed psi_i has linear growth in the wrong
tail. As q tends to infinity,

    -T_Sh(q,h)>=c |b_h|sqrt(q)-C E(1+|l|).

For sufficiently large q the first term dominates. The integral of
sqrt(q)q^(-1-sigma/2) diverges exactly for sigma<=1.

If 1<sigma<2, the q integral at each fixed h is finite. The Lipschitz
and bounded-second-derivative estimates, together with centering, give

    0<=-T_Sh(q,h)<=C min(b_h^2 q, |b_h|sqrt(q)).           (BSD2.2)

The first term is integrable at q=0 and the second at infinity in this
order range. Thus the following horizon divergence is not an artifact
of an undefined fixed-h current.

## BSD3. Rare large jumps force divergence as the copied horizon vanishes

Continue with 1<sigma<2. Integrating Gaussian current sizes produces
the ordinary scalar stable Levy kernel. By the even centered formula,
the complete q current is a positive fixed multiple of

    Q_h=(1/2) E integral_R
        [psi_I(l+b_h w)+psi_I(l-b_h w)-2psi_I(l)]
                                             |w|^(-1-sigma) dw.

Every integrand in this formula is nonpositive by concavity. There is
therefore no cancellation when obtaining the next lower bound on -Q_h.

Suppose D_h is large. On the positive-label event
D_h/2<=l<=2D_h, whose conditional probability is bounded below by a
positive constant, and for z=|b_h w|>=4D_h, one has

    psi_1(l-z)<=l-z<=-z/2,
    psi_1(l+z)<=0,
    -2psi_1(l)<=2 exp(-D_h/2).

Consequently the centered second difference is at most -z/4, after
increasing the fixed lower threshold for D_h. Integrating over
|w|>=4D_h/|b_h| gives

    -Q_h>=c_sigma |b_h|^sigma D_h^(1-sigma).              (BSD3.1)

The same bound could be obtained from the finite annulus between that
radius and twice that radius. Its source is a wrong-classification
large jump, with the full negative square/entropy structure retained.

Now use copied-clock scaling. With gamma=1+1/sigma and unit-horizon
Schur quantities B,mu,

    B_h =_law h^(2gamma)B,
    mu_h =_law h mu.

Choose one fixed positive-probability event on which B and mu are
bounded above and bounded away from zero. Such an event exists since
B is finite and positive and 0<mu<1 almost surely. The same event may
be used for the unit-horizon variable in each marginal scaling identity;
no pathwise equality for an unchanged clock is asserted.

On this event, uniformly for a in any fixed compact positive interval,

    |b_h|^sigma D_h^(1-sigma)
       =d^(2-sigma) mu^sigma/(aB)
                                  h^(sigma-2-2/sigma).  (BSD3.2)

The exponent is

    sigma-2-2/sigma = -1-gamma(2-sigma)<-1.

All other copied events still have nonpositive current. Hence, for
all sufficiently small h_0 and one fixed H>0,

    -E_copy integral_(h_0)^H Q_h dh
          >=c d^(2-sigma) h_0^(-gamma(2-sigma))-C.         (BSD3.3)

Integrating amplitudes over a fixed positive logarithmic interval
preserves this divergence. Therefore the full q/h Shannon passive
first variation is minus infinity, and its absolute budget is infinite,
for EVERY 0<sigma<2 in this common additive two-atom experiment.

For 1<sigma<2 the offending corner has h tending to zero while relevant
velocity jumps have size comparable to d/h, or q comparable to (d/h)^2.
A fixed finite current band does not exhibit this particular divergence.
The statement retains the target's full large-jump tail.

## BSD4. Scope for a possible entropy method

The binary Shannon entropy itself remains bounded. An infinite negative
FIRST VARIATION is compatible with a finite nonlinear entropy increment:
the corresponding nonnegative perspective remainder can also be infinite
when those two pieces are separated. Thus neither a finite endpoint
entropy difference nor the favorable Jensen sign licenses the full-clock
first-variation chain rule used for bounded-derivative quadratic colors.

This calculation concerns a frozen two-atom prior. It does not prove
that a suitably regularized entropy, an actual physical-time balance
with all its boundary terms, or a different nonlocal reference
observation is impossible. It identifies the precise tail/horizon cost
that such a proposal must retain. No target counterexample is claimed.
