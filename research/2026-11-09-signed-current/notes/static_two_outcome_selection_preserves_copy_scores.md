# Static two-outcome selection preserves copy posterior scores

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: SCE.
Status: **proved finite-cutoff experiment and exact copy derivative
interface; no full native potential asserted**.

CSM leaves adaptive preservation of its relative posterior-curvature
bound as a premise. There is a concrete static experiment in which
that premise is true: reveal both the acceptance and rejection of
a tag-independent proposal. Its common readout-dependent selection
factor cancels from the posterior. This note proves that assertion
and keeps the separate copy derivative of the experiment.

## 1. Fixed latent law, common observation, and physical mark labels

Let \((Z,I)\) have a finite common latent law, \(I\in\{0,1\}\), and
observe \(O=Z+Y_\tau\), where \(Y_\tau\) is an independent copy with
positive density \(k_\tau\). An invertible deterministic shear of
the latent variable may be included in this notation. Assume the
copy has uniform relative velocity scores
\[
|D_vk_\tau|\le C_1r^{-1}k_\tau,\qquad
|D_v^2k_\tau|\le C_2r^{-2}k_\tau .
\tag{SCE1}
\]
The genuine kinetic copy has \(r=\tau^{1/\sigma}\) in the
inherited CBR/SFC score convention. Further independent common
convolution preserves these inequalities.

Keep a measurable common physical coefficient label
\[
0\le q(z,w)\le M_0,\qquad q(z,w)=q(z,-w)
\tag{SCE2}
\]
fixed throughout the experiment. It is evaluated at the **static**
latent \(Z\). The experiment does not move \(Z\) by the accepted
mark and is not declared to be the original physical jump process.
Choose \(M\ge2M_0\). Restrict marks first to a symmetric finite
measure set \(K\), with \(\nu(K)<\infty\).

## 2. The adaptive proposal construction

Fix the readout \(o\). Given the finite previously revealed history
\(H\), choose any measurable increment-even selector
\(0\le p_H(o,w)\le1\). Proposals have total intensity
\(M p_H(o,w)\nu(dw)\). At a proposal \(w\), reveal a flag \(A\):
\[
\Pr(A=1\mid Z,w)=q(Z,w)/M,\qquad
\Pr(A=0\mid Z,w)=1-q(Z,w)/M.
\tag{SCE3}
\]
Both flags are observed. The proposal intensity is independent of
the latent phase once the readout and the previous observed history
are fixed. The acceptance probabilities need not be independent of
that latent phase. The process is nonexplosive because its rate is
at most \(M\nu(K)\).

For a specified history \(H=(s_j,w_j,A_j)_{j\le n}\), its likelihood
given \((Z=z,O=o)\) factors as
\[
\mathcal A_H(o)\mathcal F_H(z),\qquad
\mathcal F_H(z)=
 \prod_{j=1}^n q(z,w_j)^{A_j}[M-q(z,w_j)]^{1-A_j},
\tag{SCE4}
\]
\[
\mathcal A_H(o)=
 \exp\!\left[-M\int_0^s\int_Kp_{H_r}(o,w)\nu(dw)dr\right]
 \prod_{j=1}^np_{H_{s_j-}}(o,w_j).
\tag{SCE5}
\]
Lebesgue time and mark reference factors are implicit in the
history reference measure. Formula SCE4 remains valid for adaptive
selectors: once the history is specified, its selector values are
functions of \(o,H\), and not additional functions of \(z\).

If \(\mu_i\) are the two original colored latent measures, define
\[
\xi_{i,H}(o)=\int k_\tau(o-z)\mathcal F_H(z)\mu_i(dz).
\]
The history-tag joint density is
\(\mathcal A_H(o)\xi_{i,H}(o)\). Therefore its posterior is
\[
u_H(o)=\frac{\xi_{1,H}(o)}
                  {\xi_{0,H}(o)+\xi_{1,H}(o)}.
\tag{SCE6}
\]
The entire common factor SCE5 cancels. Each \(\xi_{i,H}\) is
the same copy convolution of a positive reweighted latent measure.
Consequently SCE1 holds for \(\xi_{i,H}\) with the original
constants, for every history of positive probability. An absent
color is handled by the constant posterior \(0\) or \(1\).
In particular CSM9 gives
\[
|\delta_w^2u_H|
\le C u_H(1-u_H)|w|^2/r^2,\qquad |w|\le r .
\tag{SCE7}
\]
This is an exact score-preservation statement. The *joint density*
\(\mathcal A_H\xi_{i,H}\) need not have bounded relative scores;
only its posterior is claimed to have SCE7.

