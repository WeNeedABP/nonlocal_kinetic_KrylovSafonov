# Finite row action transfers a genuine core occupation component

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: GFE. Status: auxiliary actual-law extension of GRC; independent
audit requested. General CCA and the unrestricted target remain unresolved.

## 1. Exact input and law order

Retain the original positive profiles, pointwise selected source inequalities,
initial receiving fibers and true stopping domain of CCA,
`common_core_actual_law_annular_receiver_budget.md`,
`63e2d4351ff4dfb4124679ea362681a162dcccb6`. Let their common selected core
row be \(\widehat k(t,x,v,w)\), even and in \([\lambda,\Lambda]\), with
\[
 Th_i+L_{\widehat k,\le\rho}h_i+\frac\lambda2P_i
                   \le S+\varepsilon+\beta h_i.          \tag{GFE1}
\]
This inequality must already be paid by the original full-row source as
in CCA. It is not inferred from the reference law introduced next.

Let \(\bar k(t,x-tv,w)\in[\lambda,\Lambda]\) be a covariant reference
core row satisfying GRC's actual construction and seed-frame geometry;
see `common_core_galilean_row_overlap.md`,
`ff03b2f9a8f99a6c53317aaf292426fa8a9aaa25`. The reference need NOT
satisfy GFE1. Fix \(T\), a bounded source region \(G\), and assume
\[
 \int_0^T\sup_{(x,v)\in G}
  \int_{|w|\le\rho}
     \frac{|\widehat k(t,x,v,w)-\bar k(t,x-tv,w)|^2}
          {\bar k(t,x-tv,w)}\nu(dw)dt\le A<\infty .      \tag{GFE2}
\]
All constants, including \(A\), must be uniform in any native family
before passing its realization limit. GFE2 is an extra premise.
Source smoothness by itself does not imply it.

The construction order is deliberate. First build each reference law
\(Q_i\) using GRC's base path and independent initial receiving velocity.
Then change this law to obtain \(P_i\), whose row before the true exit is
\(\widehat k\). Rebuild the original-profile height and receiver budgets
on \(P_i\) from GFE1. No reference-law profile budget is transferred.

## 2. Likelihood and exact moment constants

Let \(\tau\) be the true exit from \(G\), capped at \(T\). On the reference
marked jump process use the ratio
\[
 r_t(w)=\widehat k(t,X_{t-},V_{t-},w) /
                    \bar k(t,X_{t-}-tV_{t-},w)
\]
while the path is alive, and set it to one after exit. The predictable
alive flag is the incoming one: an EXIT-CAUSING jump is included in the
change of row. Thus its true postvalue belongs to the changed law.
Write
\(m=\lambda/\Lambda\), \(M=\Lambda/\lambda=1/m\); then
\(m\le r\le M\).

Let \(N(dt,dw)\) be the reference jump measure and
\(\bar n_t(dw)=1_{\{|w|\le\rho\}}\bar k(t,X_{t-}-tV_{t-},w)\nu(dw)\).
The likelihood is the stochastic exponential
\[
 L_t=\mathcal E\left(\int_0^t\int(r_s(w)-1)
                         [N(ds,dw)-\bar n_s(dw)ds]\right).       \tag{GFE3}
\]
Construct it first on finite mark annuli. The reference quadratic action
is bounded pathwise by \(A\). For any real \(p\) define
\[
 c_p=\sup_{r\in[m,M],\ r\ne1}
             \frac{r^p-1-p(r-1)}{(r-1)^2},
\]
with the continuous value \(p(p-1)/2\) at one. For \(p>1\) or \(p<0\)
it is nonnegative and finite. The jump product formula factors \(L^p\)
into a positive local martingale and a compensator bounded by \(c_pA\).
Consequently
\[
                         E_Q L_T^p\le e^{c_pA}.          \tag{GFE4}
\]
The two useful exact constants are
\[
       c_2=1,\qquad c_{-1}=1/m=M,
 \quad E_Q L_T^2\le e^A,\quad E_Q L_T^{-1}\le e^{MA}.     \tag{GFE5}
\]
For general \(p>1\), one may use
\(c_p\le\tfrac12p(p-1)\max(m^{p-2},M^{p-2})\).

These estimates justify the infinite-activity passage. Indeed
\(\log r\) is bounded in absolute value by a constant times \(|r-1|\)
on \([m,M]\). Its compensated integral converges in \(L^2\), and
\(\int[\log r-(r-1)]\bar n\,dt\) has finite variation bounded by a
constant times \(A\). Hence \(L_T>0\) almost surely. The \(p=2\) bound
makes the finite-annulus exponentials uniformly integrable, so \(E_QL_T=1\).
The same argument conditional on the initial sigma field gives
\(E_Q[L_T\mid I,X_0,V_0]=1\): the full initial receiving distribution
is unchanged.

