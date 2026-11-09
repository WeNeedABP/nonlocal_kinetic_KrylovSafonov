# The complete two-source ledger for the canonical ordinary posterior field

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: CBL.
Status: **written exact posterior-field bridge; independent audit requested**.

The canonical ordinary posterior can be used in the entire OSW risk ledger
without applying a forward Itô formula to that merely measurable field.
Its observed mean and coefficient current equal those of the immutable
initial tag. Its variance differs by the ordinary physical Bayes risk,
whose monotone information-loss measure has a paid native mass.

This puts OPRT's actual receiving trace and SAP's source-prior alignment
on the same risk functional as the retained two-source signed-current
reduction. It does not bound the remaining coefficient-weighted current.

## 1. Exact common-law and observation premises

Use ONE actual common Hunt family with a pointwise state row

\[
q=q(t,z,w),\qquad
0<\lambda_q\le q\le\Lambda_q,\qquad q(t,z,w)=q(t,z,-w),
\tag{CBL1}
\]

on a finite strip containing a strict future buffer beyond the times used
below. The same continuation is used for the two initial tags \(I\in\{0,1\}\).
Let \(b(t,z)\) be the ordinary posterior, \(B_t=b^{\rm fine}(t,Z_t)\) its
OPRT/OPS càdlàg version on actual paths, and

\[
\rho(t)=\mathbb E(I-B_t)^2
       =\mathbb E[B_t(1-B_t)].
\tag{CBL2}
\]

The Markov property and common continuation make \(\rho\) nondecreasing.
OPRT's right-continuous version makes it right continuous; it therefore
has a finite positive Stieltjes measure \(d\rho\) and at most countably
many jumps. Assume the native bound
\(\sup_{t\le3}\rho(t)\le C D\), with \(D=O(\alpha)\) when used for the
sharp family. FPR or CPB's actual common family supplies this hypothesis.

Use OSW's unchanged-law decomposition into the genuine Student and
Pearson source channels at rates \(f_p,f_G\), and the residual

\[
k_{t,\tau}(z,w)=q(t,z,w)-h_\tau(w)/\nu(w).
\tag{CBL3}
\]

The deterministic source subtraction leaves the fixed residual lower
bound from OSW. The physical population \(\mu_t\) does not depend on
\(\tau\) or on the diagonal parameter \(L\).

Let \(O_0,O_1\) be OSW's independent genuine joint copy and its additional
independent Student velocity convolution at the same physical time.
All their kernels and schedules remain unchanged. Set

\[
u_j^I=\mathbb E[I\mid O_j],\qquad
u_j^B=\mathbb E[B_t\mid O_j],
\]
\[
r_j^I=\mathbb E\operatorname{Var}(I\mid O_j),\qquad
r_j^B=\mathbb E\operatorname{Var}(B_t\mid O_j),\qquad j=0,1.
\tag{CBL4}
\]

The pointwise state-row premise in CBL1 is essential for the coefficient
identity below. A merely history-dependent row need not satisfy it.

## 2. The observed mean and full frozen current are exactly unchanged

The copy noise is independent of the physical history. Hence
\(\mathbb E[I-B_t\mid Z_t,O_j]=0\), which gives

\[
u_j^I=u_j^B=:u_j,\qquad
r_j^I=r_j^B+\rho(t).
\tag{CBL5}
\]

For every mark \(w\), the row \(q(t,Z_t,w)\) is a function of that same
current phase. Conditioning first on \(Z_t,O_j\) therefore gives

\[
\operatorname{Cov}(I,q(t,Z_t,w)\mid O_j)
=\operatorname{Cov}(B_t,q(t,Z_t,w)\mid O_j).
\tag{CBL6}
\]

The deterministic subtraction in CBL3 preserves this equality for \(k\).
The uncolored conditional row and the posterior increments
\(\Delta_wu_j\) are also unchanged. Thus the entire frozen coefficient
current \(T_j\), including its negative posterior square and all tails,
is identical for \(I\) and \(B_t\).

Every genuine observed source square \(\mathcal D_p(P_0)\) and
\(\mathcal D_G(P_1)\) is likewise identical, since it depends on the
same observed probability and the same \(u_j\). This is not an equality
between the actual postjump value of \(B\) and its incoming value.
OPRT separately controls that true physical increment.

Let \(a(\tau)\) be OSW's nonnegative increasing weight, \(0<a\le1\),
and define

\[
R^I=r_1^I+a r_0^I,\qquad
R^B=r_1^B+a r_0^B.
\]

The exact difference is

