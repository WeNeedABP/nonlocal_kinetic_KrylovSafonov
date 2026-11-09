# A commuting velocity source retains a copied birth debit

Date: 2026-11-09. Author: `/root/cohort_decoder`. Abbreviation: CBA.
Status: exact auxiliary identities and a scope diagnostic; independent
audit requested. The target remains unresolved.

This checks a concrete possible use of RSC's remaining positive copy
current: retain a broad additive source, use its velocity convolution
to smooth the birth population, and integrate an information balance
from a coarse copy horizon to a fine one. The source DOES commute with
the joint copy, but its copied information loss is not paid by physical
label fidelity alone. The exact age reaction below retains that loss
and the difference between the current and birth populations.

## 1. One unchanged actual law and one additive source

Use one conservative actual kinetic law with immutable I in {0,1},
X'=V, bounded initial velocity, and a predictable increment-even
stable row with the original lower and upper bounds. Both the original
MRP law P and the TSC law Q satisfy this structural scope; they are
NOT identified with one another. Profile fidelity may be attached only
when it has been proved for the law being used.

Let Gamma be an even, smooth, compactly supported probability density
on velocity increments. Choose a constant rate kappa>0 with
kappa Gamma below a fixed fraction of the physical lower stable floor.
Mark that genuine channel of the existing jump measure. Its full
physical row, future control, immutable tag and all other jumps remain
unchanged. Unlike CDR, these marks do not depend on any copy variable.

Let k_tau be the SAME independent joint reflected kinetic stable copy
as in SFC. Write p_i(t,tau,z) for the copied phase density of color i,
where z=(y,c), and write p_i^X for its spatial marginal. Fix positive
copy times before using any differentiated formula. Define the linear
velocity-convolution operator

    C_Gamma f(y,c)=int f(y,c-w)Gamma(w)dw.

The normalized true source receiving prior is the ordinary physical
prior convolved in velocity with Gamma. Since this is a translation
convolution and the copy is independent,

    g_i=C_Gamma p_i                                      (CBA1)

is EXACTLY its copied receiving density. In particular
g_i^X=p_i^X. No claim about a positive-age descendant is used here.

For a pair of colored densities f=(f_0,f_1), put

    E(f)=int f_1^2/(f_0+f_1),
    r(f)=pi_1-E(f),

where each population below has the same tag masses pi_i. Zero total
density contributes zero. Let b=p_1/p, b_Gamma=g_1/g, and let

    J(p)=E(p)-E(p^X)>=0.

## 2. Exact birth dissipation and its conditional-information bound

The usual conditional-expectation square identity gives

    Delta_Gamma:=E(p)-E(g)
      =int p(z)int Gamma(w)
           [b(z)-b_Gamma(z+(0,w))]^2 dw dz >=0.         (CBA2)

Indeed, sample (I,Z) from p and an independent W with law Gamma.
Then b(Z)=E[I|Z] and b_Gamma(Z+(0,W))=E[I|Z+(0,W)].
The Markov chain I -> Z -> Z+(0,W) makes their square-information
difference exactly the conditional-expectation square

    Delta_Gamma=E|b(Z)-E[b(Z)|Z+(0,W)]|^2.            (CBA3)

Spatial observation is a common further projection, so

    0<=Delta_Gamma<=J(p),
    r(g)=r(p)+Delta_Gamma.                            (CBA4)

This is a useful precise bound. It does NOT say Delta_Gamma is
bounded by the information loss of the same velocity source before
copying. The two loss differences need not be ordered under an
additional observation.

If a strictly positive broad source density has the relative first
and second derivative bounds assumed in CBR2, the birth density g
also has those vertical relative scores by convolution. CBR2's
normalized vertical-curvature estimate then applies to this birth
density, with its actual attached admissible coefficient. This
statement requires those derivative hypotheses; a generic compact
Gamma does not have them. It neither propagates the scores through
positive physical age nor removes the term in CBA4.

## 3. Exact actual-age phase balance

For age h>0 use the equilibrium-seeded normalized actual weight

    S_h(t)=e^(-t/h)+(kappa h)^(-1)
                    sum_(source s<=t)e^(-(t-s)/h).

