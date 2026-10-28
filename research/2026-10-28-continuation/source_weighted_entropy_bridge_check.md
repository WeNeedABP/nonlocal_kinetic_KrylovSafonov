# Weighted pressureless entropy: checked scope and a mass-coordinate obstruction

Date: 2026-10-28. Author: /root/audit_new.
Status: source check and conditional structural observation. The required
weighted entropy rectifiability or source exclusion is NOT proved.

## WEB1. The precise unresolved implication

ARG gives, under its WHOLE monokinetic law and moment hypotheses,

    partial_t rho + partial_x(rho b)=0,
    partial_t(rho b)+partial_x(rho b^2)=0.

For actual symmetric bounded jumps, every admissible smooth convex eta
also has nonnegative production, with the original annular source as a
strictly positive submeasure. CDO shows that this source annihilates
every sigma-finite-H^1 spacetime set. Thus a theorem placing the weighted
entropy production on such a set would exclude the whole-graph premise.
This is an implication to prove, not a consequence of scalar Burgers
entropy rectifiability.

Time reversal together with velocity sign reversal changes the sign of
the weighted convex-entropy productions and preserves the pressureless
mass and momentum equations. It does not supply an Oleinik estimate,
a sticky-particle representation, or the stronger entropy solution
concept of an auxiliary scalar equation.

## WEB2. Primary sources checked and their actual hypotheses

Marconi, *On the structure of weak solutions to scalar conservation laws
with finite entropy production*, Burgers concentration manuscript:
https://cvgmt.sns.it/media/doc/paper/4648/Concentration-Burgers.pdf
Definition 1.1 and Theorem 1 were inspected. The scalar unknown is a
bounded Burgers solution with finite entropy-production measures. Its
kinetic representation uses hypograph and epigraph occupation. A
weighted monokinetic measure rho delta_b is a different object; ARG
does not give a scalar Burgers equation for b by division through rho.

Li and Warnecke, *On Measure Solutions to the Zero-Pressure Gas Model
and their Uniqueness*, Equadiff 10 (2002), printed pp.215--223:
https://dml.cz/bitstream/handle/10338.dmlcz/700325/Equadiff_10-2001-1_23.pdf
The full primary text was opened. Theorem 2 (p.218) assumes both the
Oleinik one-sided estimate (5) and initial cohesion (7). The monotone
characteristic maps of Lemma 3 and the transported mass/momentum of
Theorem 4 are downstream of those hypotheses. Neither assumption is
established for the time-reversed actual law here.

Carrillo and Galtung, *Equivalence of entropy solutions and gradient
flows for pressureless 1D Euler systems*, Mathematische Annalen 395,
article 93 (2026):
https://link.springer.com/article/10.1007/s00208-026-03522-5
The displayed definitions and statements were checked against the
source_geometry reading. Corollary 5.7 compares the Lagrangian and
auxiliary-scalar entropy solution concepts (Definitions 3.5 and 4.17).
Lemma 5.4 concerns a weak solution of their scalar equation with its
specified flux, not every weak pressureless pair having all weighted
convex-entropy inequalities. Lemma 4.2 is a one-time spatial CDF chain
rule; it does not establish the missing time-dependent mass-coordinate
chain rule for a generic pair.

These are precise nonapplications of checked theorems. The search does
not establish that no suitable theorem exists elsewhere. Bouchut's
1994 and Bouchut--James's 1999 full PDFs were located, but repeated
retrieval attempts failed; no uninspected theorem from them is used.

## WEB3. An additional bounded-velocity structure, with its limitation

The following observation assumes a global finite-mass pressureless
pair with |b|<=B, no boundary flux, continuous CDFs at every time, and
enough continuity that the primitives below are jointly continuous.
These are ADDITIONAL hypotheses, not a legal localization of ARG.
Put

    p(t,x)=integral_(-infinity,x] rho(t,y)dy,
    q(t,x)=-integral_(-infinity,x] rho(t,y)b(t,y)dy.

The pressureless equations imply

    p_x=rho, p_t=q_x=-rho b, q_t=rho b^2.

Consequently (q,p) is the gradient of a convex Airy potential U. At
each time q is constant on any spatial interval on which p is constant,
and |q(t,y)-q(t,x)|<=B|p(t,y)-p(t,x)|. Thus there is a B-Lipschitz
function Q(t,.) on the mass interval such that q(t,x)=Q(t,p(t,x)).

For any a and any two points (s,x_s),(t,x_t) with p(s,x_s)=p(t,x_t)=a,
monotonicity of the gradient of a convex function gives

    (Q(t,a)-Q(s,a))(t-s)>=0.

Hence Q is nondecreasing in time for every fixed mass label. The
quantile path X(t,a) is B-Lipschitz in time by the continuity equation,
and its usual almost-everywhere velocity satisfies

    partial_a Q(t,a)=-b(t,X(t,a))=-partial_t X(t,a)

at the ordinary points where these expressions are defined. This gives
more structure than two arbitrary segregated continuity currents.

It still does not show Q is constant in time. The formal substitution
of q=Q(t,p) into q_t=rho b^2 would require a paid chain rule for the
positive measure partial_t Q. Q can be Lipschitz in its mass variable
and monotone in time while its time derivative has singular slices
whose carriers move with the mass variable. The coordinate-swapped
MSC construction supplies exactly that generic warning: take the
singular-distribution CDF in its spatial variable and the Lipschitz
parameter as the other coordinate. This warning does not assert that
MSC also satisfies the Airy/quantile compatibility displayed above.

Moreover a physical velocity cutoff, path stopping, or restriction to
one measure component changes the equations. Therefore the bounded
velocity observation cannot be substituted directly into the original
whole-law source identity. A useful next result would control the
positive measure partial_t Q using the actual martingale identity, or
prove an entropy-production support theorem while paying these changes
of coordinates and all localization terms.
