# A localized full scalar flux is an actual positive Lp source population

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: FLS.
Status: **exact scalar full-flux source and fixed-horizon native fidelity; independent audit requested.**
No local diffusion realization or target resolution is asserted.

## 1. Full-flux input and the precise localization

Fix \(d=1\), \(1<\sigma<2\), and put
\[
       a=2-\sigma,\qquad \beta=\sigma-1,\qquad
       p_*=(1+\sigma)/2\in(1,3/2).
\]
Use one conservative actual kinetic law with immutable initial tag and predictable increment-even row \(k_t(w)\in[\lambda,\Lambda]\). The full physical law and all its jumps remain unchanged.

NAE2, cutoff_nonlocal_angular_adjoint_exclusion.md, blob de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44, supplies the recovered full scalar flux. SRA, scalar_full_flux_resistance_and_two_measure_gate.md, blob bfccf6754787eac97c00afba4fc4a42362dd94cc, records its resistance and two-measure bounds. GSB, gamma_stable_receiver_dyadic_reveal_born_current.md, blob cfb435dc4e0f691e35cec53661e0001c5776df42, supplies the actual gamma-stable channel and its elementary kernel estimates.

At an actual incoming history define the even full receiver-increment kernel
\[
 j_t(w)=\int_{|w|}^{\infty}(r-|w|)k_t(r)r^{-1-\sigma}dr .
 \tag{FLS1}
\]
All ORIGINAL radii \(r\), including the full tail, are present. One has
\[
 \frac{\lambda}{\sigma(\sigma-1)}|w|^{-\beta}
    \le j_t(w)\le
 \frac{\Lambda}{\sigma(\sigma-1)}|w|^{-\beta}.
 \tag{FLS2}
\]
The actual tagged full flux is
\[
 \langle J_t^i,\phi\rangle
    =\mathbb E\left[1_{\{I=i\}}\int
                    j_t(w)\phi(X_t,V_t+w)dw\right].
 \tag{FLS3}
\]

Choose a fixed nonnegative smooth cutoff \(\psi\), equal to one on \([-1,1]\) and zero outside \([-2,2]\), and write \(\psi_M(v)=\psi(v/M)\), \(M>0\). There is a structural
\[
                      A_M=C_{\lambda,\Lambda,\sigma,\psi}M^a
\]
large enough that, for every incoming velocity \(v\) and row,
\[
             \int j_t(w)\psi_M(v+w)dw\le A_M .
 \tag{FLS4}
\]
This follows from the uniform interval integral of \(|w|^{-\beta}\). The finite positive receiving measure of interest is \(\psi_MJ_t^i/A_M\).

This localizes RECEIVING velocity, not original jump radius. The complementary full flux \((1-\psi_M)J_t\) remains part of the actual forward equation.

## 2. Gamma channel and the unbounded receiver mark

Use the even probability
\[
 \Gamma_M(w)=\int_0^\infty p_{M^\sigma s}(w)
           \frac{s^{a/\sigma-1}e^{-s}}{\Gamma(a/\sigma)}ds .
\]
The constants in
\[
 \Gamma_M(w)\asymp
 \begin{cases}
 M^{-a}|w|^{-\beta},&|w|\le M,\\
 M^\sigma|w|^{-1-\sigma},&|w|\ge M
 \end{cases}                                                   \tag{FLS5}
\]
are structural. Thus the original stable floor contains a genuine additive marked source of constant rate
\(\kappa_M=c_*M^{-\sigma}\) and mark law \(\Gamma_M\), with a fixed sufficiently small \(c_*>0\).

At each such TRUE source event, attach the nonnegative mark
\[
 H_t(w)=
    \frac{\psi_M(V_{t-}+w)j_t(w)}
                    {A_M\Gamma_M(w)},\qquad
 h_t=\int H_t(w)\Gamma_M(w)dw\le1 .
 \tag{FLS6}
\]
The value at \(w=0\) is immaterial. This is a mark of a genuine event, not an additional physical jump. Its receiving field and future are always the actual POSTstate and actual continuation. The receiver cutoff makes the weighted channel generally noneven; it is not subtracted and declared to preserve an even residual law.

