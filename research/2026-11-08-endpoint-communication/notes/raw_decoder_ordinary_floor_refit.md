# An ordinary-population floor pays the raw physical posterior refit

Date: 2026-11-09. Author: /root/scalar_endpoint.

Status: proved actual-population identities and raw physical refit consequence; independent audit requested. Labels: RPF1--RPF12. The exact target and the copied-information/current gate remain open.

## 1. Provenance and the precise new input

The mixture construction itself is inherited. The following sources were read completely at their frozen versions:

- RTC, raw_tsc_cohort_decoder_and_copy_current_gate.md, blob 63823e2abd360d50e506a018ab3124928fd72626, and this worker's audit cb8bdba0f5221bc36066de803f5848c192ceefc9.
- BCM, research/2026-11-03-window/alternative_finite_clock_broad_cohort_mixture.md, blob 207d3b3f9874271190e66aa64703f9c5b06465f9.
- DCP, alternative_damped_cohort_posterior_floor.md, blob 6c88008f3d3a873267e05a65e0797b460d89b969, and its audit 7739bc59e1a7b75b1e3945649c638f9da9310a52.
- KCT, alternative_stopped_broad_mixture_copy_current_transfer.md, blob e2deac5b94b709d4e98cdf6826e0b44f1d364d1e.
- RSC, alternative_reset_source_spatial_current_cancellation.md, blob b3e36907824075263398e3104cde262d2a70e309.

The last four historical notes lie in research/2026-11-03-window/. BCM uses an age-component mass equal to the age, making the full phase birth/death clock finite; DCP refines its copied covariance floor. Neither covariance nor this old construction is presented as new.

The new consequence is that RTC's common PHYSICAL decoder with error \(o(h)\) now pays the old-population-weighted posterior refit for a floored cohort. The floor may vanish with explicit powers while preserving this payment. No copied decoder fidelity is inferred.

## 2. Same actual paths, exact phase source and spatial reaction

Use RTC's one actual TSC law \(Q_\alpha\), immutable initial tag \(I\), and genuine source of fixed total rate \(\kappa>0\). Work with exponential ages here. Let \(\mu_t\) be the ordinary tagged phase population and \(\nu_{h,t}\) its normalized seeded age population, whose path weight is
\[
 Z_h(t)=e^{-t/h}+\frac1{\kappa h}
                 \sum_{s\le t,\ {\rm source}}e^{-(t-s)/h}.
\]
Fix an ordinary fraction \(0<\theta<1\), set \(a=1-\theta\), and define
\[
 \rho_{\theta,h}=\theta\mu+a\nu_h,\qquad
 W_{\theta,h}(t)=\theta+aZ_h(t).                       \tag{RPF1}
\]
The same definition applies componentwise to the two tags. It preserves total mass one and both tag masses, and
\[
 \rho_{\theta,h}^i\ge\theta\mu^i,\qquad
 \|\rho_{\theta,h}-\nu_h\|_{\rm TV}\le2\theta.
\]
All populations are positive weights on the SAME actual paths. No new conditional physical row is assigned to them.

Let \(\mathcal A^\Gamma\) denote the normalized actual POSTarrival measure, with time marginal \(dt\). The full PHASE source of RPF1 is exactly
\[
 \mathcal S_{\theta,h}
       =\frac a h(\mathcal A^\Gamma-dt\,\nu_h).        \tag{RPF2}
\]
The receiving birth value is the true simultaneous age/velocity POSTvalue. Both source signs have mass \(aT/h\) on a horizon \(T\); for fixed \(\theta\) they are not a finite clock uniform in age. BCM's finite-clock case is \(a=h\). Neither death nor its postarrival weak limit may be discarded.

In spatial projection a velocity source does not move \(X\) or \(I\), so \(\mathcal A^\Gamma_X=dt\,\mu_X\). The exact reaction is therefore
\[
 \partial_t\rho_{\theta,h}^i+\nabla_x\cdot j_{\theta,h}^i
       =\frac1h(\mu^i-\rho_{\theta,h}^i),\qquad
 j_{\theta,h}^i=\theta j_\mu^i+a j_{\nu_h}^i.           \tag{RPF3}
\]
Here the currents are the original weighted physical-velocity currents in their admitted weak realization. For \(\sigma>1\) the required first moments follow from RTC's tails; for other orders one retains RSC/BCM's local signed-current realization, without asserting a global first moment.

One may let \(\theta=\theta_{\alpha,h}\) depend on the deterministic approximation parameters. It is held constant in physical time and copy horizon throughout every displayed identity. A time- or copy-dependent floor would add a separate selection derivative.

## 3. The raw physical refit is paid, without spatial densities

