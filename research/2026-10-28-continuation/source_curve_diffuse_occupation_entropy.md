# Actual occupation and positive entropy source are diffuse with respect to curve length

Date: 2026-10-28. Author: /root/source_geometry.
Status: complete auxiliary source-geometric theorem; audit requested.
The final entropy-rectifiability bridge is explicitly unproved.

## CDO1. Exact occupation statement

Let (X,V) be a conservative actual kinetic law in dimension one on a
finite time interval, with X'=V, cadlag V, and the predictable
increment-even stable compensator and zero-truncation-drift hypotheses
of MFC1. Write

    mu(B)=E integral 1_B(t,X_t) dt.

For every Borel spacetime set E with sigma-finite one-dimensional
Hausdorff measure,

    mu(E)=0.                                             (CDO1.1)

In particular mu gives zero mass to every countably rectifiable set,
every countable union of deterministic AC graphs, and every finite-
length Borel set, whether rectifiable or not. This does not imply
ordinary spacetime absolute continuity: a spacetime-null set can fail
to have sigma-finite H^1 measure.

Only the actual source's exclusion of residence on one past-known
AC graph is required. The result uses no spatial density, spatial
regularity of the coefficient, Markov property, or velocity moment.

## CDO2. No residence on one deterministic AC graph

Fix an AC function g on a compact interval [s,t]. MFC1 gives

    P(V_r=g'(r))=0 for almost every deterministic r>s.

Here g' is any finite measurable derivative version. Fubini gives
V_r!=g'(r) for almost every r along almost every actual path.
For AC real functions, their derivatives agree almost everywhere on
their equality set: apply the elementary fact that an AC function
has derivative zero almost everywhere on each of its level sets to
X-g. Therefore

    integral_s^t 1_{X_r=g(r)} dr=0, almost surely.          (CDO2.1)

Equivalently, MFC2's pathwise AC time-erased occupation of X-g gives
zero mass to the level zero. In this use, no exceptional-level trace
is being inferred from an almost-every-level density formula: absolute
continuity of the entire pushforward measure already implies that
every singleton has measure zero.

MFC1 ultimately uses the audited CHX conditional velocity escape and
upward convergence, not a terminal velocity density. The times s,t
are arbitrary deterministic endpoints. A countable interval cover
removes endpoint conventions.

## CDO3. Exhausting a finite-length set by countably many path images

Here is the purely measure-theoretic extraction needed to pass from
one fixed graph to an arbitrary finite-length set. No rectifiability
decomposition theorem or measurable selection theorem is needed.

Work on one compact interval J. Let Gamma be the family of all graph
images

    G_omega={(r,X_r(omega)):r in J}

from a full-probability set of actual paths. Each graph is compact and
Lipschitz: each cadlag velocity path is bounded on J. Let E be Borel
with H^1(E)<infinity, and let lambda_E be H^1 restricted to E.
Take

    alpha=sup lambda_E(union_j G_j),

where the supremum ranges over countable subfamilies of Gamma. By
choosing countable subfamilies with masses tending to alpha and taking
their countable union, obtain C=union_j G_j with lambda_E(C)=alpha.
For EVERY G in Gamma, maximality implies

    H^1((E minus C) intersect G)=0.                       (CDO3.1)

Indeed otherwise C union G would have larger lambda_E mass.

The time projection of a spacetime graph is one-to-one and 1-Lipschitz.
Consequently, for any Borel A,

    Leb{r in J:(r,X_r(omega)) in A}
        <= H^1(A intersect G_omega).                     (CDO3.2)

Applying this to A=E minus C and using (CDO3.1) gives
mu(E minus C)=0. Each fixed graph G_j is the graph of one deterministic
AC function after its path has been selected. Thus (CDO2.1), applied
under the original law to that now-fixed function, gives mu(G_j)=0.
Countable subadditivity gives mu(C)=0 and hence mu(E)=0.

For sigma-finite H^1 sets, cover E by countably many Borel sets of
finite H^1 measure and apply the preceding argument on each compact
time interval. This proves (CDO1.1). The graph selections in the
maximality argument are deterministic choices from a family; no law
is conditioned on the selected sample paths.

## CDO4. The positive finite-annulus entropy source inherits this diffuseness

Fix an annulus A={a<|w|<b}, with 0<a<b<infinity. Define the positive
velocity-resolved jump-segment measure S_A by

    integral F dS_A
      =E integral dt integral_A K_t(w) w^2
                      integral_0^1 (1-theta)
                        F(t,X_t,V_(t-)+theta w) dtheta dw.

This is finite on a finite time interval, for all 0<sigma<2, without
assuming any velocity moment. Its spacetime projection q_A satisfies

    c_A mu <= q_A <= C_A mu,
    c_A=(lambda/2) integral_A |w|^(1-sigma)dw>0,
    C_A=(Lambda/2) integral_A |w|^(1-sigma)dw<infinity.      (CDO4.1)

The use of V_(t-) rather than V_t has no effect on dt integrals. Formula
(CDO4.1) follows by integrating theta and then using the actual stable
bounds pathwise. It does not restrict a PDE to a singular component.
Therefore q_A also annihilates every sigma-finite H^1 spacetime set.
By actual tagged/full spatial support, q_A has positive mass in every
nonempty interior open spacetime box.

For any admissible smooth convex velocity entropy eta, its annular
Taylor remainder is precisely integral eta''(u) S_A(dt,dx,du).
In the bounded-jump, finite-energy setting of VRA/ARG, the full
positive jump-segment source is finite; here choose the annulus A
strictly inside the retained positive jump-radius range. It contains S_A as a positive
submeasure. Its quadratic entropy production is therefore not
concentrated on a sigma-finite H^1 set. More generally, any proposed
rectifiable carrier for that full positive source would also carry
S_A and contradict (CDO4.1).

## CDO5. The exact conditional closure after ARG

Suppose a whole monokinetic actual law, in the finite-moment bounded-
jump setting, gives the pressureless currents

    partial_t rho + partial_x(rho b)=0,
    partial_t(rho b)+partial_x(rho b^2)=0,

and the positive all-convex source identities from VRA/ARG. If one
could prove that their quadratic entropy production is concentrated
on a countable union of finite-length sets, CDO4 would contradict the
nonzero annular stable source. Spatial L1 would not be needed for this
last contradiction. This is a conditional implication, not a proof
of the missing rectifiability assertion.

The relevant primary result is Elio Marconi, *The rectifiability of the
entropy defect measure for Burgers equation*, Theorem 1, checked in
the author's manuscript:
https://cvgmt.sns.it/media/doc/paper/4648/Concentration-Burgers.pdf .
It establishes concentration on countably many Lipschitz graphs for
bounded scalar Burgers solutions with finite entropy productions.
It does NOT establish that statement for the rho-weighted pressureless
system above. Its kinetic hypograph and epigraph representations have
Lebesgue phase marginals; VRA instead has a weighted monokinetic graph.
No conversion between these two structures is proved here.

Thus the concrete source-sensitive obligation is to establish an
appropriate rectifiability/singular-support theorem for the weighted
pressureless entropy defect, or a weaker theorem placing a positive
annular part on sigma-finite H^1. A generic scalar Burgers citation,
unpaid mass-coordinate chain rule, or time reversal of entropy signs
does not supply this obligation.

## CDO6. Scope and checks against the actual countermodels

HPS has purely singular full phase occupation but locally bounded
spatial density; it is consistent with CDO1. KES has a singular spatial
endpoint at one time, which is irrelevant to mu because dt discards
that time. Neither model has an all-time spatial tag.

The finite-activity no-jump component in TCT does NOT satisfy the
source nonresidence premise: its ballistic path is known initially,
and the probability of remaining on that line over an interval is
positive. The persistent infinite-activity stable source is essential
to CDO2 for arbitrary initially known frames.

In higher spatial dimension the same extraction proves the analogous
H^1-diffuseness once one fixed velocity projection has MFC1's target
avoidance property. The full d-dimensional stable bounds provide this
by projection onto any unit vector. No higher-dimensional entropy-
rectifiability conclusion is asserted.
