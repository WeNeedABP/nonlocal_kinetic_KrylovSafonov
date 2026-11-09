# The positive segment tensor is a genuine marked receiver source

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint, with the all-dimensional radial Jacobian suggested and independently checked with /root.
Abbreviation: SSR.
Status: **auxiliary exact actual-law realization and native fidelity estimate; independent audit requested.**
The unrestricted target remains unresolved.

## 1. Scope and frozen inputs

Fix \(d\ge1\), \(0<\sigma<2\), and a conservative actual kinetic law with \(X'=V\), immutable initial tag \(I\), and predictable increment-even jump density
\[
 K_s(w)=k_s(w)|w|^{-d-\sigma},\qquad
 \lambda\le k_s(w)\le\Lambda .
\]
The row may retain the full past and the tag. No state-only generator or Markov uniqueness is assumed. The symmetric-truncation drift is zero, and there is no continuous velocity martingale. All source marks below are obtained by thinning these SAME actual jumps. Their actual postjump futures are retained.

The exact inputs read for this note are JSF, notes/exact_positive_jump_segment_flux.md, blob e0188708ab2e323db9494e2faa0de5e1eea961cf; CAP, notes/copy_aligned_positive_age_kernel_clock_and_transfer.md, blob 8d7628339d889c1fb8b759d78be4474338b9de7e; and RTC, notes/raw_tsc_cohort_decoder_and_copy_current_gate.md, blob 63823e2abd360d50e506a018ab3124928fd72626. JSF's scalar full-tail formula is recovered NAE2, as recorded separately in scalar_full_flux_recovered_nae_provenance.md, blob fa7d85c5cd656d38bfe79bcaebbae8b0899823d9. The present construction uses the FINITE tensor and works in all dimensions and all orders.

The goal is a faithful source interpretation of that tensor. A Brownian local realization is not imposed. The source construction and all estimates through Section 5 are process-level statements. Section 6 adds the exact raw TSC profile hypotheses.

## 2. The radial receiver kernel and its domination

Fix ONE radius \(R>0\). For \(z=re\ne0\), with \(r=|z|\) and \(|e|=1\), put
\[
 B_R(s,z)=\mathbf1_{\{r<R\}}r^{1-d}
       \int_r^R(q-r)q^{-1-\sigma}k_s(qe)\,dq .
 \tag{SSR1}
\]
It is predictable, nonnegative and even in \(z\). The scalar measure with density \(B_R\) is the trace receiver kernel of JSF's tensor; its matrix kernel is
\[
                    (e\otimes e)B_R(s,z)\,dz .
 \tag{SSR2}
\]
To verify the Jacobian, set \(z=\theta w\) in
\[
 \int_{|w|\le R}\int_0^1
     (1-\theta)(w\otimes w)F(V+\theta w)
                       k_s(w)\,d\theta\,|w|^{-d-\sigma}dw .
\]
The density at \(z\) is
\[
 (e\otimes e)r^{2-d-\sigma}
       \int_{r/R}^1(1-\theta)\theta^{\sigma-2}k_s(z/\theta)d\theta .
\]
The substitution \(q=r/\theta\) gives precisely (SSR1)--(SSR2). This also verifies the sphere factor in the total mass:
\[
 \begin{aligned}
 m_R(s)&:=\int B_R(s,z)\,dz\\
 &=\frac12\int_{S^{d-1}}\int_0^R
                  q^{1-\sigma}k_s(qe)\,dq\,de,\\
 \frac{\lambda |S^{d-1}|}{2(2-\sigma)}R^{2-\sigma}
 &\le m_R(s)\le
 \frac{\Lambda |S^{d-1}|}{2(2-\sigma)}R^{2-\sigma}.
 \end{aligned}                                                    \tag{SSR3}
\]

There is a simple pointwise domination, valid at EVERY order:
\[
 \begin{aligned}
 |z|^{d+\sigma}B_R(s,z)
 &=r^{1+\sigma}\int_r^R(q-r)q^{-1-\sigma}k_s(qe)\,dq\\
 &\le\frac{\Lambda}{2}(R-r)^2
 \le\frac{\Lambda}{2}R^2 .
 \end{aligned}                                                    \tag{SSR4}
\]
Set
\[
 \gamma=\lambda/\Lambda,\qquad
 c_R(s,z)=\gamma R^{-2}B_R(s,z).
 \tag{SSR5}
\]
Then \(0\le c_R(s,z)\le K_s(z)/2\). Thus \(c_R\,dz\,ds\) is a genuine finite even source channel of the actual jump measure, implemented by fresh thinning. Its predictable rate \(a_R(s)=\int c_R(s,z)dz\) obeys
\[
 \frac{\lambda^2|S^{d-1}|}{2\Lambda(2-\sigma)}R^{-\sigma}
 \le a_R(s)\le
 \bar a_R:=\frac{\lambda|S^{d-1}|}{2(2-\sigma)}R^{-\sigma}.
 \tag{SSR6}
\]
Neither this rate nor its conditional value need be constant. The source marks have magnitude at most \(R\). Their density may be singular at zero; a smooth compact-bump source hypothesis is not being silently used.

## 3. The exact true birth and incoming partner

Let \(\boldsymbol J_{R,t}^i\) be JSF's positive matrix measure formed by averaging its segment formula under the ACTUAL tagged incoming row:
\[
 \begin{aligned}
 \int F:d\boldsymbol J_{R,t}^i
 =\mathbb E\bigg[1_{\{I=i\}}\int_{|w|\le R}\int_0^1
    (1-\theta)(w\otimes w):F(X_t,V_t+\theta w)
                  k_t(w)\,d\theta\,|w|^{-d-\sigma}dw\bigg].
 \end{aligned}                                                    \tag{SSR7}
\]
This notation does not assign one common conditional row to the two tags.

Write \(\mathcal A_{R,t}^i\) for the TRUE POSTreceiver birth measure of the source \(c_R\), and \(\mathcal D_{R,t}^i\) for its incoming partner:
\[
 \begin{aligned}
 \langle\mathcal A_{R,t}^i,\phi\rangle
 &=\mathbb E\left[1_{\{I=i\}}\int c_R(t,z)
                          \phi(X_t,V_t+z)\,dz\right],\\
 \langle\mathcal D_{R,t}^i,\phi\rangle
 &=\mathbb E[1_{\{I=i\}}a_R(t)\phi(X_t,V_t)] .
 \end{aligned}                                                    \tag{SSR8}
\]
Then exactly
\[
           \mathcal A_{R,t}^i=\gamma R^{-2}
                          \operatorname{tr}\boldsymbol J_{R,t}^i .
 \tag{SSR9}
\]
If the source event also retains its actual direction \(e=z/|z|\), the matrix-marked true birth is exactly
\(\gamma R^{-2}\boldsymbol J_{R,t}^i\). No direction is inferred from an observed endpoint.

The incoming partner has mass weighted by
\[
 a_R(t)=\frac{\gamma}{2R^2}
                  \int_{|w|\le R}|w|^2 k_t(w)|w|^{-d-\sigma}dw .
 \tag{SSR10}
\]
It is therefore the trace of the original INCOMING truncated covariance, with its true incoming law. In general it is not \(\bar a_R\mu_t^i\), and the two tag masses of \(\mathcal A_R/\bar a_R\) need not equal the ordinary tag masses. Birth and incoming partner do have the SAME tag masses and the SAME spatial projections, since actual velocity jumps do not change \(X\) or \(I\).

Equations (SSR9)--(SSR10) connect two distinct faithful populations: the exact segment receiver tensor and its incoming covariance partner. This does not identify the two measures or replace their signed difference by a favorable information dissipation.

## 4. A positive variable-compensator version of CAP

Let \(N_R\) count this marked source. Its predictable compensator is \(a_R(s)ds\). Choose a deterministic nonnegative smooth function \(f\) with
\[
             \int_0^\infty f(r)dr\le1-\vartheta,
             \qquad 0<\vartheta<1 .
\]
Compact support suffices. Define
\[
 W_{t,\tau}
  =1+\bar a_R^{-1}\int_{(0,t]}
        f(\tau+t-s)\,[N_R(ds)-a_R(s)ds] .
 \tag{SSR11}
\]
This is an actual path weight, with
\[
 W_{t,\tau}\ge
 1-\bar a_R^{-1}\int_0^t f(\tau+t-s)a_R(s)ds
 \ge\vartheta .
 \tag{SSR12}
\]
Its positive ordinary floor is generally random and path dependent. There is no assertion of a deterministic affine-cohort mixture.

On each fixed diagonal \(L=t+\tau\),
\[
 W_t^L=1+\bar a_R^{-1}\int_0^t
                       f(L-s)(dN_R-a_Rds)
 \tag{SSR13}
\]
is a true square-integrable martingale. In the filtration retaining the initial tag,
\[
 \mathbb E[W_t^L\mid I]=1,\qquad
 \mathbb E|W_t^L-1|^2
 \le\bar a_R^{-1}\int_\tau^{\tau+t}f(r)^2dr .
 \tag{SSR14}
\]
Thus the positive populations
\(\rho_{t,\tau}^i=\mathbb E[1_{\{I=i\}}W_{t,\tau}\delta_{Z_t}]\)
have the ORIGINAL tag masses, and
\[
 \sum_i\|\rho_{t,\tau}^i-\mu_t^i\|_{\rm TV}
       \le\bar a_R^{-1/2}\|f\|_2 .
 \tag{SSR15}
\]
The convention is total variation mass, without a factor \(1/2\). The bound is preserved under any common independent observation. At fixed \(f\), it is \(O(R^{\sigma/2})\) as \(R\downarrow0\).

The directed derivative is \(D=\partial_t-\partial_\tau\). The age derivatives of \(f(\tau+t-s)\) cancel exactly. Applying the product formula to \(W\phi(Z)\), including simultaneous jumps of \(W\) and \(V\), gives the FULL-PHASE directed source
\[
       \frac{f(\tau)}{\bar a_R}
                \bigl(\mathcal A_{R,t}^i-\mathcal D_{R,t}^i\bigr).
 \tag{SSR16}
\]
The other physical term is the genuine \(W\)-weighted original-row functional. The birth in (SSR16) is POSTvelocity. Its spatial projection is exactly zero. On a rectangle
\([0,T]\times[\tau_0,H]\), the summed positive and negative source clock is at most
\[
                2T\int_{\tau_0}^H f(\tau)d\tau\le2T.
 \tag{SSR17}
\]
There is no unrecorded selection term. In particular \(R\) was fixed before differentiating. A radius \(R(\tau)\) would create a genuine additional derivative and is not covered by (SSR16).

For completeness, the diagonal terminal tilt by \(W^L\) changes the actual physical jump density to
\[
 K_s^L(z)=K_s(z)
        +\frac{f(L-s)}{\bar a_R W_{s-}^L}\,c_R(s,z).
 \tag{SSR18}
\]
It remains even and stable-comparable, with upper factor at most
\(1+\|f\|_\infty/(2\bar a_R\vartheta)\). The finite channel has finite absolute first mark moment and zero mean. Formula (SSR18) identifies a law; it is not an automatic transfer of a profile source budget to that law.

## 5. Exact spatial current and all four faces

Use CAP's same independent reflected kinetic copy. Let \(p_i,P_i\) be ordinary and \(\rho\)-weighted copied spatial densities, with the genuine physical-plus-copy fluxes \(J_i,J_{\rho,i}\). Since (SSR16) has zero spatial projection,
\[
 Dp_i=-\operatorname{div}J_i,\qquad
 DP_i=-\operatorname{div}J_{\rho,i}.
\]
For binary square information, put
\[
 E(p)=\int p_1^2/(p_0+p_1),\qquad d_\rho=E(P)-E(p).
\]
On each positive-copy rectangle, the complete signed spatial currents satisfy
\[
                 {\cal W}_{\rho,w}-{\cal W}_w={\cal B}_w(d_\rho)
 \tag{SSR19}
\]
for \(w=e^{-a(t-t_*+\tau)}\), \(a>0\), where
\[
 \begin{aligned}
 {\cal B}_w(d)={}&e^{-a(T-t_*)}\int_{\tau_0}^H e^{-a\tau}d(T,\tau)d\tau
  -\int_{\tau_0}^H e^{-a\tau}d(t_*,\tau)d\tau\\
 &+e^{-a\tau_0}\int_{t_*}^T e^{-a(t-t_*)}d(t,\tau_0)dt
  -e^{-aH}\int_{t_*}^T e^{-a(t-t_*)}d(t,H)dt .
 \end{aligned}                                                    \tag{SSR20}
\]
Every face is retained. Only a physical initial face at \(t_*=0\) is identically zero.

At fixed \(R,f\), the source is finite-rate and has bounded increments. Moreover
\(W\le1+\bar a_R^{-1}\|f\|_\infty N_R([0,T])\).
The compensated count has bounded intensity. Thus the weighted local-moment and output-cutoff construction used in CAP/CST applies to these actual fluxes before any copy floor is removed. No smoothness of the mark density is needed for this finite-count argument. Its constants may retain \(R,f\).

The binary perspective is Lipschitz in the two colored masses, with coordinate derivatives of absolute value at most one. Equations (SSR15) and (SSR20) give
\[
 |{\cal W}_{\rho,w}-{\cal W}_w|
       \le \frac{4}{a\sqrt{\bar a_R}}\|f\|_2 .
 \tag{SSR21}
\]
This compares complete SIGNED currents, not their positive parts. It is uniform as the lower copy face tends to zero. As in CAP, the physical limit of the information faces follows from the approximate-identity observation and total-variation continuity of the smooth age weights. The full physical tails and actual exit values used in the local flux construction are retained.

## 6. Native TSC fidelity does pay this singular receiver source

Now impose EXACTLY RTC's actual raw TSC law \(Q_\alpha\), its fixed finite horizon and bounded initial support, its nonnegative corrected own deficit
\[
 D_\alpha(t,z,I)=I+(1-2I)f_\alpha(t,z)+K_T\alpha q(z)\ge0,
\]
and its full original curvature
\[
 {\cal C}_\alpha(t,z)=\int|\delta_w^2 f_\alpha(t,z)|
                                      |w|^{-d-\sigma}dw .
\]
RTC2--5 supply
\[
 \sup_{t\le T}\mathbb E D_\alpha(t,Z_t,I)
       +\mathbb E\int_0^T{\cal C}_\alpha(t,Z_t)dt\le C_T\alpha
 \tag{SSR22}
\]
and the conditional post-stopping version, with the true postjump deficit and the same Lyapunov function \(q\). The structural \(\lambda,\Lambda\) in Sections 1--5 are now those of \(Q_\alpha\), namely \(\lambda_{\rm target}/2\) and \(\Lambda_{\rm target}+\lambda_{\rm target}/2\). They are not identified with an original MRP law.

Restrict \(0<R\le1\). Evenness of \(c_R\), (SSR4)--(SSR6), and the corrected profile give at the incoming state
\[
 \begin{aligned}
 \bar a_R^{-1}\int c_R(t,z)D_\alpha(t,x,v+z,I)dz
 &=
 \frac{a_R(t)}{\bar a_R}D_\alpha(t,x,v,I)
  +\frac1{2\bar a_R}\int c_R(t,z)\delta_z^2D_\alpha(t,x,v,I)dz\\
 &\le D_\alpha(t,x,v,I)
       +C R^\sigma {\cal C}_\alpha(t,x,v)
       +C_T\alpha R^2q(x,v).
 \end{aligned}                                                    \tag{SSR23}
\]
For the last term, \(|\delta_z^2q(x,v)|\le Cq(x,v)|z|^2\) on \(|z|\le1\), and
\(\int|z|^2c_R(t,z)dz\le C R^{2-\sigma}\).
Every curvature term is the FULL original integral. No contact-row replacement or smooth receiver majorant has been used.

Integrating and compensating actual source events yields
\[
 \bar a_R^{-1}\mathbb E\sum_{s\le T,\ {\rm source}}
             D_\alpha(s,Z_s,I)\le C_T\alpha ,
 \qquad
 \bar a_R^{-1}\mathbb E\sum_{s\le T,\ {\rm source}}q(Z_s)\le C_T .
 \tag{SSR24}
\]
These constants are uniform over \(0<R\le1\). In particular, the normalized true segment birth is physically faithful to the SAME raw profile.

Apply RTC's conditional inequality after EACH genuine source time, and then integrate its actual future. Positivity and
\[
       W_{t,\tau}\le1+\bar a_R^{-1}\|f\|_\infty
                                      N_R((0,t])
\]
give
\[
 \int_0^T\mathbb E\!\left[
 W_{t,\tau}\bigl(D_\alpha(t,Z_t,I)+{\cal C}_\alpha(t,Z_t)\bigr)
                         \right]dt
   \le C_T(1+\|f\|_\infty)\alpha .
 \tag{SSR25}
\]
The bound is uniform in \(\tau\ge0\) and \(0<R\le1\). The proof uses the postbirth deficit in (SSR24), then the conditional future curvature budget; it does NOT assume curvature is paid at the receiver birth itself. The weighted \(q\) moment is bounded by \(C_T(1+\|f\|_\infty)\) by the same conditional Lyapunov argument.

The actual stable-upper maximal estimate and bounded source increments likewise give the integrated weighted velocity tail
\[
 \int_0^T\rho_{t,\tau}\{|v|>M\}dt
       \le C_T(1+\|f\|_\infty)M^{-\sigma}
 \tag{SSR26}
\]
above a fixed initial/source threshold. One can see this by compensating the source PREstate, using \(a_R/\bar a_R\le1\), then applying the actual conditional future tail after its bounded mark. No moment of a future source count is substituted into a predictable compensator.

Use RTC's ONE deterministic raw receiving decoder \(A_M(t,x)\), obtained by averaging the clipped raw profile over \(B_M\). Its full receiving inequality, (SSR25) and (SSR26) prove
\[
 \int_0^T\int|A_M(t,x)-I|\,
              d[\mu_t+\rho_{t,\tau}](x,v,I)dt
 \le C_T(1+\|f\|_\infty)
                    [M^\sigma\alpha+M^{-\sigma}] .
 \tag{SSR27}
\]
Thus \(M^\sigma=\alpha^{-1/2}\) gives a common PHYSICAL decoder error \(O((1+\|f\|_\infty)\sqrt\alpha)\), uniformly in the segment radius. All laws and full receiving tails are the actual RTC ones.

## 7. What this improves, and the exact remaining gate

There is now a positive, actual-jump source for the whole finite segment tensor in every dimension, including its direction marks, with its true incoming covariance partner. It admits a reaction-free spatial CAP family and a uniform native raw-profile fidelity estimate even though its receiver density is singular at zero. At fixed \(f\), its weighted population is \(O(R^{\sigma/2})\) from the ordinary law in tagged total variation, and the same bound compares the complete copied spatial currents through all four faces.

None of this proves a copied posterior refit estimate or a scale telescope. The full-phase source is the SIGNED difference in (SSR16), with its actual incoming partner. The row and its source may retain the tag; a common Markov convolution channel is not asserted. A change of \(R\) in the copy horizon creates a new selection term. JSC's intermediate-annulus forward-null construction still forbids a generic coefficient-loss telescope that ignores the complementary full large-jump action.

The next executable test is therefore profile sensitive: insert the exact pair (SSR9)--(SSR10), with its paid native deficit (SSR23)--(SSR27), into the copied phase-information identity, retain both source refits and all copy/physical currents, and determine whether a SIGNED defect cancels. Physical decoder purity alone does not imply that cancellation.