\[
R^I(t,\tau)=R^B(t,\tau)+(1+a(\tau))\rho(t).
\tag{CBL7}
\]

In particular \(R^B\ge0\) and \(R^B\le R^I\).

## 3. Subtracting the physical information measure gives the full ledger

SAP's immutable-tag version of OSW, at positive copy floors, is

\[
d_\tau R_L^I
\le T_{1,L}\,d\tau
-\frac{a f_p}{4}\mathcal D_p(P_0)\,d\tau
-\frac{f_G}{4}\mathcal D_G(P_1)\,d\tau
+h(\tau)R_L^I\,d\tau,
\tag{CBL8}
\]
where \(t=L-\tau\), \(L\in[2,3]\), and \(h\ge0\) is the inherited
structurally integrable clock. The immutable tag has no live-field
martingale/BV error. Its actual source sign in backward physical time
is negative, as displayed.

On the open positive-floor interval define the positive pulled-back measure

\[
\kappa_L(E)=d\rho(\{L-\tau:\tau\in E\}).
\tag{CBL9}
\]

Thus, in distributional BV notation,

\[
d_\tau[\rho(L-\tau)]=-\kappa_L.
\]

Differentiating the deterministic weight in CBL7, while retaining that
measure, gives the exact algebraic relation

\[
d_\tau R_L^B
=d_\tau R_L^I-a'(\tau)\rho(L-\tau)d\tau
 +(1+a(\tau))\kappa_L.
\tag{CBL10}
\]

Substituting CBL7 into CBL8 proves

