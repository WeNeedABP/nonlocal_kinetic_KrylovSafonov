# Scalar full flux: resistance, A1 control, and the two-measure gate

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: SRA.
Status: **new auxiliary estimates for a recovered flux; no native common-occupation theorem.**
Independent audit requested.

## 1. Recovered input and precise scope

The full scalar positive flux is NOT new in this window. It is NAE2 in
research/2026-10-30-window/cutoff_nonlocal_angular_adjoint_exclusion.md,
blob de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44, with matching audit
current_audit_nonlocal_angular_adjoint_exclusion.md,
blob 147443c166a884d6e429410c26e027d021f6215c. Both complete sources were read.
JSF6--8 recover that formula for finite phase measures. The separate provenance note, blob fa7d85c5cd656d38bfe79bcaebbae8b0899823d9, records the strict homogeneous-gap and barrier extensions. Their actual box-occupation bounds are retained; they do not already give the arbitrary-set density or native common-occupation conclusion sought here.

Fix \(1<\sigma<2\), let \(\beta=\sigma-1\in(0,1)\), and let \(\mu\) be a finite nonzero positive velocity measure. The row \(k(u,w)\) is increment-even with \(\lambda\le k\le\Lambda\). The recovered full scalar flux has the canonical extended-valued representative
\[
 J(v)=\int\mu(du)\int_{|v-u|}^{\infty}
                   (r-|v-u|)k(u,r)r^{-1-\sigma}dr ,
 \tag{SRA1}
\]
with the row at negative displacement interpreted by evenness. At \(v=u\) the inner integral is \(+\infty\). Its locally finite measure is \(J(v)dv\), and
\[
 c_-\,{\cal I}\mu(v)\le J(v)\le c_+\,{\cal I}\mu(v),\qquad
 {\cal I}\mu(v)=\int|v-u|^{-\beta}\mu(du),
 \quad c_-=\frac{\lambda}{\sigma(\sigma-1)},\
 c_+=\frac{\Lambda}{\sigma(\sigma-1)} .
 \tag{SRA2}
\]
The row can equally be the conditional mean of an actual predictable row on a fixed velocity fiber. All estimates below are independent of that conditional row. They do not give regularity of the position marginal.

## 2. Local mass and resistance

For every bounded interval \(I\) of length \(\ell>0\),
\[
       \int_I J(v)dv
        \le\frac{2c_+}{2-\sigma}\ell^{2-\sigma}\mu(\mathbb R).
 \tag{SRA3}
\]
Indeed \(\sup_u\int_I|v-u|^{-\beta}dv
\le2\ell^{1-\beta}/(1-\beta)\), and Tonelli applies to the positive kernel.

For \(v\in I\), the canonical representative satisfies
\[
                J(v)\ge c_-\ell^{-\beta}\mu(I).
 \tag{SRA4}
\]
Consequently, with \(1/\infty=0\),
\[
              \int_I J(v)^{-1}\mu(dv)
                     \le c_-^{-1}\ell^{\sigma-1}.
 \tag{SRA5}
\]
The zero-mass interval is immediate; otherwise divide (SRA4) by its positive mass and integrate.

If \(\mu=p\,dv\), (SRA5) is the intrinsic reciprocal-coefficient estimate
\[
                    \int_I\frac{p(v)}{J(v)}dv
                       \le\frac{\sigma(\sigma-1)}{\lambda}
                                              \ell^{\sigma-1}.
\]
For singular \(\mu\), the measure \(J(v)dv\) alone does not specify a \(\mu\)-almost-everywhere value of \(J\). Formula (SRA5) uses (SRA1)'s specified potential representative. This distinction matters for any proposed speed-measure construction.

## 3. Uniform A1 and reverse-Hölder bounds

For \(1\le q<1/\beta\), every \(u\), and every interval \(I\),
\[
 \left(\fint_I|v-u|^{-\beta q}dv\right)^{1/q}
   \le\left(\frac2{1-\beta q}\right)^{1/q}
                         \inf_{v\in I}|v-u|^{-\beta}.
 \tag{SRA6}
\]
If \(u\in I\), split the two sides of \(u\); their lengths are at most the farthest distance \(D\), and their sum is \(\ell\ge D\). This gives
\(D^{\beta q}\fint_I|v-u|^{-\beta q}\le2/(1-\beta q)\).
If \(u\notin I\), write the distances as \(aD\le r\le D\), with \(0\le a<1\). The same ratio is
\([1-a^{1-\beta q}]/[(1-\beta q)(1-a)]\le1/(1-\beta q)\).

