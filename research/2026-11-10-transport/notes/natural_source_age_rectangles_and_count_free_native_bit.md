# Natural-source age rectangles and one count-free native bit

Date: 2026-11-10 UTC. Author: `/root/repository_recovery`.
Abbreviation: **NRR**.
Status: **written auxiliary derivation; independent audit requested**.

The exact target remains unresolved. This note supplies quantitative
chronology for an actual repeated-source route. It does not prove spatial
minorization, absolute continuity, or an estimate of RPT11/ERN9.

The new input relative to ASR's compact incoming source is RPT's globally
positive natural multiplier. It makes the weighted next-source density obey
a scalar differential inequality, even after conditioning on no earlier
source. All intervening unmarked jumps remain. A second improvement uses the
actual product posterior to pay one spatial classifier at **all** events of
this global source, without an incoming velocity cutoff.

## 1. Original law and an actual natural product channel

Let the already supplied common kinetic Hunt family have generator

\[
 A_t=v\cdot\nabla_x+L_{q_t},\qquad
 L_{q_t}f(x,v)=\frac12\int\delta_w^{2,v}f(x,v)
                   q(t,x,v,w)|w|^{-d-\sigma}\,dw,
\]

where \(0<\sigma<2\), \(q(t,x,v,w)=q(t,x,v,-w)\), and
\(\lambda\le q\le\Lambda\). This is the same conservative continuation
and true-exit convention used in DCA/RPT, not a new existence or uniqueness
assertion for the target. Its native allowance \(D\) already includes the
required true exits. The statements below hold on a fixed prefix of this
given family.

Fix normalized

\[
 r(v)=c_{d,\sigma}\langle v\rangle^{-d-\sigma},
 \quad \kappa(v)=\varepsilon r(v),
 \quad Jf(x,v)=\kappa(v)\int r(y)f(x,y)\,dy.
 \tag{NRR1}
\]

Choose the fixed \(\varepsilon>0\) so that \(\kappa(v)r(y)dy\)
is a genuine subchannel of the original lower row, reserving any other
fixed channels already in use. Mark this channel on actual jumps.
The total marked rate is \(\kappa(v)\le\kappa_*<\infty\).
The receiving velocity at each marked event is an independent draw from
\(r\), conditional on the pre-event record and its time and position.

RPT4, with the full original even row, gives a structural \(C_\kappa\)
such that

\[
 |L_{q_t}\kappa(x,v)|\le C_\kappa\kappa(v).
 \tag{NRR2}
\]

This estimate retains the complete receiving tails. In particular no
evenness of the source-subtracted jump row is used anywhere below.
Set

\[
 a_*:=\int r(v)\kappa(v)\,dv>0,
 \qquad C_*:=C_\kappa+a_*.
 \tag{NRR3}
\]

## 2. The killed generator is \(A-J\), not \(A-\kappa\)

Starting at time \(t\), let \(S\) be the first marked event after \(t\),
and define the sub-Markov transition

\[
 \widehat Q_{t,t+h}f(z)
   =\mathbb E_{t,z}[1_{\{S>t+h\}}f(Z_{t+h})].
 \tag{NRR4}
\]

This is bookkeeping for the genuine first source. It retains every other
original jump; it is not the full process weighted by
\(\exp(-\int\kappa(V_r)dr)\). Its killed generator is precisely

\[
 A_t-J.
 \tag{NRR5}
\]

Indeed the conservative marked component is \(J-\kappa\,\mathrm{Id}\).
Removing that component gives the conservative unmarked generator
\(A_t-J+\kappa\,\mathrm{Id}\), and killing at the removed event rate
then subtracts \(\kappa\,\mathrm{Id}\). Equivalently, apply the stopped
jump formula directly to \(1_{\{S>t+h\}}f(Z_{t+h})\).
This distinction matters because

\[
 J\kappa=a_*\kappa,
 \tag{NRR6}
\]

whereas multiplication by \(\kappa\) would give \(\kappa^2\).

Let \(\eta\) be any fixed receiving velocity probability for which
\(a_\eta:=\int\kappa\,d\eta>0\), and start from
\(\delta_x\otimes\eta\). Define

\[
 a_{t,x}^{\eta}(h)
  :=(\delta_x\otimes\eta)\widehat Q_{t,t+h}\kappa.
 \tag{NRR7}
\]

Since \(\kappa\), \(L_q\kappa\), and \(J\kappa\) are bounded,
the stopped Dynkin identity makes this function absolutely continuous,
with

\[
 \frac{d}{dh}a_{t,x}^{\eta}(h)
  =(\delta_x\otimes\eta)\widehat Q_{t,t+h}
          (L_{q_{t+h}}\kappa-a_*\kappa)
 \quad\text{for a.e. }h.
 \tag{NRR8}
\]

The equality is an evolution identity under the given common law; no
coefficient derivative occurs. From NRR2 and Gronwall,

