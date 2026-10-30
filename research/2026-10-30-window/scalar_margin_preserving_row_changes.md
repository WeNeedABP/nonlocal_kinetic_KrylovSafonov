# Curvature margin preserves the sharp family under small row changes

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: written auxiliary theorem, author checked; independent audit pending.
The unrestricted target and SPO's scalar forward defect remain unresolved.

Sources read in full: TSC (`../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md`,
blob `1e1aabb824239c92006303a1ae982093520012d7`), SPO, FAS, MRP, SMT and OLU.
This note uses their actual-law/classical interfaces but proves the row-change
estimate directly. Its constants do not contain a finite-annulus likelihood
constant. It does not claim that arbitrary changes can be iterated for free.

## MPR1. Exact finite-annulus perturbation theorem

Fix a sharp field U_alpha and an actual tagged kinetic law Q. Write
e_I=1-2I, Y=I+e_I U_alpha(t,Z_t), and nu(dw)=|w|^(-d-sigma)dw.
Suppose the actual predictable even row k is between fixed positive bounds,
the field has its deterministic MRP growth/range/modulus bounds and the
prescribed initial law, and

    Y=Y_0+N-A,
    A continuous predictable increasing,
    dA >= (a/2) int |D_w U_alpha(t,Z_t)| nu(dw) dt,
    E|Y_0| <= C alpha.                                      (MPR1.1)

Here a>0 is fixed and D_w is the centered velocity second difference.
The range envelope and stable maximal moment imply under ANY actual law
with the specified fixed upper stable bound and initial moment that

    ||sup_(t<=T) dist(Y_t,[0,1])||_2 <= C alpha.             (MPR1.2)

Let r_t(w) be a predictable even perturbation supported on a finite even
annulus, with |r_t(w)|<=theta a and 0<=theta<1. Assume k+r remains between
fixed positive stable bounds. Its finite-annulus stochastic exponential
gives an equivalent law P with actual row k+r and the same initial tagged
law, by the usual bounded positive finite-rate likelihood proof.

The likelihood product rule gives under P

    Y=Y_0+N^P-B,
    B=A-J,
    dJ=(e_I/2) int D_w U_alpha r_t(w) nu(dw)dt.             (MPR1.3)

The finite-annulus field drift identity is ordinary; the original possible
continuous martingale part has zero cross variation with the pure-jump
likelihood. The original pathwise curvature domination survives finite
equivalence. Therefore, as measures on time,

    |dJ| <= theta dA,
    (1-theta)dA <= dB <= (1+theta)dA.                     (MPR1.4)

In particular B is increasing and continuous, and Y is a supermartingale
after localization and the range/moment integrability step below. Taking
expectations at bounded localizations and using Y>=-O_* gives

    E_P B_T <= C alpha,
    E_P A_T <= C alpha/(1-theta),
    E_P int_0^T int |D_w U_alpha|nu(dw)dt
                          <= C alpha/[a(1-theta)].        (MPR1.5)

No estimate of E_Q[Z A] by Holder's inequality is used. The paid negative
drift itself supplies the new-law bound. Constants are independent of the
annulus, its total jump rate, and its likelihood L2 norm.

For completeness, integration by parts for B Y gives at bounded
localizations

    E_P B_T^2/2
       = E_P int Y_t dB_t - E_P[Y_T B_T]
       <= E_P B_T + 2 E_P[B_T O_*].                     (MPR1.6)

Equation (MPR1.2) and a quadratic inequality give E_P B_T^2<=C alpha;
Fatou removes the localization. Consequently

    E_P A_T^2 <= C alpha/(1-theta)^2.                    (MPR1.7)

The corrected field U_alpha+e_I B is a true square-integrable martingale.
Indeed its stopped local martingale is dominated in L2 by the polynomial
field envelope plus B_T; then conditional expectation passes through
localization. This also justifies the preceding true expectation identities.

