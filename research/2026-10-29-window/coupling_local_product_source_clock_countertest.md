# A fresh product source does not prevent clock explosion in the local diagnostic

Date: 2026-10-29. Author: `/root/coupling`.

**Status:** proved local integration of LHH and OCE, pending their
independent audits. This is sigma=2 only. It supplies no immutable
spatial tag and no solution-selected color-energy bound.

Inputs read in full:

- `coupling_local_adjoint_non_l2_stationary_density.md`, ASN, blob
  `e0634a8be2224f59bc04179863bde509efe1697f`.
- `trace_local_finite_law_non_l2.md`, FL, blob
  `9bdcd7d0cc39f3bafc6eaaee75bfe98dd960aa84`.
- `coupling_local_harmonic_origin_hitting.md`, LHH, blob
  `8b6d92dc0c40aa7438c561655c2caec07efb39fd`.
- `coupling_origin_clock_explosion_cutoff.md`, OCE, blob
  `ed96e8b17678d4240d2f3aaf8c3507948005dcd3`.

## LPC1. Statement

Fix gamma=11/4 and the autonomous bounded scalar local coefficient
a(x,v) from ASN. Fix T>0 and choose a smooth positive velocity
probability density

    nu(v)=c_l(1+v^2)^(-l),             l>1.

There is a probability density g in position and an actual conservative
kinetic law with literal initial product g(x)nu(v), zero velocity
drift, and bounded positive local velocity covariance such that

    liminf_(epsilon->0) integral_0^T
             (law(X_t)*phi_epsilon)(X_t)dt=infinity

with positive probability. The coefficient can be the SAME autonomous
state coefficient a for the entire law.

There is also a variant with a spatial occupation density rho for
which integral_0^T rho(t,X_t)dt is infinite with positive probability.
For this variant a predictable initial branch may choose between a
and one constant admissible covariance. No common-state assertion
is made for that variant's pathwise conclusion.

Thus literal independence of the fresh initial velocity from position
does not, by itself, supply either PCC's density-clock premise or its
stronger Gaussian-clock premise in the local analogue. The initial
position density g is singular but integrable near zero; no smooth
position source, point anchor, or classical nearbinary field is claimed.

## LPC2. The stationary-profile law really hits and has an exploding clock

Choose the polynomial tempering exponent m in FL as large as needed
below. FL provides an actual law P^q for the exact coefficient a,
initially q=Z^(-1)(1+x^2+v^6)^(-m)mu, with

    e^(-Ct)q<=P_t^q<=e^(Ct)q,         0<=t<=T.

The spatial marginal of q is bounded below by
c |x|^(-(gamma-1)/3) near zero. LHH5.4, integrated over a sufficiently
small initial neighborhood of the origin (which q charges), proves

    P^q(tau_0<T/2)>0.

Set kappa=gamma-2=3/4 and use F=h from LHH. OCE applies with
eta=kappa. Its critical radial clock has exponent 2-kappa=5/4,
while the spatial lower density has kinetic degree gamma-1=7/4.
Since 7/4>=5/4, OCE6 shows that, on tau_0<T/2, every subsequent
positive time interval has an infinite integral of that spatial
power. The lower marginal bound is uniform up to T. Therefore both
the self-density clock of P^q and its Gaussian collision clocks
diverge on an event of positive probability.

This conclusion uses the actual origin hit and the stopped cutoff
argument. It is not inferred from the infinite mean of the clock,
the failure of an L2 bound, or a dimensional recurrence heuristic.

## LPC3. Initial product domination

The explicit profile gives mu<=C(|x|^(1/3)+|v|)^(-gamma). For x!=0,

    q(x,v)<=C |x|^(-gamma/3)
             (1+x^2)^(-m/2)(1+v^6)^(-m/2).

Here (1+x^2+v^6)^2>=(1+x^2)(1+v^6). Choose m with
3m>=2l and gamma/3+m>1. Then

    (1+v^6)^(-m/2)<=C nu(v),

and the normalized spatial function

    g(x)=c_g |x|^(-gamma/3)(1+x^2)^(-m/2)

is an integrable probability density: gamma<3 handles the origin,
and the displayed tail inequality handles infinity. Thus for some
finite A,

    q(x,v)<=A g(x)nu(v).                            (LPC3.1)

Pick 0<theta<1 with theta A<=1/2 and define

    r(x,v)=[g(x)nu(v)-theta q(x,v)]/(1-theta).