## 3. Select the actual paired current

At a given \((o,H,w)\), write
\[
u=u_H,\quad U=u(1-u),\quad
\eta_i=E[q(Z,w)\mid I=i,O=o,H],
\]
\[
a=(1-u)\eta_0+u\eta_1,\quad
c=U(\eta_1-\eta_0),\quad
d=\tfrac12\delta_w^2u,\quad
e=\tfrac12\sum_\pm[u(o\pm w)-u(o)]^2 .
\]
Retain a deterministic nonnegative floor \(c_0\) and define the
same paired signed action as CSM:
\[
T=2cd-(a+c_0)e.
\tag{SCE8}
\]
The accepted and rejected incoming information gains per unit
unselected proposal reference are respectively
\[
G_+=c^2/a,\qquad G_-=c^2/(M-a),\qquad G=G_++G_- .
\tag{SCE9}
\]
Use \(G_+=0\) when \(a=0\), where also \(c=0\).
The exact hiding decomposition \(T=G_+-J\), \(J\ge0\), proves
\(T_+\le G_+\le G\). Thus the adaptive selector
\[
p_H(o,w)=T_+/G\quad(G>0),\qquad p_H=0\quad(G=0)
\tag{SCE10}
\]
is admissible and increment-even. Its selected information gain is
exactly \(p_HG=T_+\).

The two tag-conditioned intensities, expressed on the SAME observed
history, are \(p_H\eta_i\) and \(p_H(M-\eta_i)\). Their total
Hellinger intensity is
\[
\chi=p_H\{(\sqrt{\eta_1}-\sqrt{\eta_0})^2+
       (\sqrt{M-\eta_1}-\sqrt{M-\eta_0})^2\}.
\tag{SCE11}
\]
For \(0<u<1\), the elementary square-root bound gives
\[
\chi\le p_HG/U^2=T_+/U^2
 \le M_0|\delta_w^2u|/U .
\tag{SCE12}
\]
The two denominators used here are respectively bounded below
by \(a\) and \(M-a\). Also \(\chi\le2M\). Combining SCE7 and
SCE12 proves, uniformly over every adaptive history,
\[
\chi(o,H,w)\le C\min(|w|^2/r^2,1),\qquad
\int_K\chi\,d\nu\le Cr^{-\sigma}.
\tag{SCE13}
\]
The constant is independent of the finite mark cutoff.

## 4. A genuine risk floor and the learning derivative

Let \(\mathcal R=\operatorname{Risk}(I\mid O)\), and let
\(\mathcal Q(s,\tau)=\operatorname{Risk}(I\mid O,H_s)\)
for the constructed finite-cutoff experiment. Apply CSM12--14
conditionally on the initial readout \(o\), using the uniform
same-history bound SCE13. Integration in \(o\) gives
\[
e^{-Cs r^{-\sigma}}\mathcal R
 \le\mathcal Q(s,\tau)\le\mathcal R.
\tag{SCE14}
\]
Thus the static experiment has a proved coarse risk floor.
There is no unverified posterior-score premise left in this
finite-cutoff assertion.

The usual finite-rate Bayes-risk jump calculation is exact:
\[
-\partial_s\mathcal Q(s,\tau)
=E_{O,H_s}\int_K p_{H_s}G_{H_s}\,\nu(dw)
=E_{O,H_s}\int_K (T_{H_s})_+\,\nu(dw).
\tag{SCE15}
\]
In particular its right derivative at \(s=0\) is the negative
positive part of the original same-posterior paired current.
All expectations in SCE15 use the current history distribution;
it is not replaced by the original distribution for \(s>0\).

