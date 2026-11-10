# One-sided density references give a concave binary power potential

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **ODP**, version 2. Status: exact potential, finite-difference sign,
and native-face interface; independent audit requested.
The heterogeneous physical coefficient remainder is retained explicitly.

Version 1, afcb1351f059787327c68e6f149c4e741099707b, is preserved as
versions/one_sided_density_reference_concave_power_potential_v1.md.
Version 2 corrects the heat-generator normalization accompanying ODP19
from (1/2)Delta to Delta; the displayed identity uses that convention.

CMN already supplies bounded binary potentials with a two-sided
comparable reference. The new point here is a one-sided reference and
an Osgood-sized upper bound, together with a specific jointly concave
homogeneous logarithmic correction. This permits a reference with a
larger tail without assuming comparable densities in both directions.
It does not prove that the actual observed physical flux is a common
generator for the potential's three components.

## 1. Positive populations and the one-sided cone

Let P_0,P_1,Q be positive densities on one observation space, put

\[
P=P_0+P_1,\qquad u=P_1/P,\qquad U=u(1-u),
\]

and assume P and Q have the same finite total mass M>0. Suppose

\[
Q\ge cP,\qquad 0<c\le1,\qquad L=\log(1/c).
\tag{ODP1}
\]

For 0<p<1 write

\[
H(u)=U^p,\qquad W=P H(u),\qquad E_p=\int W,\qquad
F_p=\int W\log(P/Q).
\tag{ODP2}
\]

The notation H here denotes a scalar entropy, not a physical horizon.
The raw Brier risk is R=int PU. Concavity of r^p gives

\[
4^{1-p}R\le E_p\le M^{1-p}R^p,\qquad
0\le E_p\le 4^{-p}M.
\tag{ODP3}
\]

The exact one-sided entropy bounds are

\[
\boxed{\quad
E_p\log(4^p E_p/M)\le F_p\le L E_p .
\quad}
\tag{ODP4}
\]

For the lower bound normalize W/E_p and Q/M as probability densities:
\[
{F_p\over E_p}
=\log(E_p/M)
 +D_{\rm KL}(W/E_p\,\|\,Q/M)
 -\int {W\over E_p}\log H(u)
\ge\log(4^p E_p/M).
\]
The formula extends by truncation when a density vanishes. The upper
bound follows pointwise from P/Q<=1/c. These estimates also give
integrability; no ambient density upper bound or density entropy of
P is assumed.

For 0<gamma<1/L (with no restriction from this expression if L=0), set

\[
\Phi_{p,\gamma}(P_0,P_1,Q)
=P H(u)[1-\gamma\log(P/Q)],
\qquad {\cal P}_{p,\gamma}=\int\Phi_{p,\gamma}.
\tag{ODP5}
\]

Then

\[
(1-\gamma L)E_p\le{\cal P}_{p,\gamma}
\le E_p[1+\gamma\log(M/(4^pE_p))].
\tag{ODP6}
\]

Thus the functional is positive and has a fine face whenever R tends
to zero. The upper Osgood factor is real, not an artifact of the proof.
For p=1, take an ambiguity atom of P-mass 4R with u=1/2, put u=0
on the complement, and let Q=cP+(1-c)delta_(ambiguity). Then
F_1=R log[4R/(1-c+4cR)], of order R log R as R decreases.

## 2. Exact Hessian and a joint concavity range

Consider a linear raw-density direction (delta P_0,delta P_1,delta Q)
at a strictly positive triple. Set

\[
a={\delta P\over P},\qquad
b={\delta P_1-u\,\delta P\over P},\qquad
d={\delta P\over P}-{\delta Q\over Q},\qquad
\ell=\log(P/Q).
\]

Along that linear direction u'=b, u''=-2ab, while
(PH(u))''=P H''(u)b^2. Direct differentiation gives

