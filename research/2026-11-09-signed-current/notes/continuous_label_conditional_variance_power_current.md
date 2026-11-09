# A conditional-variance power current for continuous frozen labels

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: VPC.
Status: **frozen-label current estimate and exact live-label use point;
independent audit requested**.

The functional here is the POWER OF CONDITIONAL VARIANCE, not the Jensen
gap of the binary power entropy. It retains a small factor p for a
continuous frozen label. The latter Jensen gap does not have that property
in general, as BPC Section 6 shows. This distinction does not solve the
native problem: the fine exponent still scales with p, and the complete
signed live-label correction must be kept.

## 1. A concave homogeneous finite-measure functional

Let m be a finite positive measure on label values f in [0,1]. Write
\[
P=m(1),\quad u=P^{-1}m(f),\quad
V=P^{-1}m((f-u)^2),\quad S=V+\varepsilon,
\]
\[
\mathcal F_{p,\varepsilon}(m)=P S^p,
\qquad 0<p\le p_0<1,\quad 0<\varepsilon\le1.
\tag{VPC1}
\]
Use the zero-mass convention at P=0. Variance under a mixture is at least
the mixture of the component variances. Concavity and monotonicity of
s to the power p therefore show that this functional is concave in m;
it is homogeneous of degree one.

Its first variation at a unit mass at f is the tangent loss
\[
\ell_m(f)=S^p+pS^{p-1}\{(f-u)^2-V\}.
\tag{VPC2}
\]
It is nonnegative because its constant part is
`(1-p)S^p+p epsilon S^(p-1)`. Also `m(ell_m)=F(m)` exactly.
For every finite positive n, concavity and homogeneity give
\[
n(\ell_m)\ge\mathcal F_{p,\varepsilon}(n).
\tag{VPC3}
\]
All tangent losses and their label derivatives are bounded at fixed
positive epsilon. No endpoint singular derivative is used initially.

## 2. A bounded coefficient tilt costs only order p

Let `n(df)=eta(f)m(df)`, where `ell<=eta<=L`, and set
`a=n(1)/P`, `kappa=L/ell`. Let u_eta,V_eta be its normalized mean and
variance. The independent-pair variance identity gives
\[
\kappa^{-2}V\le V_\eta\le\kappa^2V.
\tag{VPC4}
\]
Indeed `V_eta=(2a^2)^(-1) E[eta(F)eta(F')(F-F')^2]` under two
independent draws from m/P. In addition
\[
(u_\eta-u)^2\le E_\eta(F-u)^2\le\kappa V.
\tag{VPC5}
\]
Put
\[
t=(V_\eta+\varepsilon)/(V+\varepsilon),\qquad
d=(u_\eta-u)^2/(V+\varepsilon).
\]
Then `kappa^(-2)<=t<=kappa^2`, `0<=d<=kappa`, and the EXACT incoming
revelation gain is
\[
\begin{split}
G&=n(\ell_m)-\mathcal F_{p,\varepsilon}(n)\\
 &=aP S^p\{1+p(t-1+d)-t^p\}.
\end{split}
\tag{VPC6}
\]
It is nonnegative by VPC3, and elementary bounded-ratio estimates give
\[
0\le G\le C_{\ell,L,p_0}\,p\,P S^p.
\tag{VPC7}
\]
The constant is uniform in epsilon and in the entire label distribution.
This includes continuous labels concentrated near an interior value.
When V=0, the tilted variance and mean shift are both zero, and the gain
is exactly zero; VPC6 remains valid with t=1,d=0.

## 3. Small marks and the full frozen-label current

Let m_o(df) be the positive copied conditional-label measure at output o.
Assume the fixed-copy relative velocity score bounds, in the sense of
measures on f,
\[
|D_v^j m_o|\le C_j r^{-j}m_o,\qquad j=1,2.
\tag{VPC8}
\]
These follow directly by differentiating a positive copy kernel with
those relative scores; no label density is required. The usual quotient
rule and centered moments give
\[
|D_vu|\le C\sqrt V/r,\qquad |D_v^2u|\le C\sqrt V/r^2,
\]
\[
|D_vV|\le CV/r,\qquad |D_v^2V|\le CV/r^2.
\tag{VPC9}
\]
For the last two inequalities differentiate
`2P^2 V=int int(f-g)^2 m_o(df)m_o(dg)` and divide by P squared.
This also gives relative comparison of V and P along segments of
length at most r. For the mean use the centered first and second
measure derivatives and Cauchy--Schwarz.

Write the tangent loss as `A(V)+B(V)(f-u)^2`, where
\[
A(V)=S^p-pVS^{p-1},\qquad B(V)=pS^{p-1}.
\]
Here `|A'|<=Cp V S^(p-2)`, `|A''|<=Cp S^(p-2)`, and the first two
B derivatives have sizes at most `Cp S^(p-2)` and `Cp S^(p-3)`.
Using VPC9 and `m_o((f-u)^2)=PV`, differentiation proves
\[
\int m_o(df)|D_v^2\ell_{m_o}(f)|
\le Cp\,P S^p/r^2.
\tag{VPC10}
\]
For example the B times squared-mean-derivative term costs
`Cp S^(p-1) PV/r^2`; the mixed derivative costs
`Cp P V^2 S^(p-2)/r^2`; both are bounded by the displayed right side.
All remaining terms have the same bound. Segment comparison transfers
this estimate to the incoming measure at the segment's source.