Project to tagged physical position measures and choose one common dominating measure. Write \(b=d\mu_1/d\mu\) and \(B_\theta=d\rho_{\theta,h,1}/d\rho_{\theta,h}\). The floor makes \(B_\theta\) unambiguous \(\mu\)-almost everywhere. Put
\[
 R_\theta^{\rm phys}(t)=\int(B_\theta-b)^2\,d\mu_t,\qquad
 \operatorname{Risk}(\rho)=\int b_\rho(1-b_\rho)\,d\rho.
\]
Joint componentwise domination gives the exact useful inequality
\[
 R_\theta^{\rm phys}+\operatorname{Risk}(\mu)
 =\mathbb E_\mu[(B_\theta(X)-I)^2]
 \le\theta^{-1}\mathbb E_{\rho_{\theta,h}}
                          [(B_\theta(X)-I)^2]
 =\theta^{-1}\operatorname{Risk}(\rho_{\theta,h}).     \tag{RPF4}
\]
No Lebesgue density or comparison of conditional physical kernels is used.

Let \(A_R(t,x)\) be RTC's common binary decoder, and let \(e_\mu(t)\), \(e_\nu(t)\) be its two nonnegative errors. The mixture's error is exactly \(\theta e_\mu+a e_\nu\). Its Bayes risk is no larger. Consequently
\[
 R_\theta^{\rm phys}(t)
          \le e_\mu(t)+\frac a\theta e_\nu(t).         \tag{RPF5}
\]
For \(\mathcal E(\rho)=\int b_\rho^2d\rho
=\pi_1-\operatorname{Risk}(\rho)\), equality of the tag masses also gives
\[
 |\mathcal E(\rho_{\theta,h})-\mathcal E(\mu)|
       \le(1+\theta)e_\mu+a e_\nu.
\]
Thus, with RTC's integrated error \(e_{\alpha,h,R}\),
\[
 \int_0^T\!\left[
 |\mathcal E(\rho_{\theta,h})-\mathcal E(\mu)|
       +R_\theta^{\rm phys}\right]dt
                    \le C e_{\alpha,h,R}/\theta.     \tag{RPF6}
\]
For fixed \(\theta>0\), RTC17 makes this \(o(h)\). This pays the PHYSICAL refit that RTC deliberately did not claim for the pure cohort.

An explicit vanishing-floor diagonal is available. With
\[
 h=\alpha^r,\quad R^\sigma=(h/\alpha)^{1/2},\quad
 \theta=\alpha^u,
\]
it suffices that
\[
 0<r<1/3,\qquad 0<u<(1-3r)/2.
\]
Then \(e_{\alpha,h,R}/(h\theta)\to0\). If also
\(r<u<(1-3r)/2\), possible whenever \(r<1/5\), then
\(\theta=o(h)\) and \(\|\rho_{\theta,h}-\nu_h\|_{\rm TV}=o(h)\) at every time and after every common observation. For example \(r=1/10,u=1/5\) gives
\(e/(h\theta)=O(\alpha^{3/20})\).
This total-variation statement alone does NOT transfer nonlinear current estimates back to the pure cohort.

## 4. Positive-copy identity with all four faces

Apply the SAME compatible independent spatial stable copy to all populations. At each positive copy horizon \(\tau\), write \(p_i,n_i,p_{\theta,i}\) for the observed densities, so
\[
 p_{\theta,i}=\theta p_i+a n_i.
\]
Let \(E,E_h,E_\theta\) be their quadratic Bayes informations, and
\[
 R_\theta(t,\tau)=\int p(B_\theta-b)^2,\qquad
 d_\theta=E_\theta-E,\qquad \mathscr D=\partial_t-\partial_\tau.
\]
RSC's exact perspective calculation applied to RPF3 gives
\[
 \mathscr D E_\theta
    =\mathcal W_\theta-\frac{d_\theta+R_\theta}{h},
 \qquad
 \mathscr D E=\mathcal W.                             \tag{RPF7}
\]
The copied currents include BOTH physical velocity and the actual copy regression contribution. Equivalently their latter contribution is
\(-\partial_\tau E_\theta\) or \(-\partial_\tau E\) in the physical-plus-copy decomposition. It is not removed by adding the floor.

