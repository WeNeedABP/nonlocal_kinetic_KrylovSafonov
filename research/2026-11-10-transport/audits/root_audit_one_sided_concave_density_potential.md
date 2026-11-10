# Independent audit: one-sided logarithmic binary power potential

Date: 2026-11-10 UTC. Auditor: /root.
Source: notes/one_sided_density_reference_concave_power_potential.md,
version 2, exact blob 2429ceb94d046220dae172e51c0ea92b53479684.
Verdict: **NO_GAP_FOUND in the exact algebraic and native-face scope.**

The full source was read and the entropy, Hessian, finite-jump and
variation identities were independently reconstructed. The result
does not pay a heterogeneous physical current or a native source
merely by having a good fine face.

## 1. One-sided bound and finite mass

Write P=P_0+P_1, u=P_1/P, U=u(1-u), H=U^p, W=PH,
0<p<1, and suppose Q>=cP with int Q=int P=M.
Since U<=1/4,
\[
4^{1-p}R\le E_p=\int PH\le M^{1-p}R^p\le4^{-p}M.
\]
For E_p>0 the exact entropy decomposition is
\[
F_p/E_p
 =\log(E_p/M)+D(W/E_p\Vert Q/M)
       -\int(W/E_p)\log H.
\]
The lower bound log H<=-p log4 and nonnegative relative entropy
give F_p>=E_p log(4^p E_p/M). The upper bound is pointwise
log(P/Q)<=log(1/c)=L.

These formulas are well defined: W/Q is bounded above by
4^{-p}/c, and -H log H is bounded on [0,1]. Thus no unspecified
ambient density entropy or upper bound on P is needed.
The estimates extend to zero E_p and to zero colors by truncation.

For Phi=PH[1-gamma log(P/Q)], the displayed upper and lower
functional bounds follow immediately. Its native upper face
is of order E_p[1+log(M/E_p)], and consequently of order
z^{-p}(1+log z) under the CBF averaged risk bound. Treating
birth/horizon coordinates as observed coordinates avoids
division by small fibers. The fixed positive coarse Brier
face gives a positive potential face.

## 2. Hessian and concavity

Along a linear raw-density direction set
a=delta P/P, b=(delta P_1-u delta P)/P and
d=delta P/P-delta Q/Q. Direct differentiation gives
u'=b, u''=-2ab and
\[
(PH)''=PH''b^2,\qquad
[\log(P/Q)]'=d,\quad
[\log(P/Q)]''=-2ad+d^2.
\]
The terms involving a cancel in the product, yielding exactly
\[
D^2[PH\log(P/Q)]
 =P[H''\log(P/Q)b^2+H d^2+2H'bd].
\]
For H=U^p,
\[
H(-H'')/(H')^2
 =(1-p)/p+2U/[p(1-2u)^2]\ge(1-p)/p
\]
away from H'=0. At u=1/2 the mixed term vanishes.
Completing the square therefore proves ODP11 with
kappa_0=1-gamma L-gamma p/(1-p)>0 under ODP10.

The cone Q>=c(P_0+P_1) is convex. Homogeneity and joint concavity
follow on its interior and extend continuously to its boundary.
At P tending to zero, the potentially negative logarithm causes
no continuity problem: P log(Q/P) is bounded by a constant times
Q on bounded triples, and tends to zero when both masses vanish;
for Q fixed positive, P log(1/P) also tends to zero.
Pure-color extension uses U^p tending to zero.

For p=1, the decisive ratio tends to zero at a pure color.
The source correctly does not assert the same fixed-gamma
joint concavity for the Brier entropy.

## 3. Full jumps, actual heterogeneous rows and reference variation

Taylor's integral remainder around Y' gives
\[
\nabla\Phi(Y')\cdot Y-\Phi(Y)
 =\int_0^1(1-s)(Y-Y')^T[-D^2\Phi(Y'+s(Y-Y'))](Y-Y')ds.
\]
Euler's identity supplies the displayed form on the left.
Thus the full-jump defect is nonnegative, not merely its
infinitesimal quadratic approximation.

For a common incoming Markov row, changing variables from a
receiver to its sender gives forward production
int a Y dot[grad Phi(Y')-grad Phi(Y)], which equals int a D_Phi.
This verifies its sign even for a base-dependent common row,
on the finite-cutoff and legitimate-density scope stated.
A common positive mass-preserving kernel gives the same sign
by concavity and homogeneity.

For distinct sender components N_j=a_jY_j, subtracting a_*Y
leaves precisely ODP15. Concavity does not sign the remainder:
Euler cancellation applies to a vector proportional to Y,
not to independently weighted entries. The source explicitly
retains this issue even when all observed rows originated
from one common hidden physical row.

The first derivatives are
\[
\Phi_{P_i}=[H+(i-u)H'](1-\gamma\ell)-\gamma H,\qquad
\Phi_Q=\gamma PH/Q.
\]
The chain rule for Q=KP gives K*Phi_Q in BOTH color derivatives.
If K varies, its separate contribution is int Phi_Q(delta K)P,
with the plus sign in ODP18. No coefficient derivative is hidden.

For generator Delta, the common heat relative-entropy identity is
\[
-\partial_tD(P\Vert Q)=\int P|\nabla\log(P/Q)|^2.
\]
If Q=(1-theta)P+theta G, differentiating the ratio gives
grad log(P/Q)=(theta G/Q)grad log(P/G).
This checks ODP19, including the normalization corrected in v2
and the degeneracy when P/G is large.

## 4. Native-use boundary

The note proves an admissible positive potential and its face
bounds. It explicitly reserves its physical chain rule, heterogeneous
sender remainder, and moving reference. Those are not consequences
of the static Hessian.

There is a further concrete source-use caution. The color derivatives
contain H'~u^(p-1) near a pure color, and log(P/Q) can have an
unbounded negative part under one-sided domination. Hence BSC's
absolute bounded-loss TV source estimate cannot simply be inserted
into these derivatives. It needs a separate domination, entropy,
regularization, or source-sign argument. This is a downstream
obligation, not a gap in ODP's stated algebra and face theorem.

The bounded correction developed separately in BRP addresses that
specific derivative issue for its own functional. It does not change
ODP's formulas or retroactively pay its heterogeneous current.

Exact sources read for this audit: ODP v2 above; CBF
938529b7a5bb5f0cd8a5a514b8c591de0e652fa2; TBC
f23d3bc7796fb18dc49b423d1a43ad40fd456cfc; SFR v2
0f7147e2882bfee47f10c80b645d672b03ada6af. The source separately
credits CMN's earlier comparable-reference strategy; this audit
does not claim the general strategy as new.

Written and preserved through the functioning GitHub connector
after the local executor outage. No local execution or numerical
verification is claimed.
