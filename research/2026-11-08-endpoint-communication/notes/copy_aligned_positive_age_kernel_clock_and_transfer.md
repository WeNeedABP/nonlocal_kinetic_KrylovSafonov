# Positive source-age kernels aligned with the copy direction

Date: 2026-11-09. Author: /root/scalar_endpoint.
Abbreviation: CAP.
Status: auxiliary exact construction, finite-clock and signed-current transfer; independently reconstructed diagonal-martingale observation supplied by /root/cohort_decoder. Independent audit requested.

## 1. The precise question and inputs

RPF (a835a7cfc77c27b65f89a61573fdab672f12a373) pays a physical posterior refit by an ordinary-population floor. CDR (50947437f36113963a2c6fecf60a504a1f703db4) retains the affine reaction and the new selection term when a source depends on copy velocity. The present construction instead uses ONE copy-independent actual source and chooses its deterministic age weights to cancel the spatial reaction in the directed derivative
\[
 D=\partial_t-\partial_\tau .
\]

The actual conservative physical law has \(X'=V\), immutable initial tag \(I\), no continuous velocity martingale, zero symmetric-truncation drift, bounded initial velocity, and the original predictable even stable bounds. Fix a genuine marked source of constant rate \(\kappa>0\) and compactly supported mark law \(\Gamma_s(dw)\), dominated uniformly by a fixed finite channel. This source is chosen once, independently of the auxiliary copy and its horizon. Its postjump physical future is always retained.

Let \(\mu_t^i\) be the original tagged phase law and let \(\nu_{s,t}^i\), \(s<t\), be the normalized true source-cohort law:
\[
 \mathbb E\sum_{s\in N_\Gamma\cap J}
        1_{\{I=i\}}\varphi(Z_t)
   =\kappa\int_J \langle\nu_{s,t}^i,\varphi\rangle\,ds
\]
for deterministic source-time sets \(J\subset[0,t]\). This is actual event disintegration, not a newly assigned Palm future. Both measures have tag mass \(\pi_i\).

Use the same independent reflected kinetic stable copy as CST/SFC. The supporting exact notes are CST 884c5052649665bcac71244547ff76267aeabbb1, SFC e408d5a447d86aa2e26fb8b807dcd2c12fbe1967, BCM 207d3b3f9874271190e66aa64703f9c5b06465f9, and RTC 63823e2abd360d50e506a018ab3124928fd72626. The general source-age construction and the cancellation below are new claims of this note, not conclusions assigned to those sources.

## 2. The full deterministic age-selection identity

For a nonnegative \(C^1\) kernel \(a(\tau,u)\), put
\[
 b(t,\tau)=1-\int_0^t a(\tau,u)\,du,\qquad
 \rho_{t,\tau}^i=b(t,\tau)\mu_t^i
           +\int_0^t a(\tau,t-s)\nu_{s,t}^i\,ds.
 \tag{CAP1}
\]
Assume \(b\ge0\). The corresponding actual path weight is
\[
 W_{t,\tau}=b(t,\tau)+\kappa^{-1}
       \int_{(0,t]}a(\tau,t-s)\,N_\Gamma(ds).
 \tag{CAP2}
\]
Every population is positive and retains exactly the original tag masses. No source-selection derivative is hidden: differentiating the age weight in the copy horizon is part of \(D\).

Write
\[
 r(\tau,u)=(\partial_u-\partial_\tau)a(\tau,u).
\]
For the spatial projection, the exact reaction is
\[
 {\cal R}_{t,\tau}^i
  =\int_0^t r(\tau,u)
       \bigl(\nu_{t-u,t,X}^i-\mu_{t,X}^i\bigr)\,du.
 \tag{CAP3}
\]
Indeed births at the current time have the same \(X,I\) as their incoming population. The coefficient of \(\mu_X\) is
\[
 b_t-b_\tau+a(\tau,0)
     =-\int_0^t r(\tau,u)\,du,
\]
which gives (CAP3). This calculation also shows why merely replacing an exponential age \(h\) by \(h(\tau)\) in a fixed-age formula is invalid: its extra derivative is included in \(r\).

At full phase, the directed source is
\[
 a(\tau,0)\bigl({\cal A}_t^\Gamma-\mu_t\bigr)
   +\int_0^t r(\tau,u)
       \bigl(\nu_{t-u,t}-\mu_t\bigr)\,du,
 \tag{CAP4}
\]
where \({\cal A}_t^\Gamma\) is the normalized TRUE POSTreceiver birth law. The physical generator term is the genuine weighted original-row functional. It need not be a common Markov generator for \(\mu\) and \(\rho\). Product terms from simultaneous age and velocity jumps are precisely the POSTreceiver law in (CAP4).

## 3. A positive reaction-free family with finite full-phase clock

Choose \(f\ge0\), \(C^1\), compactly supported on \([0,\infty)\), with
\[
 \int_0^\infty f(r)\,dr\le1-\theta,\qquad 0<\theta<1,
\]
and set
\[
 a(\tau,u)=f(\tau+u),\qquad
 b(t,\tau)=1-\int_\tau^{\tau+t}f(r)\,dr\ge\theta.
 \tag{CAP5}
\]
Then \(r=0\). Thus the spatial \(D\)-reaction vanishes exactly, while the FULL-PHASE directed source is
\[
                    f(\tau)({\cal A}_t^\Gamma-\mu_t).
 \tag{CAP6}
\]
Both positive measures in (CAP6) have mass one. On
\([0,T]\times[\tau_0,H]\), their summed clock mass is at most
\[
 2T\int_{\tau_0}^H f(\tau)\,d\tau\le2T(1-\theta).
 \tag{CAP7}
\]
This is a positive-source finite-clock statement. It does not suppress the full-phase source because its spatial projection vanishes, nor assign a favorable information sign to that full-phase source.

For example \(f(r)=a_0h^{-1}e^{-r/h}\), with \(a_0\le1-\theta\), gives exactly
\[
 \rho_{t,\tau}
   =(1-a_0e^{-\tau/h})\mu_t
      +a_0e^{-\tau/h}\nu_{h,t}^{\rm seeded}.
\]
The exponential example may be obtained directly without compact support; all estimates below apply when the displayed norms and derivatives are finite. It shows that cancelling the fixed-age reaction makes the age-component mass decay with copy horizon.

## 4. Diagonal martingale and quantitative tagged variation

Fix \(L>0\) and restrict to \(t+\tau=L\). The path weight becomes
\[
 W_t^L
   =1+\kappa^{-1}\int_0^t
          f(L-s)\bigl(N_\Gamma(ds)-\kappa\,ds\bigr).
 \tag{CAP8}
\]
It is a true square-integrable martingale with \(W_t^L\ge\theta\) and
\[
 \mathbb E[W_t^L\mid I]=1,\qquad
 \mathbb E|W_t^L-1|^2
       =\kappa^{-1}\int_\tau^{\tau+t}f(r)^2\,dr.
 \tag{CAP9}
\]
The variance follows from the compensated counting martingale bracket. It does not require independent postsource futures or a separate independence claim for the source count and the physical endpoint.

Pushforward and Cauchy--Schwarz give the joint tagged variation estimate
\[
 \sum_i\|\rho_{t,\tau}^i-\mu_t^i\|_{\rm TV}
 \le \kappa^{-1/2}
       \left(\int_\tau^{\tau+t} f(r)^2\,dr\right)^{1/2}
 \le \kappa^{-1/2}\|f\|_2.
 \tag{CAP10}
\]
Here the variation norm is total variation mass, without a factor \(1/2\). The same estimate holds after any common independent observation, including every positive copy horizon and its zero-copy physical limit.

The martingale observation also gives a genuine change-of-law interpretation on each fixed diagonal. If the source marks are even in \(w\), the terminal tilt by \(W^L\) changes the predictable physical row to
\[
 K_s^L(w)=K_s(w)
             +\frac{f(L-s)}{W_{s-}^L}\Gamma_s(w).
 \tag{CAP11}
\]
It is still even and stable-comparable, with constants retaining
\(\theta,\|f\|_\infty,\kappa\) and the source data. This is a separately identified actual law, not permission to transfer an unpaid source budget to it. For noneven source marks, the even-row assertion in (CAP11) is unavailable. The population identities CAP1--10 do not require source evenness.

## 5. Complete signed spatial-current transfer by the four faces

Let \(p_i\) and \(P_i\) be the ordinary and CAP copied spatial densities. Let \(E=\int p_1^2/(p_0+p_1)\), \(E_f=\int P_1^2/(P_0+P_1)\), and \(d_f=E_f-E\). The ordinary floor makes \(P\ge\theta p\). More importantly, CAP3 vanishes, and the reflected-copy kernel equation gives exactly
\[
 D P_i=-\operatorname{div}J_{f,i},\qquad
 D p_i=-\operatorname{div}J_i.
\]
Both fluxes include the physical and copy velocities. Therefore
\[
                       D E_f={\cal W}_f,\qquad D E={\cal W}.
 \tag{CAP12}
\]
There is no affine refit square in this directed identity: it has been cancelled by the explicit horizon derivative of the positive population, not discarded from a fixed population.

At each fixed smooth \(f\), the actual weight is bounded by
\(1+\kappa^{-1}\|f\|_\infty N_\Gamma([0,T])\). CST's weighted local-moment and output-cutoff construction therefore applies on every positive-copy rectangle. It defines the genuine signed currents before the lower copy face is sent to zero. Its constants may depend on the fixed profile \(f\). The construction uses the actual original row and its full tails.

For \(w(t,\tau)=e^{-a(t-t_*+\tau)}\), \(a>0\), on
\([t_*,T]\times[\tau_0,H]\), one has \(Dw=0\), so
\[
 {\cal W}_{f,w}-{\cal W}_w={\cal B}_w(d_f).
 \tag{CAP13}
\]
The right side has all FOUR faces:
\[
 \begin{aligned}
 {\cal B}_w(d)
  ={}&e^{-a(T-t_*)}\int_{\tau_0}^H e^{-a\tau}d(T,\tau)\,d\tau
       -\int_{\tau_0}^H e^{-a\tau}d(t_*,\tau)\,d\tau\\
    &+e^{-a\tau_0}\int_{t_*}^T e^{-a(t-t_*)}d(t,\tau_0)\,dt
       -e^{-aH}\int_{t_*}^T e^{-a(t-t_*)}d(t,H)\,dt.
 \end{aligned}
\]
The initial face is exactly zero only if \(t_*=0\). At a later physical block it is retained and estimated.

The binary perspective is Lipschitz in its two colored masses. CAP10 consequently gives
\[
 |{\cal W}_{f,w}-{\cal W}_w|
       \le \frac{4}{a\sqrt\kappa}\|f\|_2.
 \tag{CAP14}
\]
The constant can be sharpened using the finite side lengths. Its useful feature is that it is uniform as \(\tau_0\downarrow0\), with no inverse-age reaction factor. These are comparisons of the complete signed currents, not of their positive parts.

At zero copy, the information faces converge to the physical posterior information. For fixed measures this follows by approximating the physical posterior by bounded continuous tests in the Bayes-risk characterization; the positive approximate-identity copy converges on those tests. CAP's measures also vary continuously in total variation with \(\tau\), by the smooth deterministic weight. Dominated convergence handles the time faces. Thus the comparison is compatible with the true physical lower face; no zero-copy density is assumed.

## 6. The unavoidable age cost

Define the age mass and its \(q\)-th moment by
\[
 A_f(t,\tau)=\int_0^t f(\tau+u)\,du,\qquad
 M_{q,f}(t,\tau)=\int_0^t u^q f(\tau+u)\,du,\quad q>0.
\]
Take \(t_1=t_0+H-\tau_0\), so \(t_1+\tau_0=t_0+H\). Positivity gives
\[
 M_{q,f}(t_1,\tau_0)
    \ge (H-\tau_0)^q A_f(t_0,H).
 \tag{CAP15}
\]
Indeed the entire age mass at \((t_0,H)\) comes from \(r\in[H,H+t_0]\). At the fine-copy point on the same diagonal, this same mass has physical age \(r-\tau_0\ge H-\tau_0\).

In particular, retaining a positive amount of cohort at a fixed macroscopic copy horizon forces macroscopic physical ages at the fine-copy face. It cannot simultaneously use the small-age moments underlying RSC's near-zero-copy Taylor transfer. CAP15 is a method obstruction for that particular estimate, not a statement that all signed cancellations for these populations are impossible.

There is a second quantitative constraint:
\[
 A_f(t,\tau)^2
       \le t\int_\tau^{\tau+t}f(r)^2\,dr.
 \tag{CAP16}
\]
Hence obtaining an order-one cohort mass while making CAP10 arbitrarily small requires a long physical source history. On a fixed physical horizon, small \(\|f\|_2\) makes the cohort contribution small as well. A broad \(f\) on an earlier long history may have small \(\|f\|_2\) and order-one cohort mass on a later short block, but that later block's actual source budgets, initialization, and all four faces must be supplied. CAP14 does not supply those premises.

## 7. Raw physical fidelity and the remaining current obligation

For this subsection additionally retain RTC's fixed even-bump domination of the completed source marks. On its actual TSC law, a fixed bounded \(f\) retains the physical common raw decoder. Write \({\cal C}_t\) for RTC's full absolute second-difference curvature of the reflected raw profile, which its increasing compensator pays. The conditional postsource curvature estimate used in RTC gives
\[
 \int_0^T\mathbb E[W_{t,\tau}\,{\cal C}_t]\,dt
       \le C_T(1+\|f\|_\infty)\alpha
 \tag{CAP17}
\]
uniformly in \(\tau\), with constants retaining the fixed source data. To see this, bound the age coefficient by \(\|f\|_\infty\), apply the conditional cumulative curvature estimate after each TRUE source birth, then integrate its paid postbirth deficit. The ordinary term uses the original curvature budget. No curvature is assumed at the receiver birth itself.

RTC's uniform cohort velocity tail and receiver averaging then give the time-integrated decoder error
\[
 \operatorname{Err}_{[0,T]}(\rho_{\cdot,\tau})
   \le C_T\bigl[(1+\|f\|_\infty)R^\sigma\alpha+R^{-\sigma}\bigr].
 \tag{CAP18}
\]
The positive ordinary floor also pays the physical old-weighted refit, by the exact RPF argument, with loss at most \(1/\theta\). All these assertions are for fixed completed source and fixed physical horizon; no uniform long-history budget is being silently substituted into CAP16.

The resulting interface is concrete: one may work with a positive, spatially reaction-free, finite-clock family whose genuine complete signed current transfers by CAP14 and whose physical decoder is paid by CAP18. What remains is a favorable estimate for that family's FULL copied current or full-phase source response, preserving its true receiver law and copy faces. Small physical decoder error alone does not pay those copied terms. The construction neither closes communication nor changes the unrestricted target.
