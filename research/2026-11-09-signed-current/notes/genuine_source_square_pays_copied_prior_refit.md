# A genuine copied source square pays the same-field birth-prior refit

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: SAP.
Status: **written exact source-alignment inequality; independent audit requested**.

OPRT/OPE pay the difference between the true physical birth posterior and
the ordinary posterior's actual receiving trace. After a common copy,
the remaining refit changes the phase prior from \(\mu\) to \(\mu G\).
It cannot be bounded by the physical trace energy alone. The retained
negative square of the GENUINE observed source does pay that refit,
with the coefficient and observation prior stated precisely below.

## 1. One actual source and one commuting observation

Fix a physical time on OPRT's common law. Let \((I,Z)\) have its ordinary
joint law, \(I\in\{0,1\}\), \(\mu=\operatorname{Law}(Z)\), and
\(b(z)=\mathbb E[I\mid Z=z]\). Let \(G\) be a probability law of an
independent velocity increment \(W\), corresponding to a genuine marked
physical channel of rate \(f\). Put

\[
Z'=Z+(0,W),\qquad \nu=\mu G,\qquad
\beta(z')=\mathbb E[I\mid Z'=z'].
\]

Write \(b^{\rm tr}\) for OPRT's ordinary posterior receiving trace on this
actual birth measure. Its physical source energy is

\[
E_G^{\rm phys}
=\mathbb E|b(Z)-b^{\rm tr}(Z')|^2
=D_G(\mu)+\int\nu(dz')|\beta(z')-b^{\rm tr}(z')|^2,
\tag{SAP1}
\]
where \(D_G(\mu)=r(\nu)-r(\mu)\ge0\) is the true birth Bayes gap.

Let \(C\) be the SAME independent phase-convolution observation on both
priors. It may be the genuine joint kinetic copy followed by the
independent Student velocity observation used in OSW. The necessary
property is commutation with the vertical source:

\[
(\mu G)C=(\mu C)G,
\]

with the corresponding equality for both colored measures. Equivalently
one can use the common coupling \(O=Z+N\), \(O'=Z'+N=O+(0,W)\), with
\(N\) independent of \((I,Z,W)\). Set \(P=\mu C\), \(P'=\nu C=PG\) and

\[
u(o)=\mathbb E[I\mid O=o]=\mathbb E_\mu[b(Z)\mid O=o],
\]
\[
\beta_C(o')=\mathbb E[I\mid O'=o'],\qquad
v(o')=\mathbb E_\nu[b^{\rm tr}(Z')\mid O'=o'].
\tag{SAP2}
\]

These are three different scores. In particular \(v\) is fitted on the
birth phase prior \(\nu\), while \(u\) is fitted on the ordinary phase
prior \(\mu\). No equality between them is presumed.

Conditional Jensen on the SAME birth prior gives

\[
E_C^{\rm tr}:=\int P'(do')|\beta_C(o')-v(o')|^2
\le\int\nu(dz')|\beta(z')-b^{\rm tr}(z')|^2
\le E_G^{\rm phys}.
\tag{SAP3}
\]

## 2. The true observed source square contains the other refit

Define the genuine source Dirichlet square of the ordinary copied score by

\[
\mathcal D_G(P)
=\int P(do)\int G(dw)|u(o+(0,w))-u(o)|^2.
\tag{SAP4}
\]

For an immutable label, independence of the source mark gives
\[
\mathbb E[(I-u(O))(u(O')-u(O))]=0.
\]
Expanding squared losses and then projecting at \(O'\) proves the exact
identity

\[
\mathcal D_G(P)
=r(P')-r(P)+\int P'(do')|\beta_C(o')-u(o')|^2.
\tag{SAP5}
\]

The risk gap is nonnegative because the source is an independent common
observation channel. Thus the last term in SAP5 is bounded by
\(\mathcal D_G(P)\).

For every \(\varepsilon>0\), the decomposition
\(v-u=(\beta_C-u)+(v-\beta_C)\) now gives

\[
\boxed{\quad
\int P'|v-u|^2
\le(1+\varepsilon)\mathcal D_G(P)
 +(1+\varepsilon^{-1})E_G^{\rm phys}.
\quad}
\tag{SAP6}
\]

This is an estimate on the exact changed-prior refit after copying.
It uses a genuine negative source square in addition to the newly
available physical receiving trace. It is not a consequence of
data processing from SAP3 alone.

More generally a bounded nonnegative weight \(a(o')\le M\) on this SAME
birth-output measure satisfies

\[
\int P'a|v-u|^2
\le M(1+\varepsilon)\mathcal D_G(P)
 +M(1+\varepsilon^{-1})E_G^{\rm phys}.
\tag{SAP7}
\]

The coefficient \(M(1+\varepsilon)\) must fit the actually available
negative source penalty. A bound on the weight alone does not guarantee
that absorption when its coefficient is too large.

For a cross term, conditional Cauchy--Schwarz and the same splitting
give the useful exact version: for every \(\kappa>0\),

\[
2\left|\int P'\,\varphi(v-u)\right|
\le\kappa\mathcal D_G(P)
 +2\kappa^{-1}\int P'\varphi^2
 +\kappa E_G^{\rm phys}.
\tag{SAP8}
\]

Indeed apply \(2ab\le\kappa b^2+\kappa^{-1}a^2\) to each of
\(\beta_C-u\) and \(v-\beta_C\).
The test-square term remains. Its multiplication by an infinite source
clock is not paid merely because \(\varphi\) is bounded.

## 3. Native integration and strict-prefix order

For an actual source \(f(t)G_t(dw)\) dominated by the complete physical row,
OPRT supplies

\[
\int_0^T f(t)E_{G_t}^{\rm phys}(t)\,dt
\le r_{\rm phys}(T)-r_{\rm phys}(0).
\tag{SAP9}
\]

The observation \(C_t\) may change deterministically with physical/copy
time. SAP6 is a pointwise conditional-projection statement and introduces
no derivative of that observation. Multiplying by \(f(t)\), integrating,
and retaining the true source square therefore gives

\[
\int_0^T f(t)\int P'_t|v_t-u_t|^2dt
\le(1+\varepsilon)\int_0^T f(t)\mathcal D_{G_t}(P_t)dt
 +(1+\varepsilon^{-1})[r_{\rm phys}(T)-r_{\rm phys}(0)].
\tag{SAP10}
\]

Use this first on strict prefixes where the marked rate is integrable.
Monotone convergence then applies to the two nonnegative sides. The
source-square integral is allowed to be infinite; it is a retained
favorable term in the signed risk ledger, not an asserted finite budget.

At a positive deterministic risk denominator \(R(t)+\eta\), the physical
error part is at most

\[
(1+\varepsilon^{-1})\,\eta^{-1}
[r_{\rm phys}(T)-r_{\rm phys}(0)].
\tag{SAP11}
\]

For the native family this is \(O(D/\eta)\). The negative source square
must be normalized by that SAME denominator in any absorption. On OSW's
single law, these statements apply separately on each genuine diagonal
and then after integration over its fixed finite range of total times.

## 4. The scope is exactly a source-alignment payment

If \(E_G^{\rm phys}=0\), then \(\beta_C=v\) on \(P'\), while \(v-u\)
can still be nonzero under a mixed spatial/velocity observation. In that
case SAP5 shows where its cost resides: it is part of the genuine observed
source square. This reconciles the velocity-flat spatial-label diagnostic
with the present inequality.

The result does not compare posteriors under a coefficient-weighted marked
prior with those under \(\nu\), does not differentiate a rough coefficient
potential, and does not supply a signed temporal estimate for the entire
original collision current. Such expressions can use SAP only after their
event prior and observation have been identified with the ones above.

## 5. The direct immutable-tag source ledger and fine face

There is no need to replace a live-field score under an infinite source
clock. Instead keep the immutable initial label \(I\) throughout the
OSW observation calculation. At each positive floor write

\[
u_j=\mathbb E[I\mid O_j],\qquad
r_j^I=\mathbb E\operatorname{Var}(I\mid O_j),\qquad
R^I=r_1^I+a(\tau)r_0^I.
\tag{SAP12}
\]

The physical source label does not change at its actual jump. Therefore
its forward physical-time risk contribution is exactly
\(+f_G\mathcal D_G(P_1)\), and its backward-diagonal contribution is
exactly \(-f_G\mathcal D_G(P_1)\). The same statement holds for the
Student source at either observation level. No field jump cross term or
source rate times an old field fidelity is introduced.

The other OSW/VSW observation estimates apply directly to this binary
label. In those frozen estimates the Bernoulli completion is unnecessary,
\(a_F=\mathbb E I(1-I)=0\), and the live-label martingale and BV errors
are zero. Use the same retained fractions and the same integrable
\(h(\tau)\) as OSW9. With \(T_1^I\) the original residual-row binary
current, reference \(A_*<\lambda_r\), their reduction gives

\[
d_\tau R^I\le T_1^I\,d\tau
-\frac{a f_p}{4}\mathcal D_p(P_0)\,d\tau
-\frac{f_G}{4}\mathcal D_G(P_1)\,d\tau
+h(\tau)R^I\,d\tau.
\tag{SAP13}
\]

The reference increment \(A_*-A>0\) only drops an additional favorable
stable square here; its old role in paying a live-field cross is absent.
The Student scale-gap, Pearson transport, weight derivative and less
observed current bounds are the same inequalities from VSW, now with
zero \(a_F\). The actual population and source channels remain those of
OSW's one unchanged common law.

The fine face differs from the live-field convention. For each fixed
native law and fixed terminal physical time \(L\), the observations at
\(t=L-\tau\), with \(\tau\downarrow0\), converge in probability to the
actual \(Z_L\). Bounded stable characteristics exclude a jump at that
fixed deterministic time; the independent genuine copy and the Student
noise both tend to zero. Given \(\epsilon>0\), approximate the terminal
ordinary posterior \(b_L\) in \(L^2(\mu_L)\) by a bounded continuous
phase function \(\varphi\), clipped to \([0,1]\). Then

\[
\begin{aligned}
\limsup_{\tau\downarrow0}r_j^I(L-\tau,\tau)
&\le\lim_{\tau\downarrow0}
   \mathbb E(I-\varphi(O_j))^2\\
&=\mathbb E(I-\varphi(Z_L))^2
\le r_{\rm phys}(L)+\epsilon.
\end{aligned}
\tag{SAP14}
\]

Let \(\epsilon\downarrow0\). Because \(a(\tau)\to0\) and the binary
risks are bounded, \(\limsup R^I\le r_{\rm phys}(L)\), not necessarily
zero. Reverse Fatou for bounded functions gives the integrated version
on the fixed diagonal range. The physical risk is \(O(D)\) by the native
common-law estimate. Its physical information increment, which pays
SAP9--11, is the distinct nonnegative quantity
\(r_{\rm phys}(T)-r_{\rm phys}(0)\le O(D)\).

The old tag masses and moment bound give the same structural coarse
copy-risk floor. For \(D=O(\alpha)\) and any \(0<\theta<1\), set
\(\eta=\alpha^\theta\). After fixing the native law, choose a fine floor
with integrated fine \(R^I\le C\alpha+\eta^2\). Jensen at that face,
followed by the positive-floor logarithmic chain rule in SAP13, gives

\[
\begin{aligned}
\int_2^3\int_{\tau_0}^{\tau_c}
 \frac{T_1^I}{R^I+\eta}\,d\tau\,dL
\ge{}&\theta\log(1/\alpha)-C-o(1)\\
&+\frac14\int_2^3\int_{\tau_0}^{\tau_c}
 \frac{a f_p\mathcal D_p(P_0)+f_G\mathcal D_G(P_1)}
      {R^I+\eta}\,d\tau\,dL.
\end{aligned}
\tag{SAP15}
\]

Here \(o(1)\) may be bounded by
\(C(\alpha/\eta+\eta)\); the integrable \(h\) contributes only a structural
constant. All four ordinary faces remain required in any later rectangle
rewrite. This is the same unresolved signed-current lower bound with a
slightly different, now explicit, fine face. It does not produce an upper
bound for \(T_1^I\).

In this immutable-tag formulation SAP6 aligns exactly with the retained
source square in SAP13--15. Its numerical coefficient must still fit the
reserved fraction, and a coefficient-weighted or color-dependent analytic
receiving prior is still outside the alignment statement.

Exact inputs:

- OPRT v2, `ordinary_posterior_cadlag_receiving_trace.md`,
  blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`: actual receiving trace and source-energy decomposition.
- OPE, `ordinary_posterior_entropy_and_birth_refit.md`,
  blob `7e75527099130cefe69ec7695c68548b51a0f2f1`: the same-birth-prior versus changed-prior distinction.
- OSW, `research/2026-11-08-endpoint-communication/notes/original_law_two_source_student_ledger.md`,
  blob `ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171`: actual split channels, common commuting observations and retained source penalties.
- VSW, `research/2026-11-08-endpoint-communication/notes/vanishing_weight_student_native_ledger.md`,
  blob `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`: the genuine observed source-square identity and the fine/coarse risk setup.

The original exact target remains open.