On \([0,T]\times[\tau_0,H]\), \(0<\tau_0<H\), choose
\(w(t,\tau)=e^{-\lambda_w(t+\tau)}\), so \(\mathscr Dw=0\). Then
\[
 \mathcal W_{\theta,w}-\mathcal W_w
 =\mathcal B_w(d_\theta)
       +\frac1h\int w(d_\theta+R_\theta),              \tag{RPF8}
\]
where
\[
\begin{aligned}
 \mathcal B_w(d)={}&
 \int_{\tau_0}^H w(T,\tau)d(T,\tau)\,d\tau
 -\int_{\tau_0}^H w(0,\tau)d(0,\tau)\,d\tau\\
 &-\int_0^T w(t,H)d(t,H)\,dt
 +\int_0^T w(t,\tau_0)d(t,\tau_0)\,dt .
\end{aligned}
\]
The initial physical face is zero because of the exact seed. Every other face is retained. RPF6 is an UNcopied, time-integrated estimate; it does not bound these positive-copy faces, the positive-copy reaction, or an arbitrarily chosen terminal-time decoder error.

There is a useful one-sided comparison to the pure cohort. At each observed point,
\[
 B_\theta-b=\frac{a n}{\theta p+a n}(B_h-b),
 \qquad R_\theta\le R_h.
\]
Also \(|E_\theta-E_h|\le2\theta\) by the binary perspective's colored-\(L^1\) bound. Subtracting the two exact rectangle identities therefore yields
\[
 \mathcal W_{\theta,w}-\mathcal W_{h,w}
 \le C_{T,H}\theta(1+h^{-1}),                          \tag{RPF9}
\]
uniformly in the lower copy face. The exact omitted term in this UPPER bound is
\(h^{-1}\int w(R_\theta-R_h)\le0\). A reverse comparison is not supplied by small total variation. Thus a vanishing floor can be a downward perturbation of the copied current; it is not automatically an equivalent current.

## 5. The reset current and the copy term survive

For RSC's fixed bounded Lipschitz source mean \(m(v)\), its normalized cohort expansion is
\[
 n_i=p_i-a_h(t)\nabla\cdot j_m^i+r_i,\qquad
 a_h(t)=h[1-(1+t/h)e^{-t/h}].
\]
Multiplication by \(a=1-\theta\) gives the exact first-order mixture coefficient. At fixed positive copy scale, or on RSC's displayed legal quantitative diagonal,
\[
 \mathcal W_{\theta,w}
       \longrightarrow\mathcal W_w
                          +a\int w\,\mathcal W_m.     \tag{RPF10}
\]
The Taylor remainders, refit, and all faces are the same RSC quantities with the mixture factor retained; no physical decoder is substituted for a copied posterior in this calculation.

For a fixed floor one may use the genuine completed-reset mean
\[
 m_{L,a}(v)=-a^{-1}\chi(v/L)v.
\]
It is bounded and Lipschitz for fixed \(a>0,L\). A bounded bump shifted by this mean is a legitimate source after choosing a positive constant rate below the ORIGINAL lower jump floor. Its mark radius is at most \(B_0+2L/a\), so the allowed rate and all constants retain their \(a,L\) dependence. If \(\theta\to0\), then \(a\ge1/2\) eventually, and one common radius, dominating bump, and positive rate work for the whole family; no rate uniform as \(a\downarrow0\) is asserted.

Since \(a\mathcal W_{m_{L,a}}=-\mathcal W_{\chi_LV}\), RPF10 becomes
\[
 \mathcal W_{\theta,w}
       \longrightarrow\mathcal W_w
                           -\int w\mathcal W_{\chi_LV}.
\]
After the legal subsequent \(L\to\infty\) limit when \(\sigma>1\), the residue is still
\[
                  \int w(-\partial_\tau E)\ge0.       \tag{RPF11}
\]
The ordinary floor has not cancelled the independent-copy information loss. At \(\sigma\le1\), the physical velocity-tail removal remains a separate unpaid premise.

## 6. Exact remaining distinction

Even a perfect common physical decoder does not make the copied refit zero. As a measure-level diagnostic, take on the line
\[
 \mu_0=\tfrac12\delta_{-1},\quad\mu_1=\tfrac12\delta_1,\qquad
 \nu_0=\tfrac12\delta_{-2},\quad\nu_1=\tfrac12\delta_2.
\]
The same decoder \(1_{\{x>0\}}\) has zero error for both. After a unit Cauchy spatial copy, at output \(y=2\) the two posteriors are \(5/6\) and \(17/18\). For any fixed \(0<\theta<1\), their floored posterior differs from the old posterior on an open output interval, giving a strictly positive old-weighted copied refit. This is only a measure/channel diagnostic, not an actual kinetic-cohort counterexample.

The supported improvement is therefore precise:
\[
 \boxed{\text{RTC raw physical decoder}
        +\text{ordinary floor}
        \ \Longrightarrow\
        h^{-1}\!\int R_\theta^{\rm phys}\,dt\to0.}     \tag{RPF12}
\]
A completed target argument still needs a correct physical-to-copied current interface or a communication method that uses this paid physical refit directly. The source/death clocks, all rectangle faces, and the positive copy-information residue remain part of that obligation.
