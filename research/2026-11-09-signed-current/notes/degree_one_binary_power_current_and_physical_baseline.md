# Degree-one binary power current and its physical baseline

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: BPC.
Status: **proved current bound and exact baseline gate;
independent audit requested**.

This uses a homogeneous degree-one binary entropy, not the
absolute sublinear density overlap of SLP. No third-derivative
flux is declared positive. A direct incoming-revelation argument
controls the full receiving tail and gives a small \(p/\tau\)
upper current. Subtracting physical entropy to obtain a zero
fine face retains a critical native baseline. The result is
therefore not a resolution.

## 1. Entropy and frozen current

For \(0<p\le p_0<1\), set
\[
\phi_{p,\epsilon}(u)=[u(1-u)+\epsilon]^p,\qquad
F_{p,\epsilon}(P_0,P_1)
=(P_0+P_1)\phi_{p,\epsilon}(P_1/(P_0+P_1)),
\tag{BPC1}
\]
where \(0<\epsilon\le1\) initially. Write \(P=P_0+P_1\),
\(u=P_1/P\), \(U=u(1-u)\), and
\[
f_i(u)=\partial_{P_i}F
      =\phi(u)+(i-u)\phi'(u).
\tag{BPC2}
\]
The function \(\phi\) is concave, since \(u(1-u)\) is
concave and \(s\mapsto(s+\epsilon)^p\) is increasing and
concave. Its perspective \(F\) is concave and homogeneous of
degree one. Its two gradients are nonnegative. All derivatives
needed for a Lipschitz perspective chain rule are bounded at
fixed \(\epsilon>0\).

At each physical mark let
\[
n_i(o,w)=\eta_i(o,w)P_i(o),\qquad
0<\ell\le\eta_i\le L,\qquad \eta_i(o,w)=\eta_i(o,-w).
\tag{BPC3}
\]
No coefficient derivative is assumed. The paired backward
entropy current is
\[
J_w(o)=-\frac12\sum_i n_i(o,w)
\{f_i(u(o+w))+f_i(u(o-w))-2f_i(u(o))\}.
\tag{BPC4}
\]
Here shifts are in the observed velocity. The physical mark
coefficient stays at the source point throughout.

## 2. Full-tail payment by incoming revelation

