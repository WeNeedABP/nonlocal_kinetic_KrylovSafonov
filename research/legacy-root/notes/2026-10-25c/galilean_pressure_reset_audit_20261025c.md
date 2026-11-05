# Independent audit of the Galilean pressure-reset construction

Date: 2026-10-25. Auditor: /root/phase_selection/audit_pas/audit_cantor.
Verdict: **NO GAP FOUND in the stated actual-law auxiliary result.**
The receiving-dependent reset has the claimed record law and uniform
spatial BV bounds. Under the explicit crossing hypothesis, its two
capped record laws have the claimed common mass. The Galilean
derivative is exact. The comparison of clock variation with actual-law
energy remains unproved, as the source expressly states.

## 1. Frozen provenance and exact scope

| Source | SHA256 | Git blob |
|---|---|---|
| galilean_pressure_reset_20261025c.md (GPR) | bf7ebf34c9a47cb27ede2dbd40ca14dabfb6e3dd030d2b2b3c926863c7dc9fd7 | a03839a80b5b99ca29e3fa4291ff651349439641 |
| pressure_weighted_reset_clock_20261025c.md (PWR) | 4aeba86bac4f7ea5c6cd689772ecbc13ded8c8e58600a07b4715c5c8f4af99de | 0d9de783ffffba648f4c92959cb9e0d07f6fe9b5 |
| pressure_weighted_reset_clock_audit_20261025c.md | c47b2a53054b06bbcaa01fbe2bce5d0a4f243f7fb67f48f2bb6cdbd258e07916 | 9ecf454595cf85bc275f370d4453c30f3b7037a0 |
| capped_reset_linear_energy_20261025c.md (CLR) | c367560d66a3fa2dd8c489fe469146ac01a8d178d21096ed65566d1d76d93f7d | 904587d099a0406943af82a1ac6e2aa88ba6ee34 |
| renewal_clock_entropy_20261025c.md (RCE) | 543b672662249ceec0c23d3d34cd4965a9cbccab422c56b6e3ee8ecee9c42a4e | 1319c5bd1ee465e2915e8779ee32d3fdd49ef451 |
| finite_reset_extremal_control_20261025b.md (FRE) | d1e46c7ae72edfe2cf05a591ba76062a8c379e0dcce386901e92bae94c08543d | 5e7d758ef83ce3e1565f6b862e2028f02dd31c29 |
| near_extremal_clock_encoding_20261025c.md (NCE) | e4cdce181d9ea201445dc85358c776033d9770f886022847b147d5ee314bf55a | f536061e8fea489b301908db4c9a60ead82e6a57 |

I read the entire GPR, final PWR, PWR audit, CLR, and FRE sources, and
RCE's compatible-marking and staged-likelihood sections. The previously
completed independent CLR audit was also consulted for its frozen
actual-law interface. The exact NCE Cauchy-wave example was read to
check the final coordinate observation. The displayed source hashes
were independently computed from the local bytes. No source,
checkpoint, or shared index was edited, and no new agents were used.

The construction requires an existing one-dimensional actual reference
law with the stipulated stopped Dynkin and marked-proposal interfaces,
forward transport \(dX_t=V_tdt\), increment-even original kernel of
order \(0<\sigma<2\), and a comparison stop \(\tau\le T\) with
\(|V_t|<R\) before stopping. A reset receives \(u\in[-r,r]\), \(r<R\).
Every receiving mark at an active reset must be admitted by the success
rule. Velocity-domain exits with this strict receiving margin satisfy
that requirement. Arbitrary receiving-mark-dependent killing does not.

This is not an existence theorem for every raw measurable martingale
problem. The added mechanism is an auxiliary finite nonnegative
perturbation and need not remain increment-even. All original jumps
continue both before and after its first reset and after a cap.

## 2. The finite addition and the receiving-biased Cox law

Set \(D=R+r\). The proposed receiving density is
\[
 j(t,x,v,u)=q\,a(t)\frac{(v-u)^2}{D^2}H(u),
 \qquad 0\le a\le1,\quad \int H=1.
\]
Before stopping, \(|v-u|\le D\), so its total rate
\[
 h_{\rm res}(t,v)
 =q\,a(t)D^{-2}\int(v-u)^2H(u)du
\]
is at most \(q\). The original lower kernel bound gives
\[
 \frac{j(t,x,v,u)}{K(t,x,v,u)}
 \le \frac{q\|H\|_\infty}{\lambda D^2}|v-u|^{3+\sigma}
 \le \frac{q\|H\|_\infty D^{1+\sigma}}{\lambda}
 =A .
\]
At the diagonal the ratio may be defined as zero. Thus the exact
finite-addition hypotheses of FRE/CLR hold with \(J=q\).