This is a nonnegative probability density. Starting a second actual
law from r and mixing its initial branch with P^q in proportions
1-theta and theta gives exactly g tensor nu at birth. The density
lower bound theta e^(-CT)q survives in every one-time marginal.
This is an initial positive mixture, not a future-conditioned law.

## LPC4. Existence from the complementary density under the exact a

For the common-state version, the complementary law can be taken
with the same coefficient a. Here is an elementary existence check
specific to the ASN coefficient, avoiding a uniqueness assertion.

The coefficient a is bounded between fixed positive constants and
is continuous off the two axes x=0 and v=0. Its finite angular
joining point L_* is a continuity point. Smoothly mollify a, retaining
the same bounds, to obtain globally smooth coefficients a_n with
bounded derivatives for each n and locally uniform convergence to
a away from the axes. The smooth equations

    dX_t=V_t dt,       dV_t=sqrt(2a_n(X_t,V_t))dB_t

have conservative solutions from r: their coefficients are globally
Lipschitz for each n and their velocity noise is uniformly bounded.
Uniform compact-containment and increment bounds give a continuous
path limit. Retaining the bounded quadratic-variation controls gives
a continuous local martingale V with bracket 2 integral b_t dt,
where lambda<=b_t<=Lambda, before identifying the coefficient.

The limit spends zero time on v=0. For instance apply the ordinary
Ito formula to sqrt(v^2+delta^2), whose second derivative is at
least c/delta on |v|<=delta. Its Lipschitz constant is one, and the
velocity martingale increment has expectation at most C sqrt(T).
This gives

    E integral_0^T 1_(|V_t|<=delta)dt<=C delta sqrt(T),

and hence zero occupation of v=0. The initial law has a finite first
velocity moment because l>1, so this calculation is integrable;
localization gives the same conclusion more generally.

Since X is absolutely continuous with derivative V, it has derivative
zero almost everywhere on {X=0}. The part of that set with V!=0
therefore has zero time measure, and its remaining part has just
been handled. Thus x=0 has zero time occupation as well.

Under a Skorokhod representation, path convergence is uniform on
compact times. For almost every time the limiting state is off both
axes, where a_n converges locally uniformly to the continuous a.
Bounded convergence in the martingale identities identifies
b_t=a(X_t,V_t). This gives the required conservative exact-coefficient
law P^r from r. No future path event was conditioned on, and no
claim of weak uniqueness or a Markov selection is needed.

The mixture theta P^q+(1-theta)P^r still solves the SAME autonomous
martingale problem. Its spatial marginals dominate theta e^(-CT)
times the spatial marginal of q. The event inherited from the first
branch has positive probability and hits the origin before T/2.
OCE6 then proves the Gaussian-clock conclusion in LPC1. This argument
does not need absolute continuity of the complementary marginals.

## LPC5. A version with a literal spatial density

Alternatively, run an additive local kinetic diffusion with any
constant covariance in [lambda,Lambda] from r. Its positive-time
phase law has a Gaussian density after convolution with the initial
probability, so its spatial occupation has a density. The q branch
already has densities by FL. The initial mixture therefore has an
actual spatial occupation density rho and retains the same lower
bound theta e^(-CT)q_x.

The initial branch is retained in the filtration. The resulting
velocity covariance is predictable, bounded and positive, with zero
drift. On the q branch the actual process still uses the exact ASN
coefficient, hits the origin with positive probability and has the
exploding spatial-power clock. Since the TOTAL spatial density rho
dominates that same spatial power, its self-density clock is infinite
on the hit event. OCE6 also gives Gaussian-clock divergence.

One-time state averaging could preserve the total marginals, but it
would not automatically preserve this pathwise hitting event. No
such replacement is used to claim the self-density-clock conclusion.

## LPC6. Scope for the first-receiver research route

The chosen nu can have the polynomial tail and bounded relative
derivatives used for a fresh stable receiver. The local diagnostic
has a genuine product source and an actual conservative dynamics.
Its failure mechanism is a recurring accessible phase singularity,
paid here through the harmonic function and the cutoff clock lemma;
the statement does not depend on an unproved excursion construction.

All dynamics in this note are nevertheless local, sigma=2. Applying
this obstruction to the exact nonlocal target requires a positive
nonlocal superharmonic function, actual origin hitting, and a finite
lower-density law under that same coefficient. Those are separate
obligations. Even if paid, a generic fresh-source clock countertest
would not refute a clock estimate that also uses the sharp family's
vanishing color energy or its immutable spatial tag.