Put \(a=(1-u)\eta_0+u\eta_1\) and
\(\widehat u=u\eta_1/a\). Concavity and homogeneity imply
\[
\sum_i n_i f_i(v)\ge F(n_0,n_1)=aP\phi(\widehat u)
\quad\hbox{for every }0\le v\le1.
\]
Therefore each paired current, regardless of receiver distance,
obeys
\[
J_w\le G
=aP\{\phi(u)+\phi'(u)(\widehat u-u)-\phi(\widehat u)\}.
\tag{BPC5}
\]
This is an incoming revelation gap; the receiving hiding loss
has been kept nonnegative.

Let \(\kappa=L/\ell\). The two identities
\[
\widehat u-u=U(\eta_1-\eta_0)/a,\qquad
\frac{\widehat u(1-\widehat u)}{u(1-u)}
=\frac{\eta_0\eta_1}{a^2}
\]
show that the last ratio lies in
\([\kappa^{-2},\kappa^2]\). Adding the same \(\epsilon\)
preserves these bounds. Also
\[
\frac{|\phi'(u)(\widehat u-u)|}{\phi(u)}
\le p\,|\eta_1-\eta_0|/a .
\]
Finally \(|e^{p x}-1|\le p|x|e^{p|x|}\). Hence, uniformly
in \(\epsilon,u,w\),
\[
0\le G\le C_{\ell,L,p_0}\,p\,P\phi(u).
\tag{BPC6}
\]
When \(\epsilon=0\) its exact expression is
\[
\frac G{P[U]^p}
=a\left[
1+p(1-2u)\frac{\eta_1-\eta_0}{a}
-\left(\frac{\eta_0\eta_1}{a^2}\right)^p
\right].
\tag{BPC7}
\]
No ratio of an incoming density to a remote receiving density
is used. That distinction is what permits the full stable tail.

## 3. Small marks retain the same factor \(p\)

Assume the copied colored densities have the relative scores
\[
|D_vP_i|\le C_1r^{-1}P_i,\qquad
|D_v^2P_i|\le C_2r^{-2}P_i .
\tag{BPC8}
\]
They give \(|D_vu|\le CU/r\), \(|D_v^2u|\le CU/r^2\),
and comparable \(P_i,U\) along velocity segments of length
at most \(r\).

Differentiating BPC2 in \(u\) gives
\[
f_i'=(i-u)\phi'',\qquad
f_i''=-\phi''+(i-u)\phi''' .
\]
The uniform elementary bounds
\[
U^2|\phi''|+U^3|\phi'''|\le Cp\,\phi
\tag{BPC9}
\]
follow by differentiating \((U+\epsilon)^p\), using
\(|U'|\le1\), \(U''=-2\), and \(U/(U+\epsilon)\le1\).
Since \(\sum_iP_i|i-u|=2PU\), the chain rule proves
\[
\sum_iP_i|D_v^2 f_i(u)|\le Cp\,P\phi/r^2.
\tag{BPC10}
\]
Comparison along the segment in BPC8 then yields
\[
|J_w(o)|\le Cp\,P(o)\phi(u(o))\,|w|^2/r^2,
\qquad |w|\le r .
\tag{BPC11}
\]
For \(|w|>r\) use the positive-part bound BPC6. The two
radial integrals are finite and give the full result
\[
\int (J_w(o))_+\,|w|^{-d-\sigma}dw
\le Cp\,r^{-\sigma}P(o)\phi(u(o)).
\tag{BPC12}
\]
All constants are uniform for \(0<p\le p_0\) and
\(0<\epsilon\le1\).

## 4. Application to the actual immutable-bit copy ledger

Take the unchanged common physical Hunt law with an immutable
initial bit, and the plain genuine reflected stable copy
\(g_\tau\), with amplitude \(0<A_0<\lambda\). It tends to
the identity observation as \(\tau\downarrow0\).
No fixed vertical observation is introduced in this section.

At each positive copy floor the colored coefficient densities
are the convolutions of the ACTUAL \(q\)-weighted colored laws.
In the backward physical/copy diagonal the reference stable
action subtracts the same \(A_0P_i\). Thus BPC3 applies with
\[
\eta_i=E[q(t,Z,w)\mid I=i,O]-A_0,\qquad
\ell=\lambda-A_0,\quad L=\Lambda-A_0.
\tag{BPC13}
\]
The full coefficient remains strictly positive; it has not been
split into a possibly zero residual before applying BPC6.
The output transport cancels in the degree-one entropy integral.
The signed-copy commutator and the fixed-\(\epsilon\) kinetic
chain rule are legal by ASC's plain-\(g_\tau\) version.

Since BPC8 has \(r=\tau^{1/\sigma}\), the copied entropy
\[
E_{p,\epsilon}(t,\tau)
=\int P(t,\tau,o)\phi_{p,\epsilon}(u(t,\tau,o))\,do
\]
satisfies, on every strict positive-copy rectangle or diagonal,
\[
(\partial_\tau-\partial_t)E_{p,\epsilon}
\le \frac{Cp}{\tau}E_{p,\epsilon}.
\tag{BPC14}
\]
At fixed \(\epsilon\) the perspective is Lipschitz and all
displayed cutoff identities are legitimate. Letting
\(\epsilon\downarrow0\) in the integrated upper inequality
by dominated convergence proves the same DISTRIBUTIONAL upper
inequality for
\[
E_p(t,\tau)=\int P(t,\tau,o)[u(1-u)]^p\,do .
\tag{BPC15}
\]
No separate assertion of an absolutely integrable unregularized
negative tail is needed for this passage.

This is a degree-one binary entropy bound. Identical colors
give \(E_p=4^{-p}\) times mass, regardless of spatial density
concentration. It does not use an unconditional absolute-density
overlap bound excluded by DCO.

## 5. Subtracting the physical entropy retains a critical baseline

Let \(b_t=P(I=1\mid Z_t)\) be the ordinary physical posterior and
\[
A_p(t)=\int [b_t(1-b_t)]^p\,d\mu_t .
\tag{BPC16}
\]
It is nondecreasing under the common physical Markov evolution.
If the native physical Brier risk is at most \(D\) and the
population mass is one, Jensen gives \(A_p(t)\le D^p\).
The nonnegative conditional entropy gap is
\[
R_p(t,\tau)=E_p(t,\tau)-A_p(t)\ge0 .
\tag{BPC17}
\]
For a fixed deterministic endpoint \(L\), the bounded-continuous
estimator argument of CBL gives
\(\limsup_{\tau\downarrow0}E_p(L-\tau,\tau)\le A_p(L)\).
For this entropy, first clip the terminal posterior into
\([\delta,1-\delta]\); its two tangent losses BPC2 are then
bounded and can be approximated by bounded continuous estimators.
Weak continuity of the tagged Hunt law and disappearance of the
copy justify the limit. The expected tangent-loss excess caused
by clipping is at most \(C\delta^p\), which then tends to zero.
Since \(A_p(L-\tau)\to A_p(L-)\), the fine gap is zero outside
the at most countable jump set of the monotone \(A_p\). This is
a fixed-law diagonal statement, not a uniform observation modulus.

Along \(t=L-\tau\), BPC14 becomes exactly the upper measure
inequality
\[
dR_p\le \frac{Cp}{\tau}
 \{R_p+A_p(L-\tau)\}\,d\tau+d\mathcal A_p,
\quad
d\mathcal A_p=-d[A_p(L-\tau)]\ge0.
\tag{BPC18}
\]
The last measure has total mass at most \(D^p\). The preceding
term \(Cp\,A_p(L-\tau)d\tau/\tau\) is different: the available
bound \(A_p\le D^p\) does not make it integrable at zero.
It cannot be replaced by \(d\mathcal A_p\) merely because
both involve the same entropy.

Thus a small factor \(p\) in the full immutable-bit current
does not supply the required native zero-face inequality by
itself. A pure-tag stopping variant would instead create a
receiving kill source; its singular power-entropy gradient must
be paid before claiming that the baseline has disappeared.

## 6. Why the same factor does not automatically transfer to a live field

There is a simple local distinction. Let a bounded scalar field
have two equally likely values \(x_0-\delta,x_0+\delta\), with
fixed \(0<x_0<1\), and let the common coefficient have values
\(\eta_0\ne\eta_1\) correlated with those two phases.
Write \(a=(\eta_0+\eta_1)/2\). Its original Jensen gap is
\[
\phi(x_0)-\tfrac12[\phi(x_0-\delta)+\phi(x_0+\delta)]
=-\tfrac12\phi''(x_0)\delta^2+o(\delta^2).
\]
The accepted-mark incoming revelation gain is
\[
a\{\phi(x_0)+\phi'(x_0)(\widehat x-x_0)
                         -\phi(\widehat x)\},
\quad
\widehat x-x_0=\delta(\eta_1-\eta_0)/(2a).
\]
The ratio of that gain to the Jensen gap tends to
\[
\frac{(\eta_1-\eta_0)^2}{4a},
\tag{BPC19}
\]
independent of \(p\). This remains true at a fixed very small
\(x_0\) if \(\delta/x_0\to0\).

BPC19 diagnoses only a generic live-field revelation estimate.
It does not supply a native temporal counterexample. It shows
why replacing the immutable bit by a near-bit continuous field
and then asserting \(Cp\) times its own Jensen gap needs an
additional actual-law payment.

Frozen inputs: ASC3507c1c689110942907dffb21754f356616a8fe1;
CSM and the inherited genuine-copy relative scores cited there;
OPRT/CBL for the canonical physical posterior and its native
budget. The new content is BPC5--14 and the exact baseline
and live-field gates BPC18--19.