These conclusions are uniform over finite cutoffs. They do not
by themselves construct one infinite-activity adaptive history
whose finite restrictions have these laws: changing the cutoff
changes the filtering rule. An infinite-history existence or
compactness passage would require a separate argument.

## 5. Exact one-step copy derivative and the remaining work

The learning derivative SCE15 is not a copy-age derivative.
This distinction can be seen without differentiating a path law.
Put \(L=\nu(K)\), and consider one proposal with mark law \(\nu/L\).
With probability \(\theta p(o,w)\), \(0\le\theta\le1\), reveal
that mark and its acceptance/rejection flag; otherwise reveal only
the null outcome. The null-outcome probability depends on \(o\)
but not on the latent phase. This is an honest common channel.

Let \(P_i=\mu_i*k_\tau\), \(N_i=(q(\cdot,w)\mu_i)*k_\tau\),
\(B_i=MP_i-N_i\), and
\(\Phi(P_0,P_1)=P_0P_1/(P_0+P_1)\).
Define
\[
g_w(o)=M\Phi(P)-\Phi(N)-\Phi(B)
       =P(o)G_w(o)\ge0.
\tag{SCE16}
\]
The exact one-step risk is
\[
\mathcal Q_{\rm one}
=\mathcal R-\frac{\theta}{ML}
                \int_K\int p(o,w)g_w(o)\,do\,\nu(dw).
\tag{SCE17}
\]
There is no small-time remainder in this formula. Choosing SCE10
makes its subtraction the same positive current, multiplied by
\(\theta/(ML)\).

At a fixed cutoff, wherever the parameter derivatives exist, write
\(\epsilon=\theta/(ML)\). Its full copy derivative is
\[
\partial_\tau\mathcal Q_{\rm one}
=\partial_\tau\mathcal R
-\epsilon'\int pg
-\epsilon\int\{p\,\partial_\tau g+
                         g\,\partial_\tau p\}.
\tag{SCE18}
\]
Thus score preservation does not remove the selector derivative.
Freezing a policy removes only the last summand, not the observation
work \(p\,\partial_\tau g\).

For example, in a pure Gaussian velocity-copy parameter with
\(\partial_\tau P_i=\Delta_vP_i\), and the same equation for
\(N_i,B_i\), let
\[
\mathfrak d(P)=2P|\nabla_v(P_1/P)|^2 .
\]
The perspective heat identity gives exactly
\[
\partial_\tau g
=\Delta_vg+
 M\mathfrak d(P)-\mathfrak d(N)-\mathfrak d(B).
\tag{SCE19}
\]
For a smooth fixed policy, the integrated first term in
\(\int p\partial_\tau g\) is
\[
\int p\,\Delta_vg=\int g\,\Delta_vp .
\tag{SCE20}
\]
For a merely measurable selector it is instead kept as
\(\int p\,\Delta_vg\); no nonexistent selector derivative is
assumed. The remaining three Dirichlet terms in SCE19 have their
written signs and use three different posterior populations.
They cannot all be replaced by the original physical negative
square without an additional estimate.

## 6. Native scope

SCE supplies a nonnegative static risk bounded above and below by
the original risk, a uniform information clock, and an exactly
aligned learning derivative. Its positive score result uses the
two-outcome proposal convention essentially: suppressing the
rejection flag changes the no-event likelihood and loses the
factorization SCE4--6.

To use it in CRP/FPRC one must still match a derivative in the
native physical/copy rectangle. At minimum this requires paying
SCE18--20, the movement of any mark cutoff and learning length,
and any change from the static coefficient label \(q(Z,w)\) to
the true physical trajectory. No such payment is inferred from
SCE14 or SCE15 alone.

Sources: CSM, "curvature_selected_mark_information_clock.md";
CBR/SFC score sources cited there; PMN and TCM in this window.
The new content is the two-outcome adaptive factorization,
unconditional finite-cutoff history score bound, exact learning
current, and the explicit one-step copy derivative.
