# Unweighted ballistic projection: native faces and an exact scalar current

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **BPS**.
Status: written auxiliary derivation; independent audit requested.
The target in docs/research/TARGET.md is unchanged and remains unresolved.

This replaces the weighted refreshed phase observation by an unweighted
spatial observation of the same actual first-source cohort. The physical
flight cancels before expectation. Both native faces survive. The remaining
current lives in \(d\) spatial dimensions and has an even globally
stable-comparable conditional row, but its coefficient covariance is still
present. No scalar Markov closure or terminal-density theorem is assumed.

The parent independently proposed the scalar projection after the author
derived the transported-refresh identity. The removal of the incoming
multiplier below is a further use of the native receiving energy and an
ordinary velocity tail bound.

## 1. Exact inputs and fixed parameters

Use the DCA/NDC actual cohort
\[
 M_c(ds,dx,dv,di)=1_{(a,b)}(s)\,ds\,
      (B_{s,i}Q_{s,s+c})(dx,dv),\qquad 0\le c\le A,
\]
with immutable \(i\in\{0,1\}\), observed birth coordinate \(s\), total mass
at most one, and the same full original Hunt continuation. The physical
row is increment-even and satisfies \(\lambda\le q\le\Lambda\) against
\(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\).
There is no change of law, source-time clock, or tag.

Let \(b_c(s,x,v)\) be the ordinary posterior with its canonical receiving
version. The native inputs used here are
\[
 r(M_c)\le4D,\qquad
 \int_0^A\int M_c\int q(s+c,x,v,w)
       |b_c^{\rm tr}(s,x,v+w)-b_c(s,x,v)|^2\,\nu(dw)\,dc\le D.
 \tag{BPS1}
\]
True-exit errors have their original place inside \(D\). The physical
continuation still has the full stable upper bound.

The genuine birth has product form
\(B_{s,i}(dx,dv)=m_{s,i}(dx)r_b(v)\,dv\), where the fixed receiver
\(r_b\) is a positive continuous Student probability density and
\[
 r_b(v)\le C_b\langle v\rangle^{-d-\sigma}.
 \tag{BPS2}
\]
Its per-color spatial masses and moments are the DCA coarse-face inputs,
separately for almost every \(s\) in one fixed birth strip. In particular,
there are fixed \(m_0,M_\beta>0\) with
\[
 m_{s,i}(\mathbb R^d)\ge m_0,\qquad
 \int |x|^\beta\,dm_{s,i}(x)\le M_\beta.
 \tag{BPS3}
\]
It suffices to choose any fixed \(0<\beta<\min(1,\sigma)\).
All constants and the interval \(L\in[L_0,2L_0]\), \(2L_0\le A\), are
chosen before \(D\) tends to zero.

## 2. Native smallness of the full spatial marginal