Under \(P_i=L_TQ_i\), the jump compensator is \(r\bar n\). Before and
including exit it is exactly
\(1_{|w|\le\rho}\widehat k\nu\). Evenness of both rows makes the changed
symmetric-truncation drift zero. In fact the absolute changed first
moment is finite by Cauchy--Schwarz against the finite core second moment
and GFE2; its vector integral is zero by evenness. No continuous
martingale is introduced, and \(X'=V\) remains the literal path identity.
After exit the reference continuation is retained and no source estimate
is asserted there.

Thus each \(P_i\) is a genuine admitted stopped core law for GFE1.
CCA13--CCA14 apply on \(P_i\) with the true exit postvalue and unchanged
initial mean. Uniqueness of either martingale problem is unnecessary.

## 3. Power domination and an explicit common-mass inequality

For every event \(F\), Cauchy--Schwarz under \(P\) gives
\[
 Q(F)=E_P[L_T^{-1}1_F]
       \le(E_PL_T^{-2})^{1/2}P(F)^{1/2}.
\]
Since \(E_PL_T^{-2}=E_QL_T^{-1}\), GFE5 implies
\[
                         P(F)\ge e^{-MA}Q(F)^2.          \tag{GFE6}
\]
No smallness of \(A\) is required. More generally, for \(p>1\),
\[
 P(F)\ge
   \exp[-c_{1-p}A/(p-1)]\,Q(F)^{p/(p-1)}.                \tag{GFE7}
\]
These inequalities apply after adjoining an independent deterministic-law
observation time; the likelihood is unchanged.

Let \(J=[T_0,T_1]\), \(\ell=T_1-T_0\), and normalize the stopped occupation
measures by
\[
 \mu_i^P(B)=\ell^{-1}E_{P_i}\int_J
                    1_{\{t<\tau\}}1_B(t,X_t)dt,
\]
and analogously for \(Q_i\). Equivalently observe at an independent time
uniform on \(J\), retaining a cemetery value upon exit.
Suppose GRC gives
\[
       \mu_i^Q\ge c\,1_{J\times E}\,dt\,dx,
 \qquad q:=c\ell|E|>0,\qquad i=0,1.                     \tag{GFE8}
\]
Then for every Borel \(B\subset J\times E\),
\[
                     \mu_i^P(B)\ge e^{-MA}c^2|B|^2.      \tag{GFE9}
\]
This implies a quantitative common component even though it is not a
pointwise density lower bound for either \(P_i\).

To check the exact constant, use the Radon--Nikodym derivatives of the
two finite measures with respect to their sum and choose a Hahn partition
\(D,D^c\) of \(J\times E\) so that
\[
 (\mu_0^P\wedge\mu_1^P)(J\times E)
                =\mu_0^P(D)+\mu_1^P(D^c).
\]
Apply GFE9 to both terms and use \(a^2+b^2\ge(a+b)^2/2\). This proves
\[
             (\mu_0^P\wedge\mu_1^P)(J\times E)
                         \ge\tfrac12e^{-MA}q^2.          \tag{GFE10}
\]
The common measure for the UNnormalized actual occupations therefore
has mass at least \(\tfrac\ell2 e^{-MA}q^2\). In GRC one may take
\(c=p/(\ell|B_V|T_1^d)\), so
\(q=p|E|/(|B_V|T_1^d)\). This keeps the exact time normalization.

CCA19 now pays its receiving test on the two \(P_i\) laws and gives a
native contradiction under the uniform GFE2 premise. The original
profiles, their source inequalities, initial fibers, exits and native
order are all preserved. The reference time origin still has to satisfy
GRC's seed-frame hypothesis; a finite likelihood bound does not itself
supply a missing initial spatial mixture.

## 4. A concrete sufficient lower-order mark condition

If, uniformly on the source region,
\[
 |\widehat k(t,x,v,w)-\bar k(t,x-tv,w)|\le D|w|^\gamma,
             \qquad |w|\le\rho,\quad 2\gamma>\sigma,
\]
then
\[
 A\le\frac{TD^2|\mathbb S^{d-1}|}
                 {\lambda(2\gamma-\sigma)}\rho^{2\gamma-\sigma}.
                                                            \tag{GFE11}
\]
Thus GFE covers a covariant leading core plus a sufficiently mild
mark-dependent remainder, at every stable order. The coefficients may
vary rapidly in their source variables; only the displayed weighted
row-distance is used. No such common covariant leading part has been
obtained from the unrestricted original source.

## 5. Smooth source dependence alone cannot pay a path-likelihood bridge

A direct diagnostic shows why source smoothness in CCA is insufficient
for GFE2. Fix \(\lambda<\Lambda\). In one dimension choose a smooth bounded strictly increasing
\(a(v)\) with \(\lambda<a(v)<\Lambda\). Use the core row
\(k(v,w)=a(v)1_{|w|\le\rho}\), and fix \(u>0\).
Compare an actual law started at velocity \(u\) with this row to the
boost by \(u\) of the law started at zero. The latter has row
\(a(v-u)1_{|w|\le\rho}\). Both are genuine bounded time changes of an
additive truncated symmetric stable velocity, followed by \(X'=V\).

Let \(A_n=\{\rho2^{-n-1}<|w|\le\rho2^{-n}\}\),
\(q_n=\nu(A_n)\), and let \(N_n(t)\) count those actual jumps.
For the first law, Doob's inequality gives
\[
 E\sup_{t\le T}\left|q_n^{-1}N_n(t)-\int_0^t a(V_s)ds\right|^2
                         \le4\Lambda T/q_n.
\]
The sum of \(q_n^{-1}\) is finite, so these normalized counts converge
uniformly in time almost surely to \(\int_0^t a(V_s)ds\). Under the boosted
law their almost sure limit is instead \(\int_0^t a(V_s-u)ds\).
The two limits differ strictly for every \(t>0\), because \(a\) is
strictly increasing and every cadlag path is bounded on the finite
horizon. Thus the two path laws are mutually singular despite smooth
source coefficients and the same fixed stable interval. Their squared
row distance is infinite at every source.

This is a path-law diagnostic only. It does not show singular endpoint
laws, failure of spatial overlap, or failure of the target estimate.
It rules out paying a frozen-row path likelihood by source continuity
alone, and leaves the unrestricted CCA occupation obligation open.
