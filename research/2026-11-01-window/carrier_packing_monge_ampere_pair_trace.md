# The actual quadratic pair trace is a convex-potential curvature measure

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: exact finite-moment identity and a precise entropy-interface obstruction.
The unrestricted stable Holder problem is not resolved.

## MAP1. Paid scope and the actual potential

Work in one position and one velocity dimension on a finite interval. Let
V be an actual square-integrable martingale, let X'=V, and suppose
E|X_0|+E|V_0|^2 is finite. The bounded-jump change of law in the inherited
`../2026-10-30-second-window/geometry_global_moment_source_reduction.md`,
GMS1--2, pays these hypotheses for the relevant auxiliary law at every
stable order. This is a change of law with an explicit likelihood, not
an assertion of second moments for an unmodified full stable tail.

Write f_t=Law(X_t,V_t), and use the measure-valued moments

    mu_t(dx)=integral f_t(dx,dv),
    J_t(dx)=integral v f_t(dx,dv),
    P_t(dx)=integral v^2 f_t(dx,dv).

The actual martingale and X'=V give, in distributions,

    partial_t mu + partial_x J=0,
    partial_t J + partial_x P=0.                         (MAP1)

Define the finite function

    U(t,x)=E[(x-X_t)_+].                                 (MAP2)

Its distributional Hessian, in coordinates (t,x), is exactly

    D^2 U = [[P,-J],[-J,mu]].                            (MAP3)

Indeed U_xx=mu, and differentiating the pathwise Lipschitz hinge after a
spatial smoothing gives U_t=-integral_{y<x} J_t(dy). The initial spatial
primitive is fixed by (MAP2), so no arbitrary time-dependent affine term
is present. Applying the second equation in (MAP1) gives U_tt=P. One can
justify this calculation first with smooth hinge derivatives, whose
bounded first derivative makes the stochastic martingale term integrable,
and then pass to distributions. The positive matrix in (MAP3) implies
that U has its convex representative; (MAP2) is already continuous and
therefore is that representative.

No graph hypothesis is needed. Under whole monokineticity V=b(t,X), the
Hessian measure becomes

    D^2U = mu [[b^2,-b],[-b,1]],                         (MAP4)

including its singular measure part. This is stronger bookkeeping than
merely det(D^2U)=0 at Lebesgue points, but it does not by itself supply a
chain rule along the actual paths.

## MAP2. Exact positive pair formula and its unique curvature limit

Let eta be a smooth nonnegative compactly supported probability density
on R, and mollify only the spatial variable: U_e=eta_e *_x U. The moments
mu_e,J_e,P_e are likewise spatial convolutions. Under a bounded-jump law
with bounded initial velocity, the needed moment continuity follows from
L2 continuity of V and continuity of X. Thus U_e is C2 in (t,x), with

    det D^2U_e = mu_e P_e-J_e^2 >=0.