Write \(m_c=\pi_x M_c\), retaining \(s,i\), and let
\(m_c^R=\pi_x(1_{\{|v|\le R\}}M_c)\), \(R\ge1\).
From (BPS2),
\[
 \sup_{|v|\le R,\ v'\ne v}|v'-v|^{d+\sigma}r_b(v')
       \le C(1+R)^{d+\sigma}.
\]
Consequently the finite product channel
\[
 J_R F(x,v)=\epsilon_R 1_{\{|v|\le R\}}
             \int r_b(v')F(x,v')\,dv',
 \qquad \epsilon_R=c(1+R)^{-d-\sigma},
 \tag{BPS4}
\]
is dominated by the original physical jump kernel. Its receiving values
are therefore the ones already legal in (BPS1). This is an estimate of
one marked part of the existing compensator, not a replacement dynamics.

At fixed \(c,s,x\), refresh the velocity independently with \(r_b\), retaining
the true incoming label. Its optimal risk when only \(s,x\) is observed is
precisely \(r(m_c^R)\). Testing that refreshed label by \(b_c^{\rm tr}(s,x,v')\)
and conditioning first at the true incoming state gives
\[
 r(m_c^R)
 \le r(M_c)+
 \int_{|v|\le R}M_c(ds,dx,dv)\int r_b(v')
        |b_c^{\rm tr}(s,x,v')-b_c(s,x,v)|^2\,dv'.
 \tag{BPS5}
\]
The cross term is zero under the incoming ordinary posterior. Integrating
and using (BPS1),(BPS4),
\[
 \int_0^A r(m_c^R)\,dc
 \le 4AD+C(1+R)^{d+\sigma}D.
 \tag{BPS6}
\]

For completeness the same-cohort velocity moment is uniform:
\[
 \sup_{0\le c\le A}\int |v|^\beta\,dM_c\le C_\beta.
 \tag{BPS7}
\]
The birth receiver has a finite \(\beta\)-moment by (BPS2). For the
continuation, exclude marks larger than \(r/2\), whose expected number
on an interval of length \(t\) is at most \(Ct r^{-\sigma}\), and apply
Doob to the remaining compensated velocity martingale, whose bracket
is at most \(Ct r^{2-\sigma}\). Evenness cancels the annular drift.
Thus the conditional maximal tail is at most
\(\min(1,Ct r^{-\sigma})\); integration gives a finite \(\beta\)-moment
for every \(\beta<\sigma\). No actual first moment is used.

An estimator optimal for \(m_c^R\), filled arbitrarily where that measure
vanishes, has squared loss at most one on the removed tail. Therefore
\[
 r(m_c)\le r(m_c^R)+M_c(|v|>R).
\]
Combining (BPS6),(BPS7) gives
\[
 \boxed{\quad
 \int_0^A r(\pi_xM_c)\,dc
       \le C\{R^{d+\sigma}D+R^{-\beta}\}.
 \quad}
 \tag{BPS8}
\]
For \(0<D\le1\), choose \(R=D^{-1/(d+\sigma+\beta)}\). Then
\[
 \boxed{\quad
 \int_0^A r(\pi_xM_c)\,dc\le C D^\theta,\qquad
 \theta=\frac{\beta}{d+\sigma+\beta}>0.
 \quad}
 \tag{BPS9}
\]
For \(D=0\), first keep \(R\) fixed in (BPS8), then let \(R\) increase.
The spatial marginal is unweighted; no small or vanishing source mass is
divided out. Formula (BPS9) also makes explicit why a globally decaying
incoming multiplier is unnecessary for this particular observation.

## 3. The scalar observation and cancellation of flight

Fix \(0<A_0<\lambda\). Let \(p_t\) be the isotropic stable probability
semigroup with generator \(L_\nu\) in the stated normalization, and put
\[
 h(\tau)=\frac{A_0\tau^{1+\sigma}}{1+\sigma},\qquad
 (\mathcal H_\tau\phi)(x,v)
        =(p_{h(\tau)}*\phi)(x+\tau v).
 \tag{BPS10}
\]
The observation retains \(s\), and its output has only \(d\) spatial
coordinates. For \(c=L-\tau\), set
\[
 P_L(\tau)=M_{L-\tau}\mathcal H_\tau,\quad
 u_L(\tau,s,y)=\frac{(P_L)_1}{P_L},\quad
 \mathcal R_L(\tau)=r(P_L(\tau)).
 \tag{BPS11}
\]

On the actual path parametrized by elapsed age \(c\), put
\(Y_c^L=X_{s+c}+(L-c)V_{s+c}\). The semimartingale product rule gives
\[
 dY_c^L=(L-c)\,dV_{s+c}.
 \tag{BPS12}
\]
The two finite-variation transport terms cancel pathwise. This identity
is used before expectation, including when \(\sigma\le1\) and no velocity
first moment exists. The jump measure of \(Y^L\), conditional on the
full actual filtration, is the pushforward of the original measure
under \(w\mapsto (L-c)w\). Its generator on bounded \(C^2\) spatial tests is
\[
 \int [\phi(Y_c^L+(L-c)w)-\phi(Y_c^L)]
                q(s+c,X_{s+c},V_{s+c},w)\,\nu(dw),
 \tag{BPS13}
\]
with symmetric principal value.

In particular the conditional mark density is globally stable-comparable
and increment-even at every \(c<L\), with prefactor \((L-c)^\sigma\).
There is no Doob ratio and no reaction term.

## 4. Both native faces for the same scalar risk

As \(\tau\downarrow0\), \(X_{s+L-\tau}+\tau V_{s+L-\tau}\)
converges in probability to \(X_{s+L}\), and the independent stable
observation tends to zero. Approximate an optimal spatial estimator by
bounded continuous functions of \((s,x)\), exactly as in DCA's fine-face
argument. This gives, for almost every \(L\),
\[
 \limsup_{\tau\downarrow0}\mathcal R_L(\tau)
       \le r(\pi_xM_L),\qquad
 \int_{L_0}^{2L_0}r(\pi_xM_L)\,dL\le C D^\theta.
 \tag{BPS14}
\]
Weak convergence is used only for this upper bound, not to assert equality
of Bayes risks.

At the coarse end, positive stable convolution and path continuity at the
true source give total-variation convergence
\[
 \lim_{\tau\uparrow L}\mathcal R_L(\tau)
     =r(B\mathcal H_L).
 \tag{BPS15}
\]
The position \(X+LV\) at birth has, on each color and birth-time fiber,
the density
\[
 f_{s,i,L}(y)=\int L^{-d}r_b((y-x)/L)\,dm_{s,i}(x).
\]
By (BPS3), choose one fixed ball containing at least \(m_0/2\) of each
source color. Positivity and continuity of the fixed Student on the
resulting compact set give a common positive lower bound for
\(f_{s,i,L}\) on one fixed output ball, uniformly in
\(L\in[L_0,2L_0]\). Hence their homogeneous binary risk has a fixed
positive lower bound. Additional independent convolution cannot reduce
risk. Thus
\[
 \boxed{\quad r(B\mathcal H_L)\ge c_0>0,
                  \quad L_0\le L\le2L_0.\quad}
 \tag{BPS16}
\]
The entire physical characteristic lies inside the original buffered
horizon. No terminal cap, artificial killing, or last-source atom is
introduced.

## 5. Exact full scalar current

For the actual conditional expectations under (BPS11), define
\[
 \bar q_L(\tau,s,y,j)
 =E[q(s+L-\tau,X,V,j/\tau)\mid s,O=y],
\]
\[
 c_L(\tau,s,y,j)
 =\operatorname{Cov}(I,q(s+L-\tau,X,V,j/\tau)\mid s,O=y).
 \tag{BPS17}
\]
They retain the original coefficient on the actual latent state.
Both are even in \(j\), and
\(\lambda\le\bar q_L\le\Lambda\).
Let \(\Delta_j u(s,y)=u(s,y+j)-u(s,y)\).

The generator identity (BPS12), the derivative
\(h'(\tau)=A_0\tau^\sigma\), and the homogeneous Brier perspective rule
give
\[
 \boxed{\quad
 \frac{d}{d\tau}\mathcal R_L(\tau)
 =\tau^\sigma\int P_L(\tau)(ds,dy)\int
 \left\{2c_L(\tau,s,y,j)\Delta_j u_L
      -[\bar q_L(\tau,s,y,j)-A_0]|\Delta_j u_L|^2\right\}\nu(dj).
 \quad}
 \tag{BPS18}
\]
The linear term is paired in \(j,-j\), and the full negative square has
coefficient at least \(\lambda-A_0>0\).

At every positive \(\tau\)-floor this is an ordinary \(L^1\) chain rule.
Indeed symmetric second differences of the stable density have
\(L^1\) norm bounded by
\(C\min(1,|j|^2h^{-2/\sigma})\). Integrating against \(\nu\) gives
\(Ch^{-1}\), so the density evolution has locally integrable
\(L^1\) norm \(C\tau^\sigma h(\tau)^{-1}=C/\tau\).
One can first use symmetric mark cutoffs and then this common majorant.
The familiar first and second relative spatial score bounds for the
positive stable density also make the paired linear term and negative
square finite at each positive floor. No derivative of \(q\), of a
spatial marginal, or of a hidden-velocity conditional law is taken.

This is a \(d\)-dimensional elliptic-looking current, rather than the
\(2d\)-dimensional kinetic copied current. It is still a full signed
current, not an estimate.

## 6. What has and has not been removed

The crude relative-score estimate gives only
\[
 (\mathcal R_L')_+\le \frac C\tau\mathcal R_L.
 \tag{BPS19}
\]
The scale of the scalar stable copy is
\(h(\tau)^{1/\sigma}\asymp\tau^{1+1/\sigma}\); the prefactor
\(\tau^\sigma\) in (BPS18) leaves precisely the critical inverse-age
clock. Thus dimension reduction alone does not produce an integrable
clock.

If the complete right side of (BPS18) admitted a linear/Osgood estimate
with uniformly integrable clocks and an age-averaged positive error
tending to zero, NOC's proof would apply verbatim, with fine mass
\(CD^\theta\) in place of DCA's fine mass. This is a conditional
closing implication, not an established current estimate.

A projected *common scalar Markov generator* does not follow from
(BPS13). Conditioning its latent coefficient on the scalar state can
produce different effective rows for the two labels, because velocity
was discarded. The conditional covariance in (BPS18) is exactly the
term that records this distinction.

Nor does stable comparability alone imply a uniformly positive
Lebesgue density at an arbitrarily prescribed terminal time. The archive
contains actual scalar terminal-singularity constructions and focal
kinetic lifts. Their scopes do not include the full native classical
package used here, so they do not refute (BPS1)--(BPS16) or the target.
They do exclude replacing the missing current estimate by an unproved
generic terminal-density inference.

## 7. Exact source map and next test

Inputs inspected:
- DCA, research/2026-11-09-signed-current/notes/deterministic_first_source_ages_and_paid_copy_faces.md,
  blob e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.
- NDC, research/2026-11-09-signed-current/notes/natural_student_all_order_deterministic_characteristic.md,
  blob 8051538753ced208baf029f70db0987ca50bc181.
- CFR, research/2026-11-09-signed-current/notes/native_small_colored_flux_and_reaction_defects.md,
  blob 02185e35f4e597933a3e33d227b5e1d211bf8cdb, for the source-alignment
  interface; BPS5--9 give the unweighted truncation/moment version.
- NOC, research/2026-11-09-signed-current/notes/native_characteristic_osgood_closing_criterion.md,
  blob 560e5bbde0ca2be5cb3c47d942c5b3647661ec6f, for the conditional scalar
  comparison once an integrable full-current bound exists.
- STC, research/2026-11-01-window/lower_activity_stable_singular_terminal_construction.md,
  blob 2f8cbf2760559d6748103b552b29e356fe60413d.
- CST, research/2026-11-01-window/stable_diagnostic_common_singular_terminal_kernel.md,
  blob c728c80f9703dc81d8cc67c0ff11a2c7fb067103.
- FTS, research/2026-11-03-evening/comm_focal_terminal_spatial_singularity.md,
  blob cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a.

The last three are warning examples only. Their own constructions and
matching audits must be consulted before using any stronger conclusion;
no new re-audit of those long constructions is claimed here.

Next executable task: estimate the covariance in (BPS18) using the full
fixed-horizon native structure, or prove a scalar occupation/communication
statement that retains the common actual phase law and its hidden
velocity. A theorem for two arbitrary projected label-dependent kernels,
or a fixed-terminal density claim, is an extra premise until justified.


## Version record

Version 1, blob 0d01301a79d55b644520886e69cdf4b98cdc819e, is preserved in
../versions/unweighted_ballistic_projection_native_faces_and_scalar_current_v1.md.
Root requested the explicit positive continuous Student premise used by the
compact coarse-density lower bound. The current version states it in Section 1;
it is the receiver already supplied by DCA. No formula or current estimate changed.