One actual independent-proposal realization, up to its first reset,
uses rate \(q\) receiving proposals with density \(H\), accepted with
probability \(a(t)(v-u)^2/D^2\). Prior to that first accepted reset,
the state follows the original process. Conditional survival along
that original path is
\[
 \xi_t=\exp\!\left[-\int_0^t h_{\rm res}(s,V_s)ds\right].
\]
The accepted receiving law at a given active state is proportional
to \((v-u)^2H(u)\), not to \(H(u)\) alone.

Applying the conditional intensity formula and using continuity of
position at a velocity reset gives exactly
\[
 \mu(dt,dy,du)
 =\frac q{D^2}a(t)H(u)
    \mathbb E\!\left[
      \xi_t(V_t-u)^2\mathbf1_{\{t<\tau\}}
                     \delta_{X_t-ut}(dy)\right]dt\,du .
\]
Predictable pre-jump velocities are understood in the intensity;
writing \(V_t\) instead of \(V_{t-}\) is immaterial in the \(dt\)
formula. The record uses the post-reset receiving velocity \(U\)
and \(Y=X_S-US\). The all-marks-admitted condition is what permits
the unfiltered receiving factor in this formula.

## 3. Shifted clipped moment and the uniform signed BV estimate

Fix \(u\in[-r,r]\), and write \(Y_t^u=X_t-ut\).
Choose \(\ell_D(z)=D\ell_1(z/D)\), with \(\ell_1\) smooth bounded,
equal to the identity on \([-1,1]\). Then
\[
 |\ell_D|\le CD,\qquad \|\ell_D''\|_\infty\le C/D.
\]
Before stopping, \(\ell_D(V_t-u)=V_t-u\).
Increment evenness and the full stable upper bound give
\[
 |L[\ell_D(\,\cdot-u)](t,X_t,V_t)|
 \le C\Lambda\left[
    D^{-1}\int_0^D w^{1-\sigma}dw
       +D\int_D^\infty w^{-1-\sigma}dw\right]
 \le C_\sigma\Lambda D^{1-\sigma}.
\]
The estimate is uniform in \(u\) and includes all large jumps.
It uses the clipped receiving test, not a moment of an exit overshoot.