For every continuous compactly supported nonnegative base test phi,

    integral phi(t,x) det D^2U_e(t,x) dt dx
      = (1/2) integral dt integral f_t(dy,dv) f_t(dy',dv')
          (v-v')^2 integral phi(t,x)
               eta_e(x-y) eta_e(x-y') dx.               (MAP5)

This is an exact expansion of the determinant. It retains both incoming
particles and the physical time; it is not a frozen-kernel computation.
The inner kernel is concentrated where |y-y'| is of order e. Thus the
critical quadratic pair crossing expression has a canonical, positive
spatially regularized version.

Because U is 1-Lipschitz in x, U_e converges locally uniformly to U. The
Alexandrov weak-continuity theorem now gives

    det D^2U_e dt dx  -->  MA[U]                         (MAP6)

as locally finite measures, along the FULL sequence. Hence MAP5 is an
exact identification of this symmetric critical pair trace with the
Monge--Ampere curvature measure of U.

Primary source checked directly: N. S. Trudinger and X.-J. Wang,
*The Monge-Ampere equation and its geometric applications*, Handbook of
Geometric Analysis I (2008), author's PDF, Section 2.2, equations
(2.2)--(2.3) and Lemma 2.2 (printed pages 10--11):
https://maths-people.anu.edu.au/~wang/publications/MA.pdf .
Only the definition, its smooth determinant formula, and local-uniform
weak continuity are imported here.

MAP6 does not identify every velocity-truncated, one-sided tube sequence
with MA[U]. Those sequences have the separately proved CPT bounds. The
precise canonical measure identified here is the full symmetric pair
formula (MAP5).

## MAP3. A one-dimensional time identity with an exact constant

Let an independent copy be (X',V'), and put

    D=X-X',  W=V-V',  C(t)=E|D_t|.

Then C is convex, and its distributional second derivative is the time
projection of the Monge--Ampere measure with the constant

    pi_t# MA[U] = (1/4) C''.                            (MAP7)

Here this identity is meant on interior time intervals; spatial exhaustion
is justified by the first and second moment bounds. One direct proof is
to let k_e=eta_e*check(eta_e), and choose a smooth convex F_e with
F_e''=k_e and F_e converging locally uniformly to |r|/2 up to an affine
function. The actual product/chain calculation gives

    d^2/dt^2 E F_e(D_t) = E[k_e(D_t) W_t^2]

in distributions, since W is a square-integrable martingale. On the
other hand, integrating MAP5 over x gives one half of its right side.
Passing to the limit gives MAP7. Alternatively, first use compact
spatial cutoffs and then the same nonnegative moment exhaustion.

Here is an explicit uniform spatial tightness argument, supplied in the
independent reconstruction by `/root/direct_route`. Put
M=sup_t E|V_t|, and suppose eta is supported in [-L,L]. For e<=1,
the gradient image of the positive spatial tail x>R lies in

    [-M,M] times [1-p_R,1],
    p_R=P(sup_t |X_t|>R-L).

The negative tail has its second coordinate in [0,p_R]. This follows
directly from the primitive formulas for (U_e)_t and (U_e)_x. The
gradient-image definition of Monge--Ampere measure bounds the combined
tail mass by 4 M p_R, uniformly in e and in the interior time interval.
Since E sup_t|X_t| is finite, p_R tends to zero (in fact it is O(1/R)).
This proves the spatial tightness needed to project MAP6 and completes
the justification of MAP7 without an unproved exchange at infinity.

The marginal C'' may be singular in time. In the actual lower-floor
setting, CPT's bounded-velocity pieces have buffered time-Frostman
bounds. Neither convexity of C nor that Frostman property establishes
absolute continuity of the base curvature measure relative to ordinary
one-particle occupation.

## MAP4. Ordinary clipping creates two explicit compatibility errors

It is not legal to replace v by a bounded smooth psi(v) in MAP3 and keep
the Hessian assertion. Set

    J_psi=integral psi(v) f(dv),
    P_psi=integral v psi(v) f(dv),
    S_psi=integral L_K psi(v) f(dv).

The exact entropy-current equation is

    partial_t J_psi + partial_x P_psi = S_psi.

Consequently the symmetric candidate matrix with entries
(P_psi,-J_psi; -J_psi,mu) has the compatibility defects

    partial_t mu + partial_x J_psi
         =partial_x(J_psi-J),
    partial_t J_psi + partial_x P_psi=S_psi.           (MAP8)

Both are present. Even a truncation for which that matrix remains
positive semidefinite does not make it a Hessian. The GMS likelihood
reduction avoids these errors by producing a genuine bounded-jump
martingale before taking its untruncated first two velocity moments.

More generally, if the actual first-moment equation has a source S,
while the mass equation is unchanged, the potential fixed by MAP2 has

    U_xx=mu, U_tx=-J, U_tt=P-I_x S,                   (MAP9)

where I_x is the primitive from minus infinity. Thus the source correction
is signed and convexity need not survive. Arbitrarily cutting the law to
a carrier has additional mass and momentum boundary fluxes and cannot
be inserted into MAP3.

## MAP5. Even a non-atomic whole graph can have curvature on its occupation

The following explicit FREE kinetic diagnostic rules out an automatic
claim that the curvature in MAP6 is singular relative to occupation on
a monokinetic graph. It has zero velocity noise, so it is not a stable
lower-floor counterexample.

Let m be the standard non-atomic Cantor probability on C subset [0,1].
Let p be a smooth probability density strictly positive on a neighborhood
of [0,2]. Choose with probabilities 1/2 the following two populations:

    population 0: X_0 has density p,   V_t=0;
    population 1: X_0 has law m,       V_t=1.

For 0<t<1, put m_t=(x->x+t)_#m. Then

    mu_t=(1/2)p(x)dx+(1/2)m_t,
    J_t=P_t=(1/2)m_t.                                (MAP10)

All velocities are bounded martingales and all position laws are
non-atomic. The Borel field b(t,x)=1_{C+t}(x) is a WHOLE occupation graph:
the density population gives no mass to C+t and the Cantor population
is carried by it. Every velocity entropy current is exactly conserved,
because each population consists of free straight paths.

With U_p(x)=integral (x-y)_+p(y)dy and
U_m(x)=integral (x-y)_+m(dy), the potential is

    U(t,x)=(1/2)U_p(x)+(1/2)U_m(x-t).

Spatial mollification and the exact determinant show

    MA[U](dt,dx)=(1/4)p(x) dt m_t(dx).                (MAP11)

Indeed the two pure-population determinants vanish, while their cross
term is (1/4)p_e(x)(m_t*eta_e)(x). This converges to (MAP11).
The singular occupation component is mu_s=(1/2)dt m_t, so

    MA[U]=(1/2)p(x) mu_s.                             (MAP12)

It is nonzero and absolutely continuous relative to that component.
The distributional Hessian has the exact rank-one representation MAP4
mu-a.e. Nevertheless its Monge--Ampere measure is not disjoint from mu.

This complements FCS's free Cantor-line example, where a positive crossing
trace is singular relative to ordinary occupation. Thus even actual free
paths, non-atomic position laws, and a whole graph allow both behaviors.
The full stable convex-entropy source must enter any further conclusion.

## MAP6. The exact signed entropy interface still carries a derivative

For the same spatial observation put

    p=mu_e, j=J_e, q=P_e, u=j/p,
    pi=q-j^2/p,       H_e=det D^2U_e=p*pi.

On p>0, the previously reconstructed velocity-entropy balance (VRA/CPE)
contains the signed transport defect

    pi partial_x u
       = H_e [partial_x u / p].                      (MAP13)

The factor in brackets is the derivative of the observed mean velocity
with respect to the observed cumulative mass coordinate. MAP6 controls
the positive measures H_e dt dx, but gives no bound on this factor and
no admissible passage through its product with H_e. For a general convex
eta the additional factor is eta''(u). This is precisely where the stable
positive source would have to be connected to curvature.

In particular MAP6 does NOT justify a formula S_eta=c_eta MA[U], nor
S_eta perpendicular to mu, nor an absolute bound for the entropy defect.
The free example has all S_eta=0 while MA[U] is nonzero. The source-sensitive
remaining assertion would have to control the simultaneous measures

    eta''(u_e) [partial_x u_e/p_e] H_e dt dx

using the actual stable law, while retaining the source carrier and the
physical time. Establishing that control is the same substantive
renormalization/trace gate, now written as an exact convex-geometric
identity rather than an informal rank-one argument.

## MAP7. A signed cumulative-mass reformulation, with its critical-set gate

For 0<m<1 take the partial Legendre transform in the spatial variable,

    H(t,m)=sup_x {m x-U(t,x)}.

If Q(t,m) is the generalized inverse of the spatial distribution, then

    H(t,m)=integral_0^m Q(t,r)dr.                      (MAP14)

This follows directly by maximizing the hinge primitive; an interval
of maximizing x at a gap causes no problem with the value. For each m,
H is concave in t: the function -H is the infimum over x of the jointly
convex function U(t,x)-m x. For each t, H is convex in m. On compact
subintervals of (0,1), the first-moment bound uniformly bounds the
maximizing spatial interval, so the usual envelope calculation is local.
In particular

    H_tt<=0,  H_mm>=0                                 (MAP15)

as distributional measures. If the position laws are non-atomic, then at
almost every mass coordinate the time derivative is the cumulative
momentum

    H_t(t,m)=integral_0^m u(t,r)dr,
    u(t,m)=E[V_t | X_t=Q(t,m)].                       (MAP16)

One may obtain this from U_t=-integral_{y<x}J and the envelope formula;
spatial gaps have at most countably many exceptional mass labels at
fixed t. Thus the cumulative quantile momentum is nonincreasing in
time. This is an actual consequence of the first two moment equations,
not an independent entropy assumption.

For the spatially smoothed law, at positive observed density the
classical partial Legendre calculation is exact:

    H_(e),tt = -pi_e(t,Q_e(t,m)),
    H_(e),tm = u_e(t,Q_e(t,m)),
    H_(e),mm = 1/p_e(t,Q_e(t,m)).                     (MAP17)

Consequently the transport defect, AFTER this smooth mass-coordinate
change, is

    pi_e partial_x u_e dt dx
       = -H_(e),tt partial_m[H_(e),tm] dt dm.         (MAP18)

The sign of H_(e),tt alone does not control the product: the last mass
derivative has no supplied sign or bound. Whole monokineticity also
does not permit declaring H_tt=0 without paying the singular change of
coordinates. In MAP5's smooth/Cantor mixture, the extra curvature is
carried by the part of mass space where the inverse spatial map has
zero ordinary mass derivative. It is exactly the type of critical set
that an unproved rank-coordinate chain rule would overlook.

Finally, the entropy-defect convergence used in CPE is distributional
and need not have uniformly bounded total variation. Therefore one
cannot push that convergence through the varying maps Q_e or F_e merely
because the maps converge. MAP18 is an exact smooth identity and a useful
signed reformulation of the remaining gate, not a proven limiting
mass-coordinate entropy equation.

## MAP8. The same full-tail law is admissible at sigma>1 without second moments

There is a useful extension of the moment hypothesis in MAP1. Suppose
V is a true H^p martingale on the finite horizon for some p>1, meaning
E sup_t|V_t|^p<infinity, and E|X_0|<infinity. A global stable upper row
with 1<sigma<2 and bounded initial phase has this property for every
1<p<sigma. Indeed the smaller compensated marks have bounded L2 bracket,
the larger marks have finite p moment, and the usual martingale maximal
inequalities apply. Evenness and sigma>1 also make the integrable
large-mark mean zero.

The potential U in MAP2 is still finite. Moreover the LOCAL spacetime
second moment P=dt E[V_t^2 delta_(X_t)] is finite on compact sets even
though E V_t^2 is globally infinite. To verify this without guessing a
tail density, let f be a smooth hinge approximation with bounded f',
f''>=0 compactly supported. The actual product formula gives

    V_T f'(x-X_T)-V_0 f'(x-X_0)
       = integral_0^T f'(x-X_t)dV_t
                           -integral_0^T V_t^2 f''(x-X_t)dt.

The stochastic integral is an H^p martingale, since f' is bounded.
The endpoint terms are integrable. The nonnegative final integral is
therefore integrable and its expectation is bounded by
||f'||_infinity(E|V_0|+E|V_T|). Choosing f'' positive on any desired
compact spatial interval proves local finiteness of P.

The identical formula for spatially smoothed hinges now proves
U_tt=P in distributions, while U_tx=-J and U_xx=mu follow as before.
Thus U is convex and MAP3--6 remain valid under this H^p hypothesis.
There is one regularity adjustment to the earlier presentation of MAP2:
spatial smoothing alone need not make U_e C2 in time in this weaker
moment class. Smooth additionally in time inside the strip. For fixed e,
mu_e and J_e are continuous and locally bounded, by continuity of X and
L1 continuity of V, whereas P_e is locally L1 by the product argument.
The temporally smoothed determinant therefore converges in L1_loc to
mu_e P_e-J_e^2. Alexandrov continuity first in the time-smoothing scale
and then in e proves exactly the same spatial pair formula MAP5 and
limit MAP6. This pays that passage without asserting C2 time regularity.
The gradient-image tail argument only needs E sup|X|+sup E|V|<infinity,
which is available here. The analogous product for the independent
pair gives MAP7 as well.

Consequently, for 1<sigma<2 the GLOBAL-tail quantile Holder theorem QHG
and the convex-potential identities can be used on the SAME original
actual law, without first deleting large jumps. This avoids falsely
transferring QHG through the GMS change of law.

Convex velocity entropies with smooth compactly supported second
derivative have at most linear growth, so their mass currents require
only the first velocity moment and their spatial fluxes at most the
local second moment just proved. Their nonnegative stable jump sources
are bounded by a constant depending on the entropy and structural
bounds. Hence the full hinge-source identities are meaningful in this
same-law scope as well. No global third moment or quadratic entropy
identity is asserted. For sigma<=1 this H^p argument is unavailable;
the bounded-jump and global-tail conclusions must remain distinguished.

This extension supplies compatible positive inputs, but does not prove
the critical mass-coordinate chain rule or exclude an arbitrary graph
carrier. In particular the time derivative of a Holder quantile is not
made Holder by this calculation.
