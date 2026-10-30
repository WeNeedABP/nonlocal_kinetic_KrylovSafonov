# A global value retaining raw curvature, source and jump energy

Date: 2026-10-30. Author: `/root/matrix_source_trace`, developing the
global-curvature proposal from `/root`.
Status: proved auxiliary variational construction and finite dual on an
ENRICHED actual decomposition class, subject to independent audit. This
corrects the earlier unsupported classical-profile premise: inherited
U_alpha is continuous, and no arbitrary-law Ito formula for it is used.
No scalar-forward closure is claimed.

Dependencies:

- TRC, `geometry_tagged_raw_curvature_and_scalar_corrector.md`, blob
  `afc999334f3c6f3c8ddb0922259e0e5ea9697632`.
- GVR, `geometry_global_receiver_value_and_scalar_duality.md`, blob
  `47a4b69e4e73565da690647cb5b64b4820355a8b`. Its full-actual-law
  input correction is awaiting the audit refresh; the finite convex
  and receiver algebra is unchanged.
- NCF/OLU and their precise sharp-family, original equation, phase
  moment, overshoot, actual-law compactness and classifier inputs,
  as recorded and checked in TRC/GVR.

This strengthens the budgets in GVR's global receiver value, on a
potentially SMALLER law class. The optimizing laws retain full RAW
original-field curvature and source/energy budgets because their
actual field decomposition is explicitly included and charged. It
is not shown that every stable-comparable actual law has this extra
decomposition. There is no omitted-generator term or unsupported
pointwise profile equation.

## GCV1. An extended nonnegative linear cost on full actual laws

Fix T and alpha. Let C_alpha be the class of existing ENRICHED actual
tagged kinetic laws with the prescribed initial joint law, X'=V,
zero symmetric velocity drift, no continuous velocity covariance,
and even predictable multiplier q in

    [lambda/2,Lambda+lambda/2]

on all nonzero marks. In addition retain processes M and S satisfying

    U_alpha(t,Z_t)=U_alpha(0,Z0)+M_t+S_t,

where M is a true square-integrable martingale with M_0=0, and S is
continuous predictable finite variation with S_0=0, in the retained
filtration containing the initial tag. M MAY HAVE A CONTINUOUS PART.
Retain a canonical relaxed control if needed. The class permits
history and tag dependence. It is nonempty by
TRC's full-law tagged-row construction, obtained by finite-annulus
changes from the MRP actual martingale law and then exact continuous-row
passage. Existence of this decomposition on an arbitrary actual law
or for an arbitrary candidate Borel row is NOT assumed.

The class is convex by initial randomization, retaining that initial
coin and the component decomposition in the filtration. Martingale
identities, the continuous predictable source property, and the row
bounds survive this mixture, with the same fixed initial tagged phase
law. Fixed finite-channel marks may be adjoined if desired.

For the ORIGINAL U_alpha define the nonnegative extended path
functional

    K_alpha=integral_0^T integral |D_w U_alpha(t,Z_t)|nu(dw)dt,
    V_alpha^S=TV(S;[0,T]),
    C_alpha(P)=E_P[K_alpha+K_alpha^2+V_alpha^S+(V_alpha^S)^2]. (GCV1)

The reuse of C_alpha for the law class and C_alpha(P) for the cost
is distinguished by the argument; the cost may be +infinity. It is
AFFINE in the ENRICHED law P: the powers are taken before expectation,
and all are fixed measurable functionals of the retained paths.
No convexity of a coefficient map is being presumed.

TRC2 and its compensator second-moment estimate supply a baseline
actual law P_alpha^b with

    C_alpha(P_alpha^b)<=C_T alpha.                      (GCV2)

The source terms are essential: raw curvature alone has not been
shown to imply a semimartingale decomposition of a continuous U_alpha
on an arbitrary law. E V^S pays stopping deficits; E(V^S)^2 also pays
unclipped martingale energy and a maximal L2 bound. The raw-curvature
terms are retained as an additional genuine budget for later use.

## GCV2. Uniform global optimization for every bounded path payoff

For any bounded measurable canonical payoff F_alpha, |F_alpha|<=M,
define the genuine value

    W_alpha(F)=inf_(P in C_alpha)
                       [C_alpha(P)+alpha E_P F_alpha].  (GCV3)

The infimum is finite, bounded below by -alpha M, and has a finite
competitor by GCV2. Choose an ACTUAL alpha^2-approximate minimizer;
no attainment or weak continuity of F_alpha is needed. The comparison
with P_alpha^b gives

    C_alpha(P_alpha^F)<=(C_T+2M)alpha+alpha^2.             (GCV4)

The payoff may depend on alpha and have arbitrary spatial/path
complexity. The bound depends only on its supremum M. Laws with
infinite cost never need to be chosen. This is a global optimization
statement, distinct from the local PMC/TRC row selectors.