The mark is bounded at \(|w|\le M\), but grows like \((|w|/M)^2\) for a large incoming velocity that jumps into the receiving cutoff. Crucially,
\[
       \sup_{\text{incoming history}}\int
                   H_t(w)^{p_*}\Gamma_M(w)dw\le C .
 \tag{FLS7}
\]
To verify this, set \(r=w/M\) and \(u=V_{t-}/M\). On \(|r|\le1\), the normalized mark is bounded, and the density has integrable singularity \(|r|^{-\beta}\). On \(|r|>1\), the integrand is at most a constant times
\[
             |r|^{2p_*-1-\sigma}\mathbf1_{\{|u+r|\le2\}}
                    =\mathbf1_{\{|u+r|\le2\}} .
\]
That receiving interval has length four, uniformly in \(u\).

The endpoint exponent is sharp for a moment bound uniform over all incoming velocities. For \(p>p_*\), use \(\psi_M=1\) on its inner interval and (FLS2),(FLS5): the same integral grows at least like
\((|V_{t-}|/M)^{2p-1-\sigma}\) as the incoming velocity tends to infinity.

## 3. Positive compensated weights with an Lp bound

Let \(\mathcal N_M(ds,dw)\) be the actual selected source measure, with compensator \(\kappa_M\Gamma_M(w)dw\,ds\). Choose \(f\ge0\), smooth, with \(\int_0^\infty f\le1-\vartheta\), \(0<\vartheta<1\), and set
\[
 W_{t,\tau}=1+\kappa_M^{-1}
 \int_{(0,t]}\! f(\tau+t-s)H_s(w)
              [\mathcal N_M(ds,dw)-\kappa_M\Gamma_M(w)dw\,ds].
 \tag{FLS8}
\]
The negative compensator is at most \(\int f\), so \(W\ge\vartheta\) pathwise. The positive jump sum may be unbounded; it is not replaced by a bounded-count weight.

On each fixed diagonal \(L=t+\tau\), \(W_t^L\) is a true martingale, including after conditioning on the initial tag, and
\[
 \mathbb E|W_{t,\tau}-1|^{p_*}
      \le C\kappa_M^{1-p_*}
                       \int_\tau^{\tau+t}f(r)^{p_*}dr .
 \tag{FLS9}
\]
One elementary justification first truncates \(H\). For \(1<p<2\), the Taylor remainder of \(|x+y|^p\) after its linear term is at most \(C_p|y|^p\). Apply this to the finite-source compensated martingale; its linear term has expectation zero, while (FLS7) pays the sum of jump remainders. The resulting bound is uniform in the truncation. Passage in \(L^p\) identifies the compensated martingale in (FLS8). Thus
\(\mathbb E[W\mid I]=1\), with no endpoint/count independence.

The positive tagged populations
\[
           \rho_{t,\tau}^i
                  =\mathbb E[1_{\{I=i\}}W_{t,\tau}\delta_{Z_t}]
\]
retain the original tag masses and the componentwise floor
\(\rho^i\ge\vartheta\mu_t^i\). Moreover
\[
 \sum_i\|\rho_{t,\tau}^i-\mu_t^i\|_{\rm TV}
        \le C\kappa_M^{1/p_*-1}\|f\|_{p_*}.
 \tag{FLS10}
\]
This is valid before and after any common independent copy. It is an \(L^p\) replacement for the bounded-mark \(L^2\) calculation, not a claim of a uniform second moment.

For \(f_L(r)=a_0L^{-1}\phi(r/L)\), with a fixed smooth compact \(\phi\), the bound becomes
\[
          C\left(\frac{M^\sigma}{L}\right)^{(\sigma-1)/(\sigma+1)} .
 \tag{FLS11}
\]
This process-level estimate has no unlisted horizon constant.

## 4. The source is exactly the fixed full flux, with a paid incoming partner

Let
\[
 g_t^i=\psi_MJ_t^i/A_M,\qquad
 m_t^i=\mathbb E[1_{\{I=i\}}h_t\delta_{Z_t}].
 \tag{FLS12}
\]
Then \(0\le m_t^i\le\mu_t^i\), and \(g_t^i,m_t^i\) have identical integrated tag masses and identical spatial projections. Applying the marked-jump product formula to (FLS8), retaining its simultaneous jump term, gives the full-phase directed source
\[
                         f(\tau)(g_t^i-m_t^i),
              \qquad D=\partial_t-\partial_\tau .
 \tag{FLS13}
\]
The other physical term is the \(W\)-weighted ORIGINAL even row. No local diffusion is introduced. No separately tilted row is silently identified with the original class; the extra weighted receiver mark need not be even or satisfy a uniform original upper bound.