\[
\begin{aligned}
d_\tau R_L^B\le{}&
T_{1,L}\,d\tau
-\frac{a f_p}{4}\mathcal D_p(P_0)\,d\tau
-\frac{f_G}{4}\mathcal D_G(P_1)\,d\tau\\
&+h(\tau)R_L^B\,d\tau
+\{h(\tau)(1+a(\tau))-a'(\tau)\}\rho(L-\tau)d\tau\\
&+(1+a(\tau))\kappa_L.
\end{aligned}
\tag{CBL11}
\]

Since \(a'\ge0\) and \(1+a\le2\), a positive error measure sufficient
for this inequality is

\[
dE_L^B=2h(\tau)\rho(L-\tau)d\tau+2\kappa_L.
\tag{CBL12}
\]

On every native diagonal its mass is at most

\[
E_L^B((0,\tau_c))
\le2\|\rho\|_\infty\int_0^{\tau_c}h(\tau)d\tau
 +2[\rho(L)-\rho(L-\tau_c)]
\le C D.
\tag{CBL13}
\]

The same estimate holds after integrating over the stated unit range of
\(L\). This is a physical information measure, not a time derivative of
the rough state function \(b(t,z)\).

### BV and deterministic information-jump conventions

The original \(\rho\) is càdlàg in forward physical time. Consequently
\(\rho(L-\tau)\) has the opposite one-sided convention in \(\tau\).
CBL9--11 are distributional statements, independent of point values.
For a usual càdlàg BV representative in the copy parameter, take right
limits there. At \(\tau_*=L-t_*\) corresponding to a physical information
jump, the posterior variance has the positive copy-time jump

\[
\Delta_\tau R_L^B
=(1+a(\tau_*))[\rho(t_*)-\rho(t_*-)].
\tag{CBL14}
\]

The immutable copied risk \(R_L^I\) is continuous at positive floors:
the tagged phase law is weakly continuous at deterministic times, and
convolution by the positive-copy kernels makes the colored densities
continuous in \(L^1\). The binary risk perspective is Lipschitz in those
two \(L^1\) densities. Thus there is no hidden opposite atom in CBL14.

When integrating a logarithm, use the BV chain rule on its continuous
part and the concave jump inequality
\[
\log(x+\delta+\eta)-\log(x+\eta)\le\delta/(x+\eta),
\quad \delta\ge0.
\]
Every positive atom is paid by CBL12 with denominator at least \(\eta\).
There is no assumption that the physical information measure has a
Lebesgue density.

Actual ordinary-time face values can be retained. Their difference from
the chosen copy-time representative occurs only at physical information
jumps; for the \(L\)-averaged faces these are countable null sets. If a
single such face is used, its actual one-sided defect is at most
\(2\Delta\rho\) and is included in the same physical error budget.

## 4. The canonical posterior field has the required fine and coarse faces

At each fixed deterministic \(L\), SAP's bounded-continuous estimator
argument gives
\[
\limsup_{\tau\downarrow0}r_j^I(L-\tau,\tau)\le\rho(L).
\]
Meanwhile \(\rho(L-\tau)\to\rho(L-)\). Since \(a(\tau)\to0\),
CBL7 implies the precise fine-face bound

\[
0\le\limsup_{\tau\downarrow0}R_L^B
\le\rho(L)-\rho(L-).
\tag{CBL15}
\]

The right side is zero for all but countably many \(L\). The binary
variance bounds dominate \(R_L^B\) uniformly, so reverse Fatou and
nonnegativity give

\[
\lim_{\tau\downarrow0}\int_2^3 R_L^B(\tau)\,dL=0.
\tag{CBL16}
\]

This is the actual time-diagonal limit on one fixed law. It does not
claim pointwise zero trace at an information-jump terminal time, and
does not require a uniform modulus for the measurable posterior field.

At the fixed positive coarse copy \(\tau_c\), the immutable tag masses
and the uniform stable moment bound give a structural floor for
\(r_1^I\), uniformly in \(L\in[2,3]\). Explicitly choose a fixed compact
phase ball carrying at least half of each tag's structural mass. The
positive continuous genuine-copy density has a positive minimum when
its argument ranges over a fixed observation ball minus that compact,
and it has a structural upper bound. Each observed colored density is
therefore bounded below on that observation ball; their Bayes-risk
integral has a structural positive lower bound. The additional
independent Student observation cannot reduce this risk.

Subtracting at most \(2\|\rho\|_\infty\) in CBL7 gives the uniform floor

\[
R_L^B(\tau_c)\ge c-CD,\qquad L\in[2,3].
\tag{CBL17}
\]

For small native \(D\), it is bounded below by \(c/2\). The pointwise
uniform floor, not merely a positive average risk, is used at the
coarse logarithmic face below.

Fix the native law before choosing its fine floor. With
\(\eta=\alpha^\theta\), \(0<\theta<1\), CBL16 permits a fine floor
\(\tau_0(\alpha)\) with integrated \(R_L^B(\tau_0)\le\eta^2\).
Applying the logarithmic chain inequality to CBL11--13, with the
retained negative source penalties, gives

\[
\begin{aligned}
\int_2^3\int_{\tau_0}^{\tau_c}
\frac{T_{1,L}}{R_L^B+\eta}\,d\tau\,dL
\ge{}&\theta\log(1/\alpha)-C-C D/\eta\\
&+\frac14\int_2^3\int_{\tau_0}^{\tau_c}
\frac{a f_p\mathcal D_p(P_0)+f_G\mathcal D_G(P_1)}
 {R_L^B+\eta}\,d\tau\,dL.
\end{aligned}
\tag{CBL18}
\]

As usual a structural coarse-risk floor and Jensen at the fine face
supply the logarithmic endpoints. The \(h\) clock is integrable, and
the entire physical-information error is bounded by \(CD/\eta\).
For \(D=O(\alpha)\), it vanishes for every fixed \(\theta<1\).
All ordinary faces remain in any later rectangular integration.

## 5. The new receiving estimates now use exactly this field and score

On the same actual law, OPRT gives

\[
\int\mu_t(dz)q(t,z,w)\nu(dw)dt\,
 |b^{\rm tr}(t,z+(0,w))-b(t,z)|^2
\le\rho(T)-\rho(0).
\tag{CBL19}
\]

The true birth posterior is still distinct from \(b^{\rm tr}\).
SAP applies to each genuine source and the same independent observation
used above. Its ordinary copied score is exactly \(u_j\) from CBL5.
Consequently its changed-prior refit can be compared with the retained
source square in CBL18, with the exact coefficient from SAP6 and a
physical error at most \(CD/\eta\).

This aligns the entire ordinary-posterior risk ledger with OPRT,
OPS/BWS and SAP, without a forward semimartingale assertion for \(B\)
or an Itô formula for \(b(t,z)\). It does not control arbitrary
coefficient-weighted receiving priors or authorize deletion of the
remaining signed collision current.

Exact dependencies:

- SAP, `genuine_source_square_pays_copied_prior_refit.md`,
  blob `2a1240c7a9b77a5a73c8a37586c2bc178ee65ba1`: immutable-tag OSW ledger, genuine source alignment, and terminal estimator argument.
- OPRT v2, blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`; OPS v3, blob `7490f296ef82a89051d6499fedfb818e1a974ef1`: ordinary posterior version, physical information measure and actual receiving trace.
- OSW, blob `ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171`; VSW, blob `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`: the actual unchanged-law observations, weight and retained signed-current reduction.

The exact target remains unresolved.