## GCV3. Every low-cost actual law has the original source bounds

Let P in the ENRICHED class have C_alpha(P)<=C_* alpha. By its
defining ACTUAL decomposition,

    U_alpha(t,Z_t)=U_alpha(0,Z0)+M_t+S_t,
    S is continuous predictable BV and M is a true L2 martingale.
                                                               (GCV5)

The cost directly gives

    E TV(S)+E TV(S)^2<=C_* alpha.                        (GCV6)

There is NO assertion that S has a time density, is bounded pathwise
by a multiple of K_alpha, or equals an arbitrary-row generator applied
to U_alpha. Those statements would require an additional theorem.

The stable upper bound and deterministic ancient range give the new
law's own maximal overshoot bound

    E O_T^2<=C_T alpha^2,
    O_T=sup_(t<=T)dist(U_alpha(t,Z_t),[0,1]).

Let I be retained in the initial sigma field. For every stopping time
theta<=T, optional sampling in GCV5 and |clip U-U|<=O_T give

    E|clip U_alpha(theta,Z_theta)-I|
      <=E|U_alpha(0,Z0)-I|+E TV(S)+E O_T
      <=C_(T,C_*) alpha.                               (GCV7)

Optional sampling is valid because the enriched law already supplies
a true square-integrable martingale in the filtration retaining I.
Equivalently, if a candidate is initially supplied only with a local
martingale decomposition, the range envelope and finite source L2
cost promote it: U and S are uniformly L2 controlled, so their
difference is of class D and square-integrable. This is a verification
of an EXISTING decomposition, not a construction on arbitrary laws.

The enriched class has a useful concrete stability property. Start
with a finite-cost member and change its even row only on a finite
annulus by a positive Girsanov density Z bounded above by B. The
initial joint law is retained when the density has conditional mean
one given the initial sigma field. Such bounded likelihood changes
can be obtained by stopping the finite-annulus likelihood at fixed
upper/lower barriers; the one-jump ratio is structurally bounded.
If q_old and q_new are the actual old/new rows, the retained field
decomposition transforms to the continuous source

    S_new=S+(1/2)integral_0^. integral_E
                               (q_new-q_old)D_w U_alpha nu(dw)dt.

This finite-annulus Girsanov identity is valid for the actual field
semimartingale, including its possible continuous martingale part.
It gives TV(S_new)<=TV(S)+C_str K_alpha. Hence the new enriched
cost is at most C_str B times the old cost. The range/source L2
bounds promote its new martingale as above. Thus the class is stable
under these explicit actual finite-annulus perturbations, though
it is not identified with all stable-comparable physical laws.

## GCV4. Original unclipped jump energy and maximal tag proximity

For B=clip_[0,1]U, binary I and any real u,

    |u-I|^2<=2|clip u-I|+2 dist(u,[0,1])^2.

Thus GCV7 and the overshoot bound imply

    E|U_alpha(T,Z_T)-I|^2+E|U_alpha(0,Z0)-I|^2<=C alpha.

Since M_T=U_T-U_0-S_T, GCV6 gives E|M_T|^2<=C alpha. The
continuous source S has no jumps. Continuity of U_alpha implies
that its actual jumps occur only at physical velocity jumps and
are the corresponding field increments. Its martingale MAY HAVE
a continuous part even though V has none. Therefore the correct
energy relation is the inequality

    E integral_0^T integral
         |U_alpha(t,X_t,V_t+w)-U_alpha(t,X_t,V_t)|^2
                                      q_t(w)nu(dw)dt
        <=E[M]_T=E|M_T|^2<=C_(T,C_*) alpha.              (GCV8)

In particular the same bound holds for clipped jump energy, since
clipping is 1-Lipschitz. Doob's L2 inequality and GCV6 also give

    E sup_(t<=T)|U_alpha(t,Z_t)-I|^2<=C_(T,C_*) alpha.    (GCV9)

Thus the global optimizing family retains the raw curvature,
absolute source in L1 and L2, original unclipped jump energy, and
all-stopping clipped deficit. These are proved directly from its
own low cost, not transported from the baseline by a likelihood.

## GCV5. Original-field receiver budgets and the actual limiting label

Adjoin OLU's fixed globally positive finite channel J. For its jth
arrival time tau_j, GCV7 at tau_j wedge T bounds the nonnegative
receiving deficit on tau_j<=T by C alpha. Summing j=1,...,L and
compensating gives

    E integral_0^T 1_(N_(t-)<L) integral J(w)
        |clip U_alpha(t,X_t,V_t+w)-I|dw dt<=C L alpha.    (GCV10)

The physical process is not stopped after the Lth recorded jump.
OLU2's original sharp spatial modulus, velocity moment and count
tail therefore yield the original logarithmic risk rate

    R_alpha(exp(-s))<=C[ell(s)/s]^theta0,
    s>=S, alpha s<=1+sigma,
    theta0=beta/(d+sigma+beta)>0.                        (GCV11)