At a physical mark w let `n_o(df,w)=eta_o(f,w)m_o(df)` with the same
strict positive bounds `ell,L`, and assume eta is increment-even.
The complete paired backward frozen-label current is
\[
J_w(o)=\int n_o(df,w)
\left[\ell_{m_o}(f)-\tfrac12\ell_{m_{o+w}}(f)
                         -\tfrac12\ell_{m_{o-w}}(f)\right].
\tag{VPC11}
\]
VPC3 applied separately to the two receiving tangent losses gives
`J_w<=G_o(w)` for every mark. Therefore VPC7 controls the entire tail.
VPC10 controls small marks. Integration against the FULL stable measure
`nu(dw)=|w|^(-d-sigma)dw` gives
\[
\boxed{\quad
\int (J_w(o))_+\nu(dw)
\le Cp\,r^{-\sigma}P(o)[V(o)+\varepsilon]^p.
\quad}
\tag{VPC12}
\]
For the genuine plain kinetic copy `r=tau^(1/sigma)`, this is the
small-power clock `Cp/tau`. Subtracting the original reference copy
coefficient is legal when its residual coefficient is still strictly
positive, exactly as in BPC. Letting epsilon decrease in the integrated
upper inequality is justified by dominated convergence; no absolute
integrability claim for a separately unregularized negative tail follows.

## 4. Zero fine face does not supply a p-independent fine exponent

For a fixed label which is a phase-readable bounded continuous field at
the identity endpoint, conditional variance tends to zero under a
vanishing independent copy, by the bounded candidate-estimator argument.
Thus the unregularized variance-power functional has zero identity fine
face. The regularized one has the baseline `P epsilon^p` there.

For a binary frozen label V is exactly `u(1-u)`, so VPC reduces to BPC.
PFR's smooth pure-tag genuine-copy example has power entropy of order
`tau^p`, not a positive exponent independent of p. CPI further shows a
positive COMPLETE signed current of order p at a fixed positive-copy
face. VPC therefore does not turn reduction of p alone into a closing
exponent argument. Nor is its zero identity face the same as DCA's fixed
vertical-Student face, which requires its own actual source payment.

## 5. The exact signed correction for a live native field

Here is the explicit use point, first for a bounded classical actual
field F whose product/martingale identities are valid on the same law.
Write
\[
b_F=TF+L_qF,\qquad
\Gamma_q(F,H)=\int q\,\Delta_wF\,\Delta_wH\,\nu(dw),
\quad \Gamma_F=\Gamma_q(F,F),
\]
and let u,V be the CURRENT copied mean and variance of F, with
`h=(V+epsilon)^(p-1)`. On the backward physical/copy characteristic,
the full moment calculation adds to the FROZEN-label current the exact
signed combination
\[
\begin{split}
\mathcal N={}&-2p\int P h\,E[(F-u)b_F\mid O]\,do
              -p\int P h\,E[\Gamma_F\mid O]\,do\\
 &+2p\,\mu\Gamma_q(F,C_\tau(hu))
              -p\,\mu\Gamma_q(F^2,C_\tau h).
\end{split}
\tag{VPC13}
\]
Physical time and any observed birth coordinate remain attached to
mu,F,q. To verify this, differentiate the three copied moment densities
`P, m_1=mu(F C_tau), m_2=mu(F^2 C_tau)`. Their additional physical sources
are respectively zero, `mu b_F C_tau+mu Gamma(F,C_tau)`, and
`mu(2F b_F+Gamma_F)C_tau+mu Gamma(F^2,C_tau)`. The perspective derivatives
with respect to `m_1,m_2` are `-2p h u` and `p h`; backward physical time
gives exactly VPC13. This derivation retains both mixed commutators.
At p=1, its last line reduces to the familiar `2mu Gamma(F,C_tau u)`.

The bracket term on the first line is NONPOSITIVE and must not be
charged as an absolute positive error. It may be useful for absorbing
part of the other terms. The drift is signed, and the mixed terms
remain coupled to the actual copied tests. At fixed positive epsilon
and copy floor, these are legitimate bounded-test product identities.
A native clipped/pre-exit application must retain CPB's stopped
semimartingale, true-exit terms, and the exact corresponding product
identities; it is not obtained by differentiating an ancient limit.

As epsilon tends to zero, `h=V^(p-1)` can be singular. A native L1 drift
or bracket budget alone does not bound this full signed combination
uniformly. Neither VPC12 nor the zero fine face has paid it. The next
useful action is to test VPC13 with its favorable bracket and any
appropriate native correction BEFORE replacing it by absolute bounds.
No complete native current estimate is claimed.

Exact supporting sources: BPC `0ebe305b97559dbe0e760eb4f7559abbaa78b752`;
PFR `e1b830e39a36f871cc55e83650017ad382c39231`; CPI
`e6c6ff03747da78ea26c822797f387b412c0766c`; CTP
`683475ca7ed9fd1d5e7433afd457e4116e866789`; CPB
`9c264371414cff9e6206dfe9c9abb6c36147c00d`.
The parent requested explicit preservation of the favorable native bracket;
VPC13 additionally records the necessary mixed moment commutators.
