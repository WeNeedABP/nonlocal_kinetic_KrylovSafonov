# SCR35 — Smooth compatible rows and an actual Hilbert-moment feedback law

20 November 2026. Author: `/root/envelope`.
**New finite-stage construction; independent audit requested.**
This closes a particular existence/calculus interface for an explicitly
CHANGED approximately compatible row. It does not assert regularity,
uniqueness, or a common density for the originally prescribed Borel row,
and it does not close the target Holder theorem.

Exact inputs: DMT35 v2,
`envelope_dynamic_moment_targets_and_synchronous_residual_current.md`,
`79fd02a2ca2385fb08a6f745c8c6ab1846f75d01`; HNU35,
`c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`; GAC35,
`f6bed0013f753cdfe13d079e06053c5cbff3d3c6`.
The proof below is direct. In contrast with a finite-feature chattering
limit, its final active probability is unique, so its synchronous target
jump is one actual `d_mu(w)`, not a nonlinear average of jump generators.

## S1. Scope and finite-stage hypotheses

Use DMT's notation

    D=partial_t+Bz.grad_z,       Bz=(v,0),
    L_k f=(1/2) integral delta_w^2 f k(t,z,w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2,
    lambda<=k(t,z,w)=k(t,z,-w)<=Lambda.                 (S1)

Fix a finite time interval and an interior compact source set
`U_0 compactly contained in U`. All cutoff fields in this note are
globally bounded and continuous, classical on a neighborhood of U,
and have the uniform receiving integrability needed below. A sufficient
concrete hypothesis is bounded continuous `F,ell`, continuous bounded
`F_t,ell_t,grad_x F,grad_x ell,D_v^2F,D_v^2ell` after a smooth
compact source/receiving cutoff. Native fields may be treated only after
their actual cutoff and full original receiver error have been paid.

Assume `F>=0`, `0<=ell<=1`. Let `A,B_0,a_ell,e_ell` be
continuous on U, with `B_0>=0`. For every source `s=(t,z)` in U
there is at least one admissible even row `k_s(w)` such that

    (D+L_(k_s))F(s)<=A(s)-B_0(s),
    |(D+L_(k_s))ell(s)|<=a_ell(s)+epsilon B_0(s),
    Gamma_(k_s)(ell)(s)<=e_ell(s)+epsilon B_0(s).        (S2)

Here `Gamma_k(ell)=integral |Delta_w ell|^2 k nu`.
The initially supplied row is one way to certify nonemptiness.
There is no assertion that it is continuous.

The continuity assumption on B_0 is substantive. For the native harmonic
birth one can use a fixed lower-row birth: if

    B_k(s)=integral J(s,w) k_s(w)nu(dw),       J>=0,

and `J(s,.)` is continuous into L1(nu), set
`B_*(s)=lambda integral J(s,w)nu(dw)`.
Then `B_*<=B_k<=(Lambda/lambda)B_*`. Replacing B_k by B_* in the
upper F source and increasing the label coefficient by Lambda/lambda
produces continuous certificates of the form S2. This does not smooth an
arbitrary Borel reserve without an identified nonnegative integrand.

## S2. A smooth row selection with an arbitrarily small source debit

For every `delta>0` there is an even row `k^delta(s,w)` with the
same bounds lambda and Lambda, smooth in s as an L-infinity-valued
map locally on U_0, such that on U_0

    (D+L_(k^delta))F<=A+delta-B_0,
    |(D+L_(k^delta))ell|<=a_ell+delta+epsilon B_0,
    Gamma_(k^delta)(ell)<=e_ell+delta+epsilon B_0.       (S3)

All receiving values in these inequalities are the literal values of
the declared cutoff fields. No row acts at the receiving phase instead
of the source phase.

To prove the assertion, write S2 as finitely many linear inequalities

    c_j(s)+integral g_j(s,w) k_s(w)nu(dw)<=0.            (S4)

The absolute source condition is two such inequalities. The functions
`c_j` are continuous, and `g_j(s,.)` are continuous into L1(nu).
For paired increments the small-mark bound comes from D_v^2, while
bounded continuous receiving values and the full integrable tail give
dominated convergence away from zero. Squared label increments use
the corresponding first derivative bound near zero. Thus no divergent
first-difference integral is introduced at sigma>=1.

At each `s_l` choose one admissible row `k_l`. For sources in a
sufficiently small neighborhood of `s_l`,

    c_j(s)+integral g_j(s,w)k_l(w)nu(dw)<=delta

for every j. Indeed the error is at most

    |c_j(s)-c_j(s_l)|+Lambda ||g_j(s,.)-g_j(s_l,.)||_L1.

Choose a smooth partition of unity `chi_l` subordinate to these
neighborhoods, finite on a neighborhood of the compact U_0, and put

    k^delta(s,w)=sum_l chi_l(s) k_l(w).                 (S5)

Convexity gives S3, evenness and ellipticity are exact, and derivatives
in s are just finite sums of derivatives of chi_l times fixed bounded
rows. An additional smooth cutoff extends the row to all sources by
an arbitrary fixed admissible row outside U without altering it on U_0.

No modulus or number-of-channels bound uniform in the finite-stage
fields is asserted. Smoothness in the mark variable w is neither
needed nor claimed. This construction preserves the actual source
certificates up to delta; it is not a coefficient-regularity theorem
for the original row.

## S3. A separating Hilbert feature family and the unique optimizer

Let E be a separable Hilbert space. Choose a bounded continuous
feature map `Psi(t,a) in E` with bounded first phase derivatives,
bounded D_v^2 Psi and bounded D Psi. Assume their coordinate tails
vanish uniformly:

    sup_(t,a) ||(I-P_m)Psi|| +
    sup_(t,a) ||(I-P_m)grad_v Psi|| +
    sup_(t,a) ||(I-P_m)D_v^2 Psi|| +
    sup_(t,a) ||(I-P_m)D Psi|| ->0.                    (S6)

One obtains this by weighting a countable separating family of compact
smooth scalar tests sufficiently fast; a fixed finite-stage native
ell can be added as one coordinate. Time derivatives can be included
in the same tail convention. The family separates Borel probabilities
on phase space. Its quantitative inverse need not be continuous on
unbounded sets, and no such assertion is used.

Fix a,r,kappa>0 and the transported quadratic q and q^r from DMT.
For `s=(t,z,H)`, set

    V(s)=inf_mu { integral(q+F)(t,a)dmu(a)
         +|A_t(integral a dmu-z)|^2/(2r)
         +(kappa/2)||integral Psi(t,a)dmu-H||^2 },
    K=V-q^r.                                          (S7)

The minimizing probability is unique. Existence follows from quadratic
coercivity and weak compactness. Strict convexity of the penalties
makes its phase mean y and feature mean b unique. If two different
minimizing probabilities remained, their average would be minimizing
with the same b, whereas the separating family identifies a probability
by b. Hence they coincide. Denote the optimizer by `mu(t,z,H)`.

The optimizer depends continuously on `(t,z,H)` in W2 on each
bounded state compact. Here and below H uses the strong Hilbert topology.
For a convergent sequence of states, fixed competitors bound the
minimum values and second moments. Every subsequential weak limit is
admissible; the feature-tail condition turns coordinate convergence
into convergence of the Hilbert feature means. First-moment uniform
integrability gives convergence of y. Lower semicontinuity and the
fixed optimizer as competitor identify the unique limit and the
minimum value. Since F is bounded continuous, its integrals converge.
Subtracting its integral and the convergent penalties from the values
gives convergence of the q integrals. Uniform positive definiteness of
Q_t then gives convergence of second moments and hence W2 convergence.

This also proves continuity of the actual contact graph, rather than
merely Borel selection of an unspecified active representation.

The joint Moreau calculation gives

    0<=Hess_(z,H)V<=diag(Q_t/r,kappa I_E),              (S8)
    grad_z V=Q_t(z-y)/r,
    grad_H V=kappa(H-b).

These are Frechet gradient and quadratic-form bounds in the Hilbert
factor. They follow by applying the usual two-minimizer monotonicity
calculation in the product Hilbert inner product; no finite atom count
is involved.

## S4. Continuous drift and jump maps

Fix R>0 and `lambda_0=lambda/2`. With the smooth compatible row from
S5, define

    b_Psi(t,z,H)=integral [D Psi+L_(k^delta,<R)Psi](t,a)
                                                   dmu(t,z,H)(a),
    d(t,z,H,w)=integral Delta_w Psi(t,a)dmu(t,z,H)(a).   (S9)

The drift is continuous into E. Its integrand is continuous into E:
the finite frozen-row formula S5, paired increment bounds and S6
give continuity and uniformly small coordinate tails. Weak convergence
of mu proves the conclusion. The same argument gives continuity of
d in `(t,z,H)` as a map into `L2(1_(|w|<R)nu;E)`.
For the latter, use pointwise convergence for each fixed nonzero w and

    ||d(t,z,H,w)||<=C min(|w|,1),                      (S10)

with harmless R-dependent changes when R>1. The small-mark squared
bound is integrable because sigma<2.

The maps are globally bounded in the following precise senses:

    ||b_Psi||<=C_R,
    integral_(|w|<R)||d||^2nu<=C_R.                   (S11)

Their coordinate tails satisfy the same estimates with constants
tending to zero as the projection rank tends to infinity. These
bounds follow from the global finite-stage feature assumptions,
not from a uniform compact bound for all native contacts.

## S5. Construction of an actual weak feedback solution

There exists a filtered probability space with a Poisson random measure
N of intensity `lambda_0 1_(|w|<R)nu(dw)dt` and adapted cadlag paths
`(Z,H)` satisfying

    dV_t=integral_(|w|<R) w (N-lambda_0 nu dt),
    dX_t=V_t dt,
    dH_t=b_Psi(t,Z_t,H_t)dt
           +integral_(|w|<R)d(t,Z_(t-),H_(t-),w)
                                      (N-lambda_0 nu dt).     (S12)

The probability at each live state is the actual unique
`mu(t,Z_t,H_t)` from S7. No control-index randomization remains in
the target jump.

Here are the compactness details. On a mesh, freeze the coefficients
in S9 at the left state and time, while using the same Poisson random
measure for the center and target. The E-valued stochastic integrals
exist by S11. The center has the ordinary uniform second-moment
bound for a truncated stable process, and

    E sup_(t<=T)||H_t||^2<=C_T(1+||H_0||^2),            (S13)

uniformly in the mesh, by the drift bound and the martingale isometry
and maximal inequality. More importantly,

    E sup_(t<=T)||(I-P_m)H_t||^2
       <=C_T[||(I-P_m)H_0||^2+omega_m^2],              (S14)

where omega_m tends to zero by S6. Choosing a subsequence of projections
with summably small right sides constructs a deterministic compact
subset of E containing the paths with probability arbitrarily close
to one: bound the norm and require successively smaller coordinate
tails. Thus S13 alone is not being mistaken for Hilbert compactness.

For bounded stopping times and small h the drift and isometry give
the Aldous increment estimate

    E||H_(tau+h)-H_tau||^2<=C(h+h^2),                  (S15)

and the analogous estimate for the center after its usual moment
localization. Compact containment and S15 give tightness of the
cadlag paths. Retain N jointly on every fixed annulus away from zero;
its marginal laws are fixed finite Poisson laws. A diagonal subsequence
therefore retains all shared marked events.

To identify the limit, test the joint paths by a smooth cylindrical
function. Its compensated jump generator has Taylor remainder bounded
by `C(|w|^2+||d||^2)`. On marks bounded away from zero, the continuous
maps S9 pass to the limit. The uniformly integrable small-mark bound
S10 makes the omitted generator at `|w|<rho` tend to zero uniformly
as rho tends to zero. The drift passes by continuity and S11.
This proves the joint martingale problem.

The annular compensated counting martingales and their exponential
versions also pass to the joint filtration, so the retained N has
the same deterministic Poisson intensity relative to that filtration.
The coordinate martingale identities identify the jump of H at its
mark w as the same `d(t,Z_-,H_-,w)`. Their quadratic-variation
identities leave no additional continuous martingale: the omitted
small-mark quadratic variation is at most C rho^(2-sigma).
Consequently the limiting martingale problem is exactly S12.

This argument proves weak existence, not uniqueness. Continuous
coefficients with compact feature tails are sufficient for this
compactness construction; a quantitative inverse for the full moment
map is unnecessary.

## S6. Actual time derivatives and the exact stopped DMT ledger

At every fixed finite stage, V is continuously differentiable in t
on a live state neighborhood whose entire finite-kappa active contact
radius lies in the classical source region. It is Frechet C1,1 in
the joint phase/H variables globally. Under the sufficient globally
classical cutoff hypothesis in S1 the time assertion is global too.
For the local time
statement, apply both fixed-competitor inequalities at nearby times.
Uniqueness and the W2 continuity just proved identify the same limiting
optimizer. The derivatives of q are quadratic and their integrals
converge by W2; the derivatives of F and Psi are bounded continuous
with the declared tails. Thus the two time difference quotients have
the same continuous limit.

Using a freely transported competitor gives, at EVERY such legal state,

    D_z K=integral [D F+<eta,D Psi>]dmu,
    eta=kappa(b-H).                                    (S16)

This is not a Lebesgue-a.e. derivative assigned to a possibly singular
occupation. The H derivative is `grad_H K=-eta`.

For completeness the required jump chain rule needs no trace of a
second derivative. Approximate in finitely many H coordinates and
smooth in the remaining finite variables. Gradients converge, and
S8 bounds all compensated remainders by

    C_(r,kappa,T)(|w|^2+||d||^2).

After localization, dominated convergence gives the chain rule on
S12. The time derivative passes by its actual continuous formula,
including along a singular law. This is the same useful C1,1
small-mark mechanism as GAC, now obtained from a unique Hilbert
optimizer instead of a generic parameter chosen after a prescribed
law.

Every calculation D13--D23 in DMT therefore holds on this actual law
with k replaced explicitly by k^delta. The only source change is

    A -> A+delta,
    a_label -> a_label+delta,
    e -> e+delta.                                     (S17)

In particular, for an honest source/center/height stop, the full
original-cutoff receiving term T_R F, the residual contact gap,
the synchronous reselection gap, and the true post-jump terminal
value are all retained. The label source smoothing error has NO
kappa multiplier: the dynamic feature source cancels before the
source inequality is inserted. DMT's Q_R changes by the declared
delta T term and its label estimate uses S17.

The legal source stop is determined using DMT's finite-kappa contact
radius. The source row is certified on U_0 only while every source
point of the active probability lies there. A jump exit keeps its
actual terminal K, and does not authorize an equation at new illegal
sources. This is not a kappa-uniform all-atom compactness result.

## S7. Restoring a native Borel exterior

S2's continuity is not asserted for arbitrary original Borel receivers.
For the native application, first choose the finite-kappa source
radius and fixed R, then a classical cutoff equal to the original
fields on a buffered region containing those sources and their
bounded R-receivers. HNU gives an explicit uniformly vanishing
full far-receiver error after the native source box is chosen
sufficiently large.

Apply S2--S17 to those continuous cutoff fields. Since every row
remains between lambda and Lambda, the same uniform tail bound
controls the difference for k^delta as well. Restoring the original
receiving F and ell therefore adds that actual tail error to S17
and to the declared source/birth ledger. It does not require
continuity of the missing far exterior.

Without a uniform tail error of this kind, the theorem remains a
continuous-cutoff theorem. In particular, smoothing a row against
continuous cutoff increments does not automatically preserve an
uncontrolled original Borel tail reserve.

## S8. A limited extension relevant to the full-tail relative cost

The existence argument S4--S5 also works for the parent's proposed
relative coercive cost

    q_p(t,a-z)=a_0[(1+|A_t(a-z)|^2)^(p/2)-1],
    0<p<sigma,

with no phase-mean constraint and value

    inf_mu { integral [F(t,a)+q_p(t,a-z)]dmu
                      +(kappa/2)||integral Psi dmu-H||^2 }.    (S18)

Strict convexity of the feature penalty and the separating family
again give a unique optimizer. Coercivity supplies tightness; the
fixed-competitor argument gives continuous optimizer dependence
in the weak topology. The bounded smooth feature generators in
S9 then remain continuous, with the same compact-tail construction.
There is no first-moment conclusion from a p-moment when p<1.

For the FULL-tail experiment in RTM35,
`root_full_tail_relative_moment_penalty.md`,
`ff9d0da5803d6e34fedaf7869aa0b05a3dd0f03b`, make the following
explicit changes to S4--S5. Use the full L_k Psi in the drift. The
center is the fixed full stable kinetic law: compensate its velocity
marks only at |w|<=1, and use ordinary finite-rate marks at |w|>1.
The target compensates ALL of its bounded increments d_mu(w).
This is legitimate since their large-mark first and second integrals
are finite. It is not legitimate to compensate a nonintegrable first
absolute center moment when sigma<=1.

The full target drift remains bounded and continuous, by the paired
small-mark bound and the bounded full tail of Psi. Its jump coefficient
has the full L2(nu;E) bound

    integral ||d_mu(w)||^2 nu(dw)<=C,
    ||d_mu(w)||<=C min(|w|,1).

The coordinate-tail estimates S13--S15 for H therefore remain valid
with no mark cutoff. The FULL center has no second-moment assertion.
Its tightness is immediate from its fixed law; construct it from the
L2 small-jump martingale and the finite-rate large-jump Poisson sum.
On every finite interval its path supremum has a finite p moment
for each p<sigma, by the finite p moment of the large-jump measure
and the small-jump second-moment maximal bound. The spatial integral
is then tight too.

For a bounded smooth cylindrical joint test, the large-mark generator
uses

    phi(z+(0,w),H+d)-phi(z,H)-grad_H phi dot d,

with NO large center linear subtraction. Its tail past |w|>L is at
most C L^(-sigma), uniformly on the stopped source states. The same
bound handles the target's large compensated drift tail. Thus the
annular joint-Poisson identification in S5 passes first at finite L,
then as L tends to infinity. It gives an ACTUAL weak feedback law
for RTM's full center and full target, with the same unique optimizer.
The row is still the explicitly changed k^delta from S5, and every
full receiving source correction remains as in S7.

The quadratic Moreau lower Hessian bound S8 does NOT extend to S18.
Every fixed-mu objective nevertheless has joint upper Hessian bounded
by `diag(C a_0 I,kappa I)`, since q_p has a globally bounded upper
Hessian and the label penalty is quadratic. Their infimum is jointly
semiconcave. Uniqueness yields first derivatives, but not a Lipschitz
gradient. A favorable upper jump/concavity chain rule or a discrete
source passage must therefore be proved separately for the full-tail
relative-cost ledger. The exact C1,1 chain rule S6 is claimed only
for quadratic DMT.

## S9. What this construction does and does not resolve

The actual finite-stage experiment S12 now exists for a phase-smooth,
arbitrarily approximately compatible row. It has one genuine unique
contact probability and one actual shared-jump target; the positive
residual original-source gap and native label budget are retained.

The row is changed openly, and its phase derivatives may deteriorate
with the native fields and delta. Thus one cannot invoke a smooth-row
heat-kernel estimate with unrecorded constants and call it uniform
hypoellipticity. Nor does this note complete the native all-feature,
all-stage limit or prove common spatial occupation of the two colours.
It supplies the concrete actual-law construction that those further
arguments would need.