Minkowski, followed by (SRA2), yields
\[
 \left(\fint_I J(v)^q\,dv\right)^{1/q}
 \le\frac{\Lambda}{\lambda}
          \left(\frac2{1-(\sigma-1)q}\right)^{1/q}
                               \operatorname*{ess\,inf}_I J .
 \tag{SRA7}
\]
To check the last step directly, the integral of the pointwise infima of the kernels is no larger than every value of \({\cal I}\mu\), hence no larger than \(J/c_-\). No reverse exchange of an infimum and an integral is used.

In particular \(J\) is an \(A_1\) weight with structural constant at most
\(2\Lambda/[\lambda(2-\sigma)]\), and it satisfies the displayed reverse-Hölder bound for every \(q<1/(\sigma-1)\). The range is sharp for a velocity atom, whose flux is a constant multiple of \(|v-u|^{1-\sigma}\).

This is a statement about the FLUX weight \(J\,dv\). It does not make \(\mu\) an \(A_2\) weight or even an absolutely continuous measure. No weighted kinetic theorem with a single fixed spatial weight is being applied to this evolving two-measure pair.

## 4. A two-measure Poincare inequality

Let \(\mu(I)>0\), and let \(f\) be absolutely continuous on the closure of \(I\). Write
\(f_{\mu,I}=\mu(I)^{-1}\int_I f\,d\mu\). Then
\[
 \int_I|f-f_{\mu,I}|^2d\mu
     \le\frac{\sigma(\sigma-1)}{2\lambda}\,
           \ell^\sigma\int_I|f'(v)|^2J(v)dv .
 \tag{SRA8}
\]
This includes singular \(\mu\). Point values of the absolutely continuous function are unambiguous.

Indeed,
\[
 \int_I|f-f_{\mu,I}|^2d\mu
 =\frac1{2\mu(I)}\int_I\int_I|f(u)-f(v)|^2\mu(du)\mu(dv)
 \le\frac{\mu(I)\ell}{2}\int_I|f'|^2dv .
\]
Insert (SRA4) in the last integral. An infinite right side is permitted.

Thus this exact flux gives a structurally scaled, one-dimensional coercivity for oscillations measured by the ORIGINAL mass. This is stronger than a bare pointwise lower diffusion coefficient, which can fail. It is still a velocity-fiber statement and supplies neither a kinetic time-chain rule nor communication in position.

## 5. Why the resistance measure alone is not a faithful realization

Let \(\mu_\varepsilon(v)=\varepsilon^{-1}\varphi(v/\varepsilon)dv\), where \(\varphi\) is a fixed Gaussian probability density, and use a constant row. Then
\[
 J_\varepsilon(v)=c\,\varepsilon^{-\beta}
                                  ({\cal I}\varphi)(v/\varepsilon),
 \qquad
 \int_{\mathbb R}\frac{\mu_\varepsilon(v)}{J_\varepsilon(v)}dv
      =c^{-1}\varepsilon^\beta
             \int\frac{\varphi(y)}{({\cal I}\varphi)(y)}dy
          \longrightarrow0 .
 \tag{SRA9}
\]
The final integral is finite: the denominator is positive on compact sets and has a polynomial lower tail, whereas \(\varphi\) has Gaussian decay.

The original probabilities converge to a unit atom. Its canonical flux is infinite at that atom, so its reciprocal-flux measure is zero there. Hence a limit of reciprocal measures can discard the entire original mass. Resistance control does not by itself identify a faithful continuous process with the original marginals.

A separate elementary warning is that the one-dimensional diffusion coefficient \(a(v)=|v|^{2-\sigma}\) has
\(\int_Ia^{-1}dv\le C|I|^{\sigma-1}\), yet the equation
\(dV=\sqrt{2a(V)}\,dB\) admits the absorbing path \(V\equiv0\).
This is ONLY a warning about importing a theorem from the resistance bound alone. That absorbing law does not satisfy the exact flux relation (SRA2), and it is neither a counterexample to a faithful flux realization nor a native target example.

## 6. Some conditional consequences, and why their conditions remain