The same SMT Tanaka calculation, now with B in place of A, gives for the
unchanged clipped field F=clip_[0,1] U_alpha

    sup_t E_P|F(t,Z_t)-I| <= C alpha,
    E_P TV(source of F) <= C alpha,
    E_P int Gamma_(k+r) F(t,Z_t)dt <= C alpha.           (MPR1.8)

The constants in these three bounds do not lose (1-theta)^(-1), provided
the new structural bounds remain fixed. They use E_P B_T, not E_P A_T.
The independent sharp modulus, initial anchors and moment bounds are
unchanged. Thus the OLU fixed-observation-scale classifier is available
directly under P with structural constants independent of the annulus.

At theta=1 the same argument still preserves supermartingality and
(MPR1.8), provided a strictly positive lower row bound is separately
retained. What is lost is control of A and the full curvature through B.
This endpoint distinction matters for repeated perturbations.

## MPR2. Exhaustion and the precise coefficient information retained

For an exhausting sequence of finite annuli, keep alpha fixed. The
uniform bounds (MPR1.8) and the unchanged deterministic sharp field permit
the same path/control compactness passage as MRP4/TSC3. For every fixed
annulus, the continuous field's curvature clock passes; the limiting
compensator dominates (a(1-theta)/2) times the full absolute curvature.
Thus a full-mark limit law retains the sharp O(alpha) source/deficit,
the two anchors, and, when theta<1, a positive curvature margin.

This is an EXISTENCE statement for an actual limit law. An arbitrary
measurable state/path formula for r need not survive weak convergence
pointwise. To retain a special coefficient formula, carry its control
variables and prove closure of that formula. In particular, if on the
changing annulus

    r = eta(c-k),       c fixed, 0<=eta<=1,

then the limit actual row has the exact form

    k_new = (1-eta) k_old_bar + eta c,                  (MPR2.1)

where k_old_bar is the predictable barycenter of the retained old-row
control and remains in its old interval. The formula is affine in the
control, so it passes weak-star limits. This does not assert that the
limit old-row process has Q's original distribution.

If the old row is in [m-b,m+b] and c=m, admissibility of the estimate is
eta b<=theta a. The new row interval has half-width (1-eta)b and the
retained curvature margin is at least a-eta b.

## MPR3. Why this does not yet scalarize an arbitrary contrast

The previous paragraph gives an exact accounting identity for this
particular interval-based method:

    new half-width - new margin
       = old half-width - old margin.                 (MPR3.1)

One can shrink the interval by using its curvature margin, but the
known margin is consumed at the same rate. This is a limitation of
these estimates, not a theorem forbidding another scalarization proof.

For the original interval [lambda,Lambda], write

    m=(lambda+Lambda)/2,       b=(Lambda-lambda)/2.

TSC's sign change of size a>0 produces interval [m-(b+a),m+(b+a)]
and curvature margin a (with a<lambda to keep the lower row positive).
Uniform convex motion back toward m can spend at most a of half-width.
At complete expenditure it recovers half-width b, rather than zero.
For TSC's actual a=lambda/2, the available mixing fraction is at most
lambda/Lambda, and its endpoint returns exactly [lambda,Lambda].

Adding another sign control increases the known half-width and margin
by the same amount, so alternating these two operations does not defeat
this accounting. A claim of repeated rate-independent scalarization
must provide additional signed geometry or a stronger margin estimate.

The new result repairs a genuine overestimate in the SMALL-ROW-CHANGE
regime: FAS2's square-root-alpha likelihood transfer is unnecessary
there. It does not settle FAS for a large arbitrary scalarization or
SPO's tagged scalar forward defect.

## MPR4. Next executable mathematical question

Can the exact common sharp field force a signed bound sharper than the
uniform estimate |int D_w U r nu|<=||r||_infinity int|D_w U|nu?
For scalarizing toward m, the term to improve is

    (e_I/2) int (m-k_t(w)) D_w U_alpha nu(dw).

Any improvement sufficient to make interval width decrease faster than
curvature margin would go beyond the bookkeeping obstruction above.
Neither small absolute curvature nor the two-sided field range alone
has yet supplied such an improvement on this same actual law.