\[
 \boxed{\quad
 a_\eta e^{-(C_\kappa+a_*)h}
 \le a_{t,x}^{\eta}(h)
 \le a_\eta e^{(C_\kappa-a_*)h}.
 \quad}
 \tag{NRR9}
\]

Also \(a_{t,x}^{\eta}(h)\le\kappa_*\), directly from NRR7.
These constants do not depend on \(t,x\), a coefficient modulus, or a
small-jump cutoff. At a natural product birth, \(a_\eta=a_*\).

## 3. Exact next-source kernel and positive age rectangles

Compensation up to the first marked event gives the spatial measure kernel

\[
 \mathcal R_{t,h}^{\eta}(x,dy)
  :=\int\eta(dv)\widehat Q_{t,t+h}
                   ((x,v),d(y,w))\kappa(w).
 \tag{NRR10}
\]

The complete postsource law is

\[
 \mathbb P_{t,\delta_x\otimes\eta}
   (S-t\in dh,X_S\in dy,V_S\in dv')
   =dh\,\mathcal R_{t,h}^{\eta}(x,dy)r(v')\,dv'.
 \tag{NRR11}
\]

The formula holds before the retained horizon; any no-further-source cap
remains a separate true terminal record as in ASR. It must not be replaced
by a common cemetery symbol. NRR9 says

\[
 \mathcal R_{t,h}^{\eta}(x,\mathbb R^d)
    \ge a_\eta e^{-C_*h}.
 \tag{NRR12}
\]

This is a lower bound for **total spatial mass**, not a lower density in
\(y\). That distinction is the surviving issue.

Suppose an actual initial selected birth has density
\(B_{s,i}(dx,dv)=F_{s,i}(dx)r_0(v)dv\) on a common strip
\(a<s<b\), with \(F_{s,i}(\mathbb R^d)\ge p_*>0\) for both tags
and a.e. \(s\). The first birth may be DCA's different reserved source.
Put \(a_0=\int r_0\kappa>0\). After this birth, take the next \(n\)
events of the fixed natural source, retaining all intervening jumps.
Write their successive elapsed ages as \(h_1,\ldots,h_n\).
At every fixed age tuple with \(b+\sum_jh_j<T\), the exact spatial
postsource measure of tag \(i\) is

\[
 F_{s,i}\mathcal R_{s,h_1}^{r_0}
       \mathcal R_{s+h_1,h_2}^{r}\cdots
       \mathcal R_{s+h_1+\cdots+h_{n-1},h_n}^{r},
 \tag{NRR13}
\]

and its final receiving velocity is independently \(r\). The equality
means a density with respect to \(ds\,dh_1\cdots dh_n\), not a
positive-probability claim for one exact age tuple. Iterated NRR12 gives

\[
 \boxed{\quad
 \operatorname{mass}_i(s,h_1,\ldots,h_n)
 \ge p_*a_0a_*^{n-1}
          e^{-C_*\sum_jh_j}.
 \quad}
 \tag{NRR14}
\]

Hence any fixed rectangle \(h_j\in[\ell_j,u_j]\), with
\(0<\ell_j<u_j\) and \(b+\sum_j u_j<T\), has positive structural
mass for each color. The displayed lower bound integrates to

\[
 p_*a_0a_*^{n-1}\prod_{j=1}^n
      \int_{\ell_j}^{u_j}e^{-C_*h}\,dh
 \tag{NRR15}
\]

per unit \(s\). No event of excluding all small jumps appears, so
there is no \(e^{-C\epsilon^{-\sigma}}\) loss. This is an actual
finite-horizon, full-row construction. The density upper bound
\(\operatorname{mass}_i\le\kappa_*^nF_{s,i}(1)\) follows separately
from \(\mathcal R_{t,h}^{\eta}1\le\kappa_*\).

## 4. One global spatial classifier controls every source event

Let \(\mu_t\) be the original tagged law, \(I\in\{0,1\}\) its
immutable tag, and \(b(t,z)=\mathbb E[I\mid Z_t=z]\) its ordinary
canonical posterior. Assume the native hypotheses

\[
 \rho(t):=\mathbb E[b(t,Z_t)(1-b(t,Z_t))]\le D,
 \qquad \int_0^T D_J(t)\,dt\le D,
 \tag{NRR16}
\]

where \(D_J\) is the actual receiving square of this single genuine
channel, with the canonical receiving version \(b^{\rm tr}\).
These follow from the same original full-row budget used by ASR/RPT.

Set

\[
 m_{t,i}(dx)=\int\kappa(v)\mu_{t,i}(dx,dv),
 \qquad \beta(t,x)=\frac{dm_{t,1}}{d(m_{t,0}+m_{t,1})}(x).
 \tag{NRR17}
\]

Choose its jointly measurable version, defined arbitrarily on null
sections. The genuine receiving measure is
\(N_{t,i}=m_{t,i}(dx)r(v')dv'\), whose posterior is exactly
\(\beta(t,x)\). The RPT conditional-variance decomposition gives

\[
 r(N_t)
   =r(\mu_t\kappa)+\int\kappa(v)|b(t,x,v)-\beta(t,x)|^2\,d\mu_t
   \le\kappa_*\rho(t)+D_J(t).
 \tag{NRR18}
\]

In particular the true receiver is used in proving this estimate;
no posterior value is assigned freely off the incoming law.
Define the one deterministic spatial classifier
\(\chi(t,x)=1_{\{\beta(t,x)\ge1/2\}}\).
For **all** marked natural-source events \(S_j\le T\), compensation,
\(1_{\{I\ne\chi\}}\le4|I-\beta|^2\), and NRR18 yield

\[
 \boxed{\quad
 \mathbb E\sum_{S_j\le T}1_{\{I\ne\chi(S_j,X_{S_j})\}}
   \le4\int_0^T r(N_t)\,dt
   \le4(\kappa_*T+1)D.
 \quad}
 \tag{NRR19}
\]

The total event count is finite by the bounded marked rate. Crucially,
its expectation is not multiplied into a stopping-time error. The
source event keeps the predictable time and position, so the classifier
is legal for compensation. This proof needs no compact incoming
velocity restriction and no ordinary velocity moment.

Every selected endpoint in NRR13 is one of these actual events. For
each fixed \(n\), its selected finite measure therefore has risk at
most the right side of NRR19, even if the birth time and all preceding
source ages are observed. The classifier uses their actual terminal
time and position and ignores any other labels. Restricting to an age
rectangle only decreases the nonnegative error. This statement is
integrated in the age parameters, not a pointwise risk bound at every
age tuple.

## 5. What this does and does not settle

NRR14--15 remove a quantitative chronology problem from a two-source
or fixed finite-source attempt: both native colors have a structural
mass on the same prescribed positive-age rectangles, under the full
original dynamics. NRR19 supplies a single classifier with a vanishing
total error on those same actual records.

A sufficient remaining spatial assertion would be a lower conductance
bound for the exact composed kernels in NRR13, with the actual terminal
time retained and the same Borel classifier \(\chi\). For example a
uniform common spatial minorant for the two color measures on a set of
age parameters of positive measure would contradict NRR19 and NRR14
when \(D\to0\). No such minorant has been derived here.

Neither NRR12 nor the independent final receiving velocity gives it:
the former controls only the total mass of a spatial transition and
the latter acts after the position has already been chosen. The
intervening spatial measure is still \(\mathcal R\), not a free-flight
pushforward. Uniform source age density is therefore not advertised
as spatial regularity or target closure.

The precise next executable test is to estimate a time-retaining
spatial conductance of the **two exact killed-source kernels**
\(\mathcal R^{r_0}_{s,h_1}\mathcal R^r_{s+h_1,h_2}\), using NRR2
without substituting a free-flight middle leg. All age parameters
can now be kept in fixed positive intervals before the native limit.

## Sources and scope of the preceding audit search

- RPT, `research/2026-11-09-signed-current/notes/refreshed_product_risk_relative_collision_and_transport_ledger.md`,
  blob `5aacd0b9148bc27869f1a364911f2effb49a4aeb`; matching audit
  `audits/native_audit_refreshed_product_risk.md`,
  blob `3637061424e3d03b9d75c192cb5279fc5689d13f`. Read in full;
  NRR uses its natural-tail estimate and receiving variance identity.
- ASR, `research/2026-11-09-signed-current/notes/actual_product_source_renewal_and_native_conductance.md`,
  blob `1eeeb144c7952306654a2a108172302157545fc4`; matching audit
  `audits/coefficient_audit_actual_product_source_renewal.md`,
  blob `51c6e592c5e76f8904814dac96bda2545cf635e1`. The actual common
  renewal kernel, all-event classifier idea, and retained true cap are
  inherited; NRR does not claim that these mechanisms are new.
- DCA, `research/2026-11-09-signed-current/notes/deterministic_first_source_ages_and_paid_copy_faces.md`,
  blob `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`; consulted for the
  exact first-source product and per-color birth-strip hypotheses.
- RPC, `research/legacy-root/notes/2026-10-26b/renewal_product_source_compactness_test_20261026b.md`,
  blob `47abea8f02a188dbb8a99ff4a13d7c4e6218a51b`, and TJM,
  `research/2026-11-03-window/alternative_three_jump_cutoff_minorization.md`,
  blob `2b23e39bb4fc67bd85f311c12bf68ad65673ec8c`, were read to avoid
  repeating a source-only compactness assertion or omitting the
  cutoff-dependent holding factor. Their stated limitations remain.

This is a source-renewal auxiliary theorem for the supplied native
common law. It neither asserts an all-class transition density theorem
nor refutes the exact classical Hölder target.