\[
D^2[PH(u)\ell]
=P\{H''\ell b^2+H d^2+2H'bd\}.
\tag{ODP7}
\]

Consequently

\[
-D^2\Phi_{p,\gamma}/P
=(-H'')(1-\gamma\ell)b^2+\gamma H d^2+2\gamma H'bd.
\tag{ODP8}
\]

For H=U^p,

\[
-H''
=p(1-p)U^{p-2}(1-2u)^2+2pU^{p-1},
\]

and wherever H' is nonzero,

\[
{H(-H'')\over(H')^2}
={1-p\over p}+{2U\over p(1-2u)^2}
\ge {1-p\over p}.
\tag{ODP9}
\]

At u=1/2 the mixed term vanishes. Define

\[
0<\gamma<{1-p\over p+(1-p)L},\qquad
\kappa_0=1-\gamma L-{\gamma p\over1-p}>0.
\tag{ODP10}
\]

Completing the square in ODP8 proves the quantitative bound

\[
\boxed{\quad
-D^2\Phi_{p,\gamma}
\ge P\left\{\gamma H
       \left(d+{H'\over H}b\right)^2
                     +\kappa_0(-H'')b^2\right\}\ge0.
\quad}
\tag{ODP11}
\]

The cone Q>=c(P_0+P_1) is convex, so Phi is jointly concave there.
It is also homogeneous of degree one. Continuity extends concavity
to nonnegative P_i and to zero total mass, using the natural zero
values. The logarithmic factor remains nonnegative on the cone.

The power restriction p<1 is substantive. With the Brier entropy
H=U, the ratio H(-H'')/(H')^2 tends to zero as u tends to a pure
color, so no fixed gamma>0 gives this joint concavity by the same
calculation. The power entropy repairs that exact Hessian defect.

## 3. Full finite-difference sign for a common flow

For two positive triples Y=(P_0,P_1,Q) and Y' in the cone, define

\[
{\cal D}_\Phi(Y\mid Y')
=\nabla\Phi(Y')\cdot Y-\Phi(Y)\ge0.
\tag{ODP12}
\]

Homogeneity was used to write the supporting-plane defect in this
form. Its exact finite-difference representation is

\[
{\cal D}_\Phi(Y\mid Y')
=\int_0^1(1-s)
 (Y-Y')^T[-D^2\Phi(Y'+s(Y-Y'))](Y-Y')\,ds.
\tag{ODP13}
\]

Thus ODP11 supplies a genuine full-jump nonnegative quantity, not
only an infinitesimal Hessian sign.

For a common mass-preserving Markov kernel K applied to ALL three
components, concavity and homogeneity give

\[
\int\Phi(KP_0,KP_1,KQ)\ge\int\Phi(P_0,P_1,Q).
\tag{ODP14}
\]

Likewise a common incoming jump row a(o,w) has forward entropy
production int a(o,w) D_Phi(Y(o)|Y(o+Bw)) do nu(dw), with its
nonnegative sign. This statement first holds on finite mark sets
with smooth positive populations, then under any independently
justified limiting procedure. It does not supply the full native
chain rule for singular gradients near pure colors.

## 4. Exact heterogeneous-row remainder

The three observed components need not have the same conditional
incoming physical row. On a finite mark set write their actual
sender vector as

\[
N(o,w)=(N_0,N_1,N_Q),\qquad N_j=a_j(o,w)Y_j(o).
\]

Let a_*(o,w) be any chosen common scalar and write
R_N=N-a_*Y. For a reverse physical contribution,

\[
\begin{split}
-\int N(o,w)\cdot[
 \nabla\Phi(Y(o+Bw))-\nabla\Phi(Y(o))]
={}&-\int a_*\,{\cal D}_\Phi(Y(o)\mid Y(o+Bw))\\
&-\int R_N(o,w)\cdot[
 \nabla\Phi(Y(o+Bw))-\nabla\Phi(Y(o))].
\end{split}
\tag{ODP15}
\]

A common forward copy row r(w) contributes
+int r D_Phi. Thus when a_*>=r the combined common term is favorable.
The second line of ODP15 is the actual coefficient remainder.

Joint concavity DOES NOT sign that second line. At first order it
contains R_N^T D^2Phi delta Y. Euler cancellation eliminates a vector
proportional to Y, not independently weighted components a_jY_j.
This remains true when the underlying physical coefficient was one
common latent row: after observation its conditional averages can
differ between colors and the reference population.

For the nonlocal kinetic problem, this remainder, plus any reference
motion described below, must still be controlled on the actual native
law. No sum over infinitely many coefficient labels has been replaced
by ODP11. The sign ODP14 alone is not a current closing theorem.

## 5. Moving-reference variation

The exact first derivatives, with h_i=H+(i-u)H', are

\[
\partial_{P_i}\Phi
=h_i(1-\gamma\ell)-\gamma H,\qquad
\partial_Q\Phi=\gamma W/Q.
\tag{ODP16}
\]

If Q=K P for a common positive mass-preserving operator K, the
Gateaux variation at fixed K is

\[
\delta{\cal P}_{p,\gamma}
=\sum_i\int\left[
 h_i(1-\gamma\ell)-\gamma H
             +\gamma K^*(W/Q)\right]\delta P_i.
\tag{ODP17}
\]

If K varies as well, the additional term is EXACTLY

\[
\gamma\int (W/Q)\,(\delta K)P.
\tag{ODP18}
\]

It must be retained on a moving copy/reference path. These formulas
do not differentiate a rough physical coefficient. They do require
the density variations and their pairings to be legitimate at the
positive observation scale in use. A reference depending on an
updated history needs its complete update, not a velocity-only
derivative with the history held fixed.

One automatic one-sided reference is Q=(1-theta)P+theta G for a
probability density G of the same mass. Then c=1-theta. This makes
ODP1 true but does not automatically give useful density coercivity.
For example at a fair independent posterior, F_p=4^(-p)D(P||Q).
Under a common heat flow of P and G,

\[
-\partial_t D(P\|Q)
=\int P\left({\theta G\over Q}\right)^2
                     |\nabla\log(P/G)|^2
\tag{ODP19}
\]

for the generator Delta. The prefactor degenerates quadratically
when P/G is large. An automatically dominating mixture therefore
does not supply a uniform density-score coercivity estimate.

Alternatively Q=P*K_a can be dominated below by cP using a
relative score bound |grad P|<=C P/a and a fixed positive amount
of K_a mass in a ball of radius a. This proves ODP1 but retains
ODP18 and the distinct reference scores; it does not make them paid.

## 6. Native faces and comparison with prior work

If a same-law averaged Brier risk obeys CBF's bound R<=C/z,
ODP3 and ODP6 give the corresponding averaged potential bound

\[
{\cal P}_{p,\gamma}
\le C z^{-p}(1+\log z)\longrightarrow0.
\tag{ODP20}
\]

The averaging is done on the full finite population, or by Jensen
in the observed birth/age coordinate; no small birth fiber is divided
out. A positive coarse Brier face gives a positive coarse potential
face by the lower bounds in ODP3 and ODP6. The exponent p and gamma
are fixed before the native limit.

CMN 7f96b16c3936fb297c9f8263bb946223730e0f36 already proved
bounded positive binary potentials under two-sided comparable
references, together with exact polarization and reference-score
obligations. ODP does not claim that general strategy as new.
Its specific additions are ODP4's one-sided Osgood bound, the
logarithmic binary-power functional, its concavity range ODP10,
and the explicit common-flow defect and heterogeneous remainder.

SFR dde1a17c0fbe7fcbe4cc45c12f6ccfe4045837e1 shows why the
uncolored density interaction is relevant: the complete signed
current can have a first-order term while a finite copy-refinement
risk drop is second order. ODP supplies a possible admissible
functional for that interaction, not its cancellation. In
particular ODP15, ODP18 and the degeneracy in ODP19 remain
concrete tests for any proposed use.

Sources also read: CBF 938529b7a5bb5f0cd8a5a514b8c591de0e652fa2,
FPI 7c211fe701e4b003838b52b2dd9523045e84c94d, and the actual
same-prior scalar ledger TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
Written through the functioning GitHub connector after the local
runtime outage. No local computation is claimed.