The spatial directed reaction vanishes exactly. The total positive and negative full-phase source clock on \([0,T]\times[\tau_0,H]\) is at most \(2T\int f\).

After the same joint copy, SLC's exact identity gives
\[
 S_f=f(\tau)[{\rm Err}_m(b_\rho)-{\rm Err}_g(b_\rho)]
                \le f(\tau)r_\rho/\vartheta .
 \tag{FLS14}
\]
The time-dependent and possibly unequal incoming tag fractions cancel between their TRUE birth and incoming partner. Therefore the source has the same finite positive logarithmic cost as SLC, independently of a local process realization.

All four signed spatial-current faces are the CAP/SSR faces. Equation (FLS10) gives their complete signed current comparison
\[
 |{\cal W}_{\rho,w}-{\cal W}_{\mu,w}|
       \le (4/a_0)\,C\kappa_M^{1/p_*-1}\|f\|_{p_*}
\]
for \(w=e^{-a_0(t-t_*+\tau)}\). This does not compare positive parts.

The actual current realization is particularly simple in this scalar order range. Original velocities have finite first moment on finite horizons, and every positively weighted source receiver lies in \([-2M,2M]\). Conditional actual stable-upper first-moment bounds after these true receivers, followed by compensation using \(h_t\le1\), give finite global first velocity moments for the weighted population. The copy has finite first moment as well because \(\sigma>1\). Thus the physical-plus-copy spatial flux is integrable. The \(L^p\) mark bound and finite first source clock justify the source and cutoff limits. This does not import an \(L^2\) estimate.

## 5. Fixed-horizon native fidelity, with its actual slower rate

Now add RTC's raw TSC law on one FIXED finite horizon, its bounded initial support, nonnegative corrected own deficit \(D_\alpha\), full raw absolute curvature \(\mathcal C_\alpha\), conditional future ledger, and weak-critical velocity tail. These are exactly SSR Section 6's native inputs. No estimate is transferred from the MRP law.

Fix \(M\ge1\). Let \(K\ge4M\). At an incoming \(|v|\le K\), nonnegativity of the deficit and (FLS2) imply
\[
 \begin{aligned}
 \int j_t(w)\psi_M(v+w)D_\alpha(t,x,v+w,I)dw
 &\le\int_{|w|\le2K}j_t(w)D_\alpha(t,x,v+w,I)dw\\
 &\le C K^2
       [D_\alpha(t,x,v,I)+\mathcal C_\alpha(t,x,v)
                                             +\alpha q(x,v)] .
 \end{aligned}                                                   \tag{FLS15}
\]
For the second line, pair the even truncated kernel. Its mass is \(O(K^{2-\sigma})\), and on \(|w|\le2K\),
\(j_t(w)\le CK^2|w|^{-1-\sigma}\). The corrected Lyapunov second differences have full absolute stable integral bounded by \(Cq\). The original FULL curvature integral is retained.

For \(|v|>K\), the receiver mass is at most \(CM|v|^{1-\sigma}\). The clipped own error is at most one, and the remaining range correction is \(O(\alpha q)\) on the bounded receiving velocity set. RTC's actual velocity tail therefore gives
\[
       \int_0^T\langle g_t,D_\alpha\rangle dt
           \le C_{T,M}[K^2\alpha+K^{1-2\sigma}+\alpha].
 \tag{FLS16}
\]
For the range correction, use \(q(x,v_{\rm rec})\le C_Mq(x,v)\) and \(h_t\le1\), not an unproved conditional receiver moment.

Choosing \(K=\alpha^{-1/(2\sigma+1)}\) for small enough \(\alpha\) yields
\[
 \int_0^T\langle g_t,D_\alpha\rangle dt
        \le C_{T,M}\epsilon_\alpha,\qquad
        \epsilon_\alpha=\alpha^{(2\sigma-1)/(2\sigma+1)} .
 \tag{FLS17}
\]
The exponent is slower than SSR's finite-segment linear bound; it is not relabelled \(O(\alpha)\).