Let n_i(t,tau,z) be the copied phase densities of the S_h-weighted
actual populations. Their tag masses are pi_i, since the source
count has deterministic rate kappa even after conditioning on I.
At t=0 the seed gives n_i=p_i. The source receiving density in the
phase balance is g_i, not p_i. This distinction is essential: physical
X and I do not jump at a source, but physical V does.

The marked-jump product formula, using the true POSTvelocity, yields
the source term (g_i-n_i)/h. The other physical terms use the
S_h-weighted ACTUAL future row, whose conditional increment multipliers
remain inside the original even stable interval. Apply SFC's joint
phase copy calculation to that weighted population. With
D=partial_t-partial_tau, its exact perspective equation is

    D E(n)=T_n+[E(g)-E(n)-R_(g,n)]/h,                (CBA5)

where T_n is the genuine residual joint-phase information current and

    R_(g,n)=int g(z)[b_n(z)-b_Gamma(z)]^2 dz>=0.       (CBA6)

Here b_n=n_1/(n_0+n_1). CBA5 follows directly by differentiating the
perspective in the direction g-n:

    int [2b_n(g_1-n_1)-b_n^2(g-n)]
        =E(g)-E(n)-R_(g,n).

All expressions are normalized by kappa already. At a positive copy
floor the joint collision currents are defined by SFC's symmetric
second-difference majorants, with the true weighted latent rows.
The source marks are bounded, so the finite-source product and
localization interfaces used in CST apply. No new Markov semigroup
or source-receiver symmetry is assumed.

The equivalent risk equation is

    D r(n)=-T_n+[r(g)-r(n)+R_(g,n)]/h.              (CBA7)

For w(t,tau)=exp[-a(t+tau)] on [0,T] x [tau0,H], Dw=0,
let B_w be the complete four-face functional

    B_w(f)=e^(-aT)int_(tau0)^H e^(-a tau)f(T,tau)d tau
       -int_(tau0)^H e^(-a tau)f(0,tau)d tau
       +e^(-a tau0)int_0^T e^(-at)f(t,tau0)dt
       -e^(-aH)int_0^T e^(-at)f(t,H)dt.

Then exactly

    int_rectangle w T_n
       =-B_w(r(n))
        +h^(-1)int_rectangle w[r(g)-r(n)+R_(g,n)].   (CBA8)

The initial face uses the ordinary seeded population n(0)=p(0),
not the birth population g(0). The other three faces remain. An
independently imposed stopping death would add its true POST-age
removal term; no killing is being used in CBA5--8.

## 4. The actual logarithmic pressure retains the birth/current mismatch

Take a kinetic diagonal t=t0-tau on an interval for which t lies
inside [0,T]. For fixed positive copy endpoints and fixed h, the
strictly positive copy and balanced nonzero tag masses give r(n)>0.
One can first regularize r(n) by adding epsilon if needed and then
pass on a compact positive-copy interval. CBA7 gives

    d/dtau log r(n)(t0-tau,tau)
       =T_n/r(n)
        +[r(n)-r(g)-R_(g,n)]/[h r(n)].              (CBA9)

Consequently, with r_n(tau)=r(n)(t0-tau,tau),

    log[r_n(H)/r_n(tau0)]
      =int_(tau0)^H T_n/r_n d tau
       +int_(tau0)^H
           [r_n-r(p)-Delta_Gamma-R_(g,n)]/[h r_n]d tau.
                                                               (CBA10)

The endpoints in CBA10 are at their actual different physical
times t0-H and t0-tau0. Integrating this identity over t0 retains
the resulting endpoint strips; it does not replace them by a
same-physical-time comparison.

The birth loss Delta_Gamma has a favorable negative sign in the
second integral. However, the current-population excess r_n-r(p)
is present with the opposite sign. At fixed positive copy scale,
short-age convergence gives n -> g, not n -> p, for this PHASE
population. Thus that excess tends to Delta_Gamma and its leading
order cancels the displayed birth debit. It is incorrect to use
physical decoder purity to discard r_n-r(p) while retaining
Delta_Gamma, or to replace the true refit R_(g,n) by an ordinary-
population refit without proving the comparison.

To justify the stated zeroth-order convergence without a state-row
assumption, condition at each true source time and use the actual
stable maximal bound on its future. Bounded source increments and
the actual prehistory supply tightness uniformly over small ages.
Translations of the fixed positive-copy kernel are continuous in
joint L1; the source-to-current phase displacement converges in
probability to zero. At Lebesgue times in the ordinary colored law,
averaging source times in [t-u,t] converges to its true receiving
prior. The seed tends to zero for t>0. This proves n -> g in
time-integrated colored L1 on a fixed positive-copy rectangle.
No first-order rate, relative-density estimate, or preservation of
birth derivative bounds is asserted by this zeroth-order passage.