Unlike GVR's receiver-only cost, there is no extra square on ell(s).
All constants are uniform over bounded alpha-dependent payoff families
with one fixed M in GCV4. Retain the actual controls and tags and
apply OLU's full-law compactness and fixed-positive-noise density
passage. A subsequential actual limiting law has

    I=chi(t,X_t) for dt times P-almost every point,

with the prescribed nontrivial initial tags. One-time tagged forward
marginals then share the uncolored state-averaged row. The nonlinear
prelimit optimizing policy and the source field need not have limits.
No common Markov semigroup is asserted.

## GCV6. Finite scalar duality still has one missing coercivity step

Use normalized bounded TAGGED scalar-forward payoffs from GVR5,
now with the full scalar generator. Thus |F_j|<=1 and

    R_j(P)=E_P F_j
      =E_P 1_(I=i_j) integral_0^T(L_q-L_m)phi_j dt / B_j.

For c in R^n put

    V_alpha(c)=inf_(P in C_alpha)
                              [C_alpha(P)+alpha c.R(P)].

Although the cost is extended and its unrestricted image need not
be bounded, finite duality on ||c||_1<=M remains exact. Indeed for
this ball a baseline competitor has objective at most (C_T+M)alpha.
Every law with C_alpha(P)>(C_T+2M+1)alpha has objective strictly
larger than that competitor. All these infima may therefore be
restricted to the convex low-cost class below that threshold. Its
finite-dimensional cost/residual image has compact convex closure.
The same finite minimax argument as GVR6 gives

    sup_(||c||_1<=M) V_alpha(c)
       =inf_(P in C_alpha)
                     [C_alpha(P)+alpha M||R(P)||_infinity]. (GCV12)

The restriction also leaves the right-hand infimum unchanged. This
argument neither asserts compactness of the full fixed-alpha law
class nor turns an unattained closure point into an exact law.
Actual approximants suffice.

If a maximizing c in this fixed ball is interior, the minimizing
residual face in that compact convex closure contains zero. Its
cost is at most (C_T+M)alpha, and actual laws approaching that point
can be selected with residual at most alpha^2 and cost at most
(C_T+M)alpha+alpha^2. GCV3--5 then apply. This is a precise
conditional finite-probe scalarization lemma.

Interiority is not established. A bounded-amplitude global optimizer
can still maximize the dual on its boundary with nonzero residual.
The scalar stable actual law exists and has residual zero as a
physical law, but it is not asserted to belong to this enriched
class: the continuous profile's required decomposition on it is
unproved. Even membership would not assert finite RAW curvature and
source cost. Allowing +infinity cost does not supply a cheap scalar law.
Even if an O(1) scalar cost were known, GVR's exact segment diagnostic
shows that it need not bound the required multiplier independently
of alpha.

## Remaining concrete action

Investigate the attainable cost/residual geometry of GCV12, using the
new fact that ALL bounded-payoff global optimizers have raw source,
curvature and jump energy O(alpha), not merely receiver readability.
An interior maximizing multiplier, a uniformly controlled exact
penalty, or a separation argument exploiting these additional raw
budgets would close a finite tagged test family. The present note
supplies the genuine global variational class and all those budgets;
it does not assume the remaining residual geometry.

## Dated addendum: the fixed finite-family coercivity step is paid (2026-10-30)

FPS, `geometry_finite_probe_scalarization_from_annular_stability.md`,
blob `babe5ce19f7d6d57fba5f5a0855d46aa5cdcaa43`, now proves the
missing residual geometry for every FIXED finite tagged smooth probe
family. Its independent audit is
`bridge_audit_finite_probe_scalarization.md`, blob
`8046848cfbdd874d667379daddd27be14e77b62d`.

The proof uses precisely this enriched class's bounded finite-annulus
likelihood stability. Scalar fixed-annulus perturbations have a
uniform positive Gram matrix on independent probe directions. Their
residual vertices are approximated by bounded-likelihood changes from
the TRC baseline at O(alpha) enriched cost. Finite mixing yields exact
zero residual, and a fixed-radius residual ball at that cost gives
V_alpha(c)<=alpha(C_family-r_family|c|). A global dual maximizer is
therefore bounded independently of alpha for this fixed family.

The earlier 'interiority is not established' paragraph describes the
global-value argument by itself; FPS supplies its additional missing
construction. No uniformity over increasingly fine/countable families
has been obtained. Its likelihood barriers and cost bounds can grow
rapidly, so scalar weak limits can still lose the bit. CBF identifies
the exact bounded measurable occupation payoff whose matching-law
control would be sufficient; neither that control nor the complete
authoritative Holder theorem is asserted.