Apply the actual conditional future deficit/curvature ledger after every true source event, multiplying its POSTinequality by the nonnegative event mark \(H_s\). Truncation and monotone convergence are justified by (FLS16). This gives, for fixed \(f,T,M\),
\[
 \sup_{t\le T,\tau\ge0}\mathbb E[W_{t,\tau}D_\alpha(t,Z_t,I)]
 +\int_0^T\mathbb E[W_{t,\tau}\mathcal C_\alpha(t,Z_t)]dt
       \le C_{T,M}(1+\|f\|_\infty)\epsilon_\alpha .
 \tag{FLS18}
\]
The weighted \(q\) moments and future velocity tail are paid from bounded POSTvelocities and the same actual conditional estimates. The decoder may ignore every source record. Consequently the native common physical decoder and the fine common-field information face still converge, with the displayed slower small parameter.

The constants in FLS16--18 are for the fixed horizon. A long-horizon native claim requires the explicit AHB/LHP range calculation with this weighted source; it is not deduced from FLS11.

## 6. Full forward-null invariance is stronger than compact support

At a fixed time, let \(\mu\) be any finite positive phase measure, and let \(H(x,u,w)\) be any bounded even signed row. Form its signed full flux \(J_H\) by (FLS1)--(FLS3). If
\[
                              L_H^*\mu=0 ,
\]
then
\[
                                 J_H=0 .             \tag{FLS19}
\]
Compact support of \(H\) in source velocity or mark is unnecessary here.

Indeed \(\partial_v^2J_H=0\). After testing with any compact smooth position function, the resulting locally integrable velocity function is affine. Its absolute value is bounded by a constant times the Riesz potential of a finite measure. The mean of that bound over any interval of length \(L\) is at most \(CL^{1-\sigma}\) times the total mass, uniformly in the interval's position, by the interval kernel integral. This tends to zero as \(L\to\infty\). An affine function with that property is zero. Varying the position test proves (FLS19).

Thus the scalar FULL flux has no KJN/JSC hidden forward-null label of this type. Multiplication by a fixed receiving cutoff preserves this invariance. Its incoming partner in (FLS12) can still change, and is paid by the actual error/floor identity, not identified with the birth measure.

## 7. Two useful scope calibrations

First, a uniform \(L^2\) mark estimate is not merely unproved. For a constant stable row and an actual nondegenerate stable velocity law at a positive time,
\[
 \int H_t(w)^2\Gamma_M(w)dw
                     \asymp (|V_t|/M)^{3-\sigma}
                    \quad\hbox{as }|V_t|/M\to\infty .
\]
The stable velocity tail makes its expectation infinite when
\(1<\sigma\le3/2\). A nonzero source clock on a positive-time interval consequently gives infinite second moment of the unbounded-mark weight. The \(p_*\)-argument is essential in that range.

Second, the small-variation certificate in (FLS11) can coexist with a vanishing full-flux cohort mass. For the additive constant-row law starting at \(V_0=0\),
\[
 \mathbb E h_t\asymp
       \min\{1,(M^\sigma/t)^{(\sigma-1)/\sigma}\}.
 \tag{FLS20}
\]
This follows from stable scaling of \(J_t= c I_{2-\sigma}p_t\): for \(M\le t^{1/\sigma}\), its integral on the receiving cutoff is of order \(M t^{(1-\sigma)/\sigma}\), while \(A_M\) has order \(M^{2-\sigma}\). For the opposite regime, a fixed central mass gives the matching lower bound.

On a macroscopic earlier source history of length \(L\), with \(f_L=O(1/L)\) and positive weight on a fixed fraction of that history, the expected positive cohort contribution is therefore of order
\((M^\sigma/L)^{(\sigma-1)/\sigma}\) when \(M^\sigma/L\to0\).
That is precisely the regime in which the displayed \(L^p\) population-comparison certificate vanishes. This is a calibration of these estimates, not a proof that every phase projection must have that variation or that a fixed-horizon source argument fails.

## 8. The retained remainder and next action

The exact forward identity remains
\[
 \partial_t\mu+v\partial_x\mu
       =\partial_v^2(\psi_MJ)
                +\partial_v^2((1-\psi_M)J).
\]
The second term is not discarded. If a velocity-localized test is used, its cutoff derivatives and receiving boundary contributions must be kept in the actual tested identity. All original large marks are already present inside EACH full-flux kernel in FLS1.

The viable new interface is a finite, positive, faithful population whose true birth is the localized FULL scalar flux and whose source clock, tagged normalization and \(L^p\) variation are paid. The raw native fidelity survives on fixed horizons with the explicit exponent in (FLS17). What remains is a direct two-measure or temporal information estimate that uses this fixed full flux and controls the live coefficient covariance while retaining the receiving complement. No continuous local process or same-entropy coefficient potential has been assumed.