Suppose, as an ADDITIONAL premise, that a conservative continuous kinetic local martingale has the SAME marginal \(\mu_t\) and flux
\(J_t=a_t\mu_t\), with \(dV_t=\sqrt{2a_t}\,dB_t\). Disintegrate in position before applying (SRA3). Then a compactly supported smooth velocity control \(aF'(V)\) has finite original-law quadratic control cost
\[
 \mathbb E\int_0^T a_t|F'(V_t)|^2dt
       =\int_0^T\int J_t|F'|^2
       \le C_{\sigma,\Lambda,F}T .
 \tag{SRA10}
\]
If initial velocity is bounded by \(M_0\), the stopped martingale isometry and (SRA3) similarly give
\[
 \mathbb P\{\sup_{t\le T}|V_t|\ge R\}\le C_{\sigma,\Lambda}T R^{-\sigma}
 \quad (R\ge2M_0),
 \tag{SRA11}
\]
after the usual bounded stopping localization: before exit the integrated quadratic variation is bounded by \(2\int_0^T\int_{|v|\le R}J_t\).

These statements require the faithful local realization. In particular \(J_t\ll\mu_t\), the equality of marginals, the martingale property and removal of localization are premises. They are not inferred from the forward distributional identity alone. The displayed expectations are unconditional. They do not supply the same bounds under every conditional history of a newly constructed process or under an arbitrary changed law.

There is also an energy-direction warning. For a constant or comparable original row and compact smooth \(f\), the one-dimensional weighted Hardy inequality gives
\[
 \int\mu(du)\int[f(u+w)-f(u)]^2 k(u,w)|w|^{-1-\sigma}dw
       \le C_{\lambda,\Lambda,\sigma}\int J(v)|f'(v)|^2dv .
 \tag{SRA12}
\]
For each of the positive and negative rays, integrate the derivative of
\([f(u+r)-f(u)]^2r^{-\sigma}\); Cauchy--Schwarz gives the Hardy constant \(4/\sigma^2\). Then use (SRA2).

The reverse inequality is false in general. Take a fixed smooth probability density positive on a fixed interval, a constant row, and
\(f_n(v)=n^{-\sigma/2}\eta(v)\sin(nv)\), with a fixed nonzero compact cutoff. Splitting jumps at \(1/n\) bounds the left side of (SRA12) by a constant, while positivity of \(J\) on that interval makes its local derivative energy grow like \(n^{2-\sigma}\). Thus native jump-energy control cannot simply be reassigned to a continuous local realization.

## 7. The exact colored-energy defect

This is the next faithful-current interface. In a smooth, integrable setting with all boundary fluxes retained, suppose
\[
 \partial_t p_i+v\partial_xp_i=\partial_v^2J_i,\qquad
 p=p_0+p_1,\quad J=J_0+J_1,\quad b=p_1/p .
\]
Then the square-information balance, after velocity integration by parts, is
\[
 \frac d{dt}\int p b^2+\text{spatial boundary flux}
       =-2\int J|b_v|^2
             +2\int b_{vv}(J_1-bJ).
 \tag{SRA13}
\]
The second term is essential. It vanishes for a common local diffusion coefficient \(J_i=a p_i\), but an arbitrary original-row segment construction need not have that form.

If the actual immutable tag is exactly \(I=\chi(t,X_t)\) for almost every physical time, then the unsmoothed segment operation leaves \(X\) unchanged and gives
\[
                         J_1=\chi(t,x)J
 \tag{SRA14}
\]
as measures. This is a valid measure identity, even with a history-dependent row. It does not justify multiplying a rough kinetic equation by \(\chi\), nor the differentiations in (SRA13). A regularization must preserve or pay both this identity and the physical transport. Velocity smoothing preserves the spatial tag but changes the observed transport velocity to a posterior mean; spatial smoothing preserves the original \(v\partial_x\) transport but generally destroys the exact tag identity. Neither alteration is free.

The exact actual-jump realization SSR, notes/actual_segment_tensor_source_and_aligned_clock.md, provides a different faithful interface: the finite segment tensor is a true marked receiver population, and its native raw-profile fidelity is paid without replacing the physical law. It retains the incoming covariance partner and the copied source/refit defect. This is the appropriate place to test a cancellation involving (SRA13).

## 8. Remaining obligation and relation to archived rank gates

The archived scalar RFJ/RCD/RLD criteria show that suitable actual spatial density patches exclude a nonconstant immutable spatial tag. FDC records the surviving possible concentration of crossing measure on infinite-density sets. Those exact notes and their matching audits were read before this attempt. SRA3--8 do not furnish such a spatial density patch.

The supported new facts are structural \(A_1\)/reverse-Hölder control of the recovered flux, the reciprocal-resistance estimate, and the two-measure Poincare inequality. The open step is a KINETIC estimate for the SAME actual tagged measures or a valid realization preserving all needed law/profile identities and paying the colored flux defect. No single-weight uniformly elliptic theorem, support-only assertion, or frozen-fiber speed-measure argument supplies that step.