## 5. A concrete diagnostic: zero physical birth loss, positive copied loss

This is a fixed-time prior diagnostic, not a sharp-family kinetic
counterexample or a claim about an entire physical evolution.
Let I be balanced, let V=0 and let X=x_I with two distinct anchors.
Then I is determined by physical X. Every additive velocity source
preserves I perfectly, and its UNOBSERVED phase-information loss is
exactly zero. A common continuous field equal to i at x_i for all
velocities also has zero error at both physical departure and
receiving priors.

Nevertheless, for some two anchors the joint reflected stable copy
has STRICT conditional velocity information J(p)>0. Here is a proof
that does not invoke a Gaussian limit. If J were zero for every
pair of anchors, the likelihood ratio

    k_tau(y-x_1,c)/k_tau(y-x_0,c)

would be independent of c for every pair, almost everywhere. The
positive continuous copy density then forces factorization
k_tau(y,c)=g_tau(y)r_tau(c). This is impossible: the joint stable
characteristic exponent is a positive multiple of

    int_0^tau |eta-r xi|^sigma dr,

which is not the sum of a function of xi and a function of eta.
For any xi!=0 set eta=tau xi. The joint exponent is then
tau^(sigma+1)|xi|^sigma/(sigma+1), equal to its value at eta=0.
Factorization would add the strictly positive velocity marginal
exponent tau|eta|^sigma to the eta=0 value. Thus factorization
fails at every 0<sigma<2. The same local-ratio argument permits the two anchors
to lie in a fixed sufficiently small compact if desired.

Now choose a smooth even compact probability density Gamma_1 and
Gamma_L(w)=L^(-d)Gamma_1(w/L). For each fixed L it is a legal
bounded genuine source at a sufficiently small constant rate.
Convolving the copied velocity with Gamma_L removes its extra
information in the limit L -> infinity. Explicitly, if (G,C) is
the joint copy,

    ||Law(x_i+G,C+W_L)
            -Law(x_i+G) tensor Law(W_L)||_TVnorm
       <=E ||Gamma_L(.-C)-Gamma_L||_1 ->0.            (CBA11)

Translation continuity of Gamma_1 and dominated convergence prove
the last limit without any moment of C. Binary information is
Lipschitz in the two colored densities, so

    E(g_L)->E(p^X),
    Delta_(Gamma_L)->J(p)>0.                         (CBA12)

Thus a finite sufficiently broad legal source already has strictly
positive copied birth loss despite zero physical birth loss. The
rate becomes small as L grows; no rate-independent broad-source
communication gain is inferred. This example directly excludes
the proposed implication from physical birth fidelity to a small
copied birth debit.

## 6. Exact remaining obligation

The commuting source supplies a nonnegative copied birth debit,
an honest source smoothing operation at age zero, and the exact
phase-age and logarithmic balances CBA5--10. To turn them into
communication, one still needs a favorable estimate for the SAME
actual first-order birth/current mismatch

    [r(n)-r(g)-R_(g,n)]/[h r(n)],

or another argument that pays it together with T_n and the actual
endpoint strips. Mere physical near-purity, broad source scores
at birth, and separate nonnegative decoder error estimates do not
supply that estimate. The CBA12 diagnostic explains why a copied
conditional-information term survives even perfect physical
source fidelity. No complete resolution is claimed.

## Source ledger

- SFC, `../../legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- CBR, `../../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`.
- CST, `../../2026-11-03-window/alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`.
- RSC, `../../2026-11-03-window/alternative_reset_source_spatial_current_cancellation.md`,
  `b3e36907824075263398e3104cde262d2a70e309`.
- EWR, `../../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
  `eef042befe06f2fde5a5e206bba7b154bb39a08b`.
- CDR, `copy_velocity_dependent_reset_selection_and_reaction.md`,
  `50947437f36113963a2c6fecf60a504a1f703db4`.

The characteristic-function and information calculations in CBA2--12
are reconstructed here. The source/age chronology is the same actual
one as CST/RSC; no clock or copied label is substituted.