For smooth \(\psi\) and compactly supported smooth \(F\), apply the
stopped formula to
\[
 \xi_t\psi(t)F(X_t-ut)\ell_D(V_t-u).
\]
The time derivative of \(F(X_t-ut)\) supplies \(-uF'\), while
transport supplies \(V_tF'\). Their sum is
\[
 \xi_t\psi(t)F'(Y_t^u)(V_t-u)\ell_D(V_t-u)
 =\xi_t\psi(t)F'(Y_t^u)(V_t-u)^2 .
\]
This verifies the exact weight defining \(M_{u,\psi}\); no unwanted
first-moment term remains.

The remaining terms are the two bounded endpoint records,
the clock derivative, the hazard term
\(-h_{\rm res}\psi\ell_D\), and \(\psi L\ell_D\).
Their signed-measure total variation is bounded by
\[
 C\left[
 D\|\psi\|_\infty+D\operatorname{TV}(\psi)
 +(qD+C_\sigma\Lambda D^{1-\sigma})\|\psi\|_1
 \right].
\]
Thus the distributional derivative \(D_yM_{u,\psi}\) is a finite
measure with that bound. Independently,
\[
 |M_{u,\psi}|(\mathbb R)\le D^2\|\psi\|_1.
\]
The terminal term uses bounded \(\ell_D(V_\tau-u)\), so an arbitrarily
large original exit jump creates no omitted endpoint moment.

To recover a density, convolve the finite signed measure
\(M_{u,\psi}\) with a compact smooth approximate identity.
The smooth convolution vanishes at both infinities, and its
supremum is bounded by one half of its derivative's total variation.
Weak convergence therefore gives a bounded density for \(M_{u,\psi}\);
lower semicontinuity of variation gives a BV density with the stated
derivative bound. This proves both GPR2.1 and GPR2.2, including signed
clock tests.

For BV \(\psi\), choose smooth approximants with uniformly controlled
supremum and variation. Their occupation measures converge in total
variation, bounded by \(D^2\|\psi_n-\psi\|_1\). The estimates pass to
the limit. Values at individual clock times do not affect the
\(dt\)-occupation measure, so no stopping-time convention for an atom
of \(D\psi\) is missing.

All constants are uniform in \(u\). A jointly measurable version of
the densities can be selected by taking a fixed sequence of these
convolutions and its almost-everywhere limit; the parameterized
occupation measures are measurable in \(u\).
Consequently the record marginal has the actual joint density
\[
 \zeta(y,u)=\frac q{D^2}H(u)m_{u,a}(y).
\]
The same argument with \(\psi=a\phi\) gives the time-tested family,
using the BV product inequality. These conclusions provide density
in \((y,u)\) after integrating time, and BV regularity in \(y\).
They do not assert a joint density in \((t,y,u)\).

## 4. Simultaneous crossing for all receiving velocities

On the asserted original-law event \(G\), for every \(u\in[-r,r]\),
\[
 Y_{t_1}^u\le X_{t_1}+rt_1<\inf I,\qquad
 Y_{t_2}^u\ge X_{t_2}-rt_2>\sup I,
\]
and \((Y_t^u)'=V_t-u\ge c_*-r>0\) almost everywhere on the leg.
The absolutely continuous path therefore crosses \(I\) monotonically.
For every Borel \(E\subset I\), including sets without interior,
the change-of-variables formula gives
\[
 \int_{t_1}^{t_2}(V_t-u)^2\mathbf1_E(Y_t^u)dt
 \ge(c_*-r)|E|.
\]
The same event and numerical lower bound work for every \(u\);
there is no \(u\)-dependent probability loss.

Since \(h_{\rm res}\le q\), one has \(\xi_t\ge e^{-qT}\).
Combining the crossing inequality, \(a\ge a_*\) on the leg, and
\(\mathbb P(G)\ge p\) yields
\[
 \zeta(y,u)\ge c_0\mathbf1_I(y)H(u),\qquad
 c_0=\frac{qe^{-qT}a_*(c_*-r)p}{D^2}.
\]
The inequality is a joint measure domination: apply the pathwise
calculation to sections of a Borel set in \((y,u)\) and use Fubini.

The finite-proposal skeleton and small-jump martingale construction
in the final PWR supports the stated crossing when the chosen
geometry contains it. Enlarging its endpoint margins by \(rt_1\)
and \(rt_2\) is precisely what the displayed Galilean endpoints
require. No universal crossing event for arbitrary cylinders follows,
and GPR correctly leaves its probability and interval to be checked
in the intended geometry. All retained small jumps remain present.

## 5. Compatible marking, likelihood cap, and deletion of records

Use the augmented reference jump measure \(K\,dw\,d\omega\), with
fresh uniform \(\omega\in[0,1]\). While the mechanism is active,
the likelihood multiplier is \(1+j/K\), independent of the current
uniform mark. Declare a jump tagged when
\[
 \omega\le j/(K+j).
\]
Under the modified law, the tagged and residual intensities are
exactly \(j\) and \(K\); under the reference law, the same tag has
intensity \(Kj/(K+j)\le j\).
The first tag is therefore a finite-rate adapted observation under
both laws. This avoids the singular construction of attaching an
external reset jump that cannot occur under the marked reference.

For the active likelihood \(\mathcal R\), the ratio bound and total
rate bound imply
\[
 \int K(j/K)^2\,dw\le Aq,\qquad
 \mathbb E_P\mathcal R_T^2\le e^{AqT}.
\]
CLR's predictable cap at \(C_{\rm cap}>1\) includes the threshold
crossing jump, and its likelihood is bounded by
\[
 B=(1+A)C_{\rm cap}.
\]
Optional sampling of the likelihood and its second moment gives
under both uncapped and capped laws
\[
 \mathbb P(\hbox{cap by }T)\le e^{AqT}/C_{\rm cap}
                  =:\varepsilon_{\rm cap}.
\]
All these are ordinary finite-addition estimates; no receiving
independence of the reset mark is required.

In the independent-driver realization of the modified law, before
the first added reset the path is exactly the original path.
Its active likelihood and cap can be evaluated from that pre-reset
history. Couple capped and uncapped versions using that same original
trajectory and the same receiving proposals. A cap reached first
disables later additions; a reset that itself triggers the cap is
retained. Until such a prior cap the observations agree exactly.
Hence
\[
 \mu^{\rm cap}\le\mu,\qquad
 \|\mu-\mu^{\rm cap}\|\le\varepsilon_{\rm cap}.
\]
This is literal deletion of successful records, stronger than an
unsupported inference from total variation alone. A post-reset
condition that the likelihood remain below the threshold would
invalidate it and could further bias the receiving mark; GPR does
not impose that condition.

## 6. Exact common-mass loss and the linear energy interface

Marginalizing records preserves the submeasure relation. Write
\(d_i=\zeta_i-\zeta_i^{\rm cap}\ge0\), so
\(\int d_i\le\varepsilon_{\rm cap}\).
Both uncapped laws dominate \(b(y,u)=c_0\mathbf1_I(y)H(u)\).
Therefore
\[
 \min(\zeta_0^{\rm cap},\zeta_1^{\rm cap})
       \ge[b-d_0-d_1]_+,
\]
and their common mass is at least
\[
 \int b-\int d_0-\int d_1
       \ge c_0|I|-2\varepsilon_{\rm cap}.
\]
The removed density may depend jointly on \(y,u\); no factorization
in \(u\) is used. For example,
\(\varepsilon_{\rm cap}\le c_0|I|/4\) leaves common mass at least
\(c_0|I|/2\), attainable with a fixed finite cap once the geometry
and reset parameters are fixed.

The same capped marked law has Radon--Nikodym derivative at most
\(B\) relative to the original augmented reference law. Under the
stated CLR interface \(G_Pf=b_f\), \(|b_f|\le\eta\),
\(0\le f\le1\), a high or low initial deficit \(\epsilon\) therefore
gives linear stopped endpoint deficits
\(\delta_C=\min(1,B(\epsilon+\eta T))\).
The first tagged reset is a permitted stopping observation on that
space, including its receiving value.

The added drift has rate at most \(q\) and nonnegative intensity:
\((J_Cf)^+\le q(1-f)\) for the high calculation and
\((J_Cf)^-\le qf\) for the low calculation.
Stopped Dynkin and the squared-test identity therefore give the
same CLR linear energy bounds with \(J=q\). Alternatively, for the
original nonnegative carré-du-champ path functional, bounded
likelihood transfers its original first-moment energy directly by
monotone truncation. No second moment of that energy is needed.
The receiving bias changes none of these sign or likelihood steps.

## 7. What the Galilean coordinate does and does not establish

For a fixed prospective horizon \(T_*\), the map
\[
 (y,u)\mapsto(y+uT_*,u)
\]
is deterministic and injective. It pushes any common record
submeasure to a common measure of the same mass. This is the
free-transport image of the reset record. The actual process after
the reset retains its original velocity noise and generally has a
different terminal distribution. No actual continuation kernel has
been replaced by this map in the proved assertions.

For a classical solution of
\(\partial_tf+v\partial_xf=Lf+h_{\rm src}\), define
\(g(t,y,u)=f(t,y+ut,u)\) on the corresponding classical domain.
The chain rule gives exactly
\[
 \partial_tg=(\partial_tf+u\partial_xf)(t,y+ut,u)
                         =(Lf+h_{\rm src})(t,y+ut,u).
\]
Backward elapsed-time comparison conventions reverse the associated
time/transport signs; the physical-time identity above is the one
printed in GPR. It is distinct from the assumed bounded residual
\(G_Pf=b_f\) along an actual comparison law. It does not assert that
\(Lf\) is bounded by that residual.

NCE's displayed Cauchy solution transforms to
\[
 g_\delta(t,y,u)
       =\tfrac12[1+e^{-k_\delta t^2/2}\cos(k_\delta y)].
\]
Its cosine phase is fixed along the Galilean ray; its amplitude
still varies. Thus the previous fixed-phase transport encoding does
not itself disprove the new proposed clock comparison.

The available energy is an expectation along actual noisy paths.
GPR proves no estimate that moves it onto the deterministic rays
\((t,y+ut,u)\). In particular unweighted Cauchy--Schwarz would
introduce \(\int K\,dw=\infty\), so it does not yield
\(|Lf|\le C\sqrt{\Gamma f}\).
Even a separately valid pointwise estimate would still require the
correct measure comparison. Any use of the classical ray identity
also requires the relevant ray segments to stay in the classical
domain; no general geometric guarantee is supplied here.

## 8. Verdict and remaining obligation

The frozen construction passes without source repair. It proves
an actual receiving-dependent reset observation, a uniform signed
BV family in the Galilean spatial coordinate, and structural
common capped record mass under the explicit crossing assumption.
The admitted-mark rule, compatible reference marking, biased
receiving density, and inclusion of the cap-triggering reset are
all handled correctly.

It proves neither joint clock-record density nor exact clock
synchronization. The common record is not an actual common-horizon
law. The stated missing lemma must compare the two clock averages
of \(g\) over that common record using near-extremal actual-law
gaps and energy while retaining residual jumps. That lemma remains
open in this source, and no target regularity conclusion follows
from the audited auxiliary result.
