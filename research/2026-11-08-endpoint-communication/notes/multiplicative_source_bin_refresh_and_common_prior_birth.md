# Multiplicative sources with a refreshed bin have one common birth prior

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: RBP.
Status: **new actual marked-population construction and information identities; independent audit requested.**
The positive-age current estimate and the unrestricted target remain open.

## 1. Purpose and scope

The normalized EAS, GSB and FAR birth bounds use the SAME incoming prior across all revealed bins. Applying separate multiplicative likelihoods to those bins generally destroys that premise. The construction here uses ONE physical likelihood and refreshes a recorded bin only at the added source events. Every outgoing birth bin then has the same weighted incoming prior.

There is a price: the recorded bin changes at a source event. Its revealed spatial source is not zero. This note keeps that source and all four faces explicitly. The unlabelled spatial projection still has zero source.

Inputs read are MAS, multiplicative_aligned_segment_source_and_selfconsistent_row.md, blob 52b04ca379551a62d9a52c362027edb4f80258ac; EAS 82d96c4214e4f1670b56d9ffdcda025aee382d0f; GSB cfb435dc4e0f691e35cec53661e0001c5776df42; FAR, full_scalar_flux_annular_reveal_and_normalized_birth.md, blob db7602eb027fb385a6367eb568d494b47da9d89e; and SLC 6f839e31065f19a7f1d23f904088410ed41dde6e. Cohort_decoder independently identified the additive-source square in Section 6 and agreed not to duplicate this general construction.

Work with one given conservative actual kinetic law with immutable bit \(I\), original predictable increment-even row \(k_t(w)\in[\lambda,\Lambda]\), and no continuous velocity noise or symmetric-truncation drift. Newly introduced source coins and bin labels are not fed back into that original row. They may be correlated with it after conditioning.

Let \(\mathcal N(ds,dw)\) be a genuine additive finite channel of the original jumps, with compensator
\(\kappa\Gamma(w)dw\,ds\), where \(\Gamma\) is a probability density. The rest of the original jump law is untouched.

Fix bin probabilities \(q_j>0\), \(\sum_jq_j=1\), and predictable nonnegative receiving-increment kernels \(h_j(z,w)\), depending on the original incoming history but not on the newly introduced bin. Assume
\[
 d_j(z)=\int h_j(z,w)dw\le1,\quad
 h(z,w)=\sum_jq_jh_j(z,w),\quad d(z)=\int h(z,w)dw\le1.
 \tag{RBP1}
\]
The kernels need not be even. Assume \(h\ll\Gamma\), and, for some fixed \(1<p\le2\),
\[
 H(z,w)=h(z,w)/\Gamma(w),\qquad
 Q_p=\sup_z\int H(z,w)^p\Gamma(w)dw<\infty .
 \tag{RBP2}
\]
These are actual event marks, with true receivers and true physical continuations.

## 2. One positive likelihood for the entire physical population

Fix \(f\ge0\), smooth with the stated finite norms, and
\(F_0=\int_0^\infty f<\infty\). On a fixed diagonal \(L=t+\tau\), define
\[
 W_t^L
 =\exp\!\left[-\int_0^t f(L-s)d(Z_{s-})ds\right]
   \prod_{(s,w)\in\mathcal N,\ s\le t}
             \left(1+\frac{f(L-s)}{\kappa}H(Z_{s-},w)\right).
 \tag{RBP3}
\]
The source has finite activity on finite horizons, so the product is literal. Its stochastic differential is
\[
 dW_t^L=W_{t-}^L\frac{f(L-t)}{\kappa}
           \int H(Z_{t-},w)
                    [\mathcal N(dt,dw)-\kappa\Gamma(w)dw\,dt].
\]
The compensator gives \(W^L\ge e^{-F_0}\). Moreover
\[
 \mathbb E[(W_t^L)^p]\le
      \exp\!\left(C_pQ_p\kappa^{1-p}
                          \int_{L-t}^L f(r)^pdr\right).
 \tag{RBP4}
\]
To prove this, stop the likelihood, apply the jump product formula to \(W^p\), and use
\((1+x)^p-1-px\le C_px^p\), \(x\ge0\), \(1<p\le2\).
Gronwall gives a bound independent of the stopping threshold. Uniform integrability then makes \(W^L\) a true martingale, also conditionally on \(I\). Thus the physical diagonal law \(Q^L\), with density \(W_t^L\) up to time \(t\), preserves the original tag masses.

Under this law the selected channel has compensator
\[
             [\kappa\Gamma(w)+f(L-t)h(Z_{t-},w)]dw\,dt.
 \tag{RBP5}
\]
This is an exact marked Girsanov/product identity. It does not assert that a generally noneven extra source is an admissible even original row.

## 3. Refresh the bin only on the added part

Initially sample \(J_0\) independently with probabilities \(q_j\). At each event of the selected channel attach fresh auxiliary uniforms. Under \(Q^L\), classify the event as added with probability
\[
 \frac{f(L-t)h(z,w)}{\kappa\Gamma(w)+f(L-t)h(z,w)}.
\]
If it is not added, leave \(J\) unchanged. If it is added, set \(J_t=j\) with conditional probability
\[
                         \frac{q_jh_j(z,w)}{h(z,w)}.
 \tag{RBP6}
\]
The event \(h=0\) is never classified as added. Countable categorical sampling is measurable by cumulative probabilities. The added count has total predictable rate \(f(L-t)d(z)\le f(L-t)\).

The original physical event and its future are retained in every case. This is an auxiliary labelling of the actual weighted law; it does not manufacture a new endpoint. Its joint generator consists of the original bulk row with the bin fixed, plus
\[
 f(L-t)\sum_jq_j\int h_j(z,w)
       [\phi(z+(0,w),j)-\phi(z,\ell)]dw
 \tag{RBP7}
\]
from an incoming bin \(\ell\).

Let \(\rho_{t,\tau}^{i,\ell}\) be the resulting joint population, and let
\(\bar\rho^i=\sum_\ell\rho^{i,\ell}\) retain the entire original physical history but hide the auxiliary bin. Then the TRUE source birth in bin \(j\) is
\[
                       g_j^i=q_j G_j[\bar\rho^i],
 \qquad
 m_j^i=d(z)\rho^{i,j}.
 \tag{RBP8}
\]
Here \(G_j\) uses \(h_j\) at the actual incoming history and its true POSTstate. The directed source is \(f(\tau)(g_j-m_j)\). In particular EVERY outgoing bin uses the SAME prior \(\bar\rho\). The bin need not be independent of the physical state or tag at later times.

The individual bin tag masses need not be conserved. The total masses after summing bins are:
\[
                  \sum_j\int g_j^i=\sum_j\int m_j^i
                                           =\int d(z)\bar\rho^i(dz).
 \tag{RBP9}
\]
This is the cancellation used below.

All formulas are first obtained along each fixed \(L\). Changing coordinates to \((t,L)\) proves their weak \(D=\partial_t-\partial_\tau\) identities. The source classifications may depend nonsmoothly on \(L\) pathwise; no derivative of their thresholds is inserted. For fixed kernels and smooth \(f\), deterministic-\(L\) continuity in law follows from the finite event count, continuity of the thresholds, and the uniform likelihood moment. Thus the usual exterior-face limits are available at fixed parameters.

## 4. The no-added-event population pays a joint coarse-risk floor

There is an exact useful subpopulation. Conditional on the underlying original path, the product of the probabilities of classifying all its selected events as ordinary is
\[
       \prod_{(s,w)\in\mathcal N}
           \left(1+\frac{f(L-s)}{\kappa}H(Z_{s-},w)\right)^{-1}.
\]
Multiplication by RBP3 cancels the whole product. On that event the initial independent bin has never changed. Consequently
\[
 \rho_{t,\tau}^{\,i,j}
 \ \ge\
 q_j\,\mathbb E\!\left[
  1_{\{I=i\}}\exp\!\left(-\int_0^t f(L-s)d(Z_{s-})ds\right)
                                            \delta_{Z_t}\right]
 \ \ge\ e^{-F_0}q_j\mu_t^i .                     \tag{RBP10}
\]
This is a pointwise measure inequality, before and after any common independent copy. It is not an inference from a small likelihood variance or from an independent later label.

For copied phase densities, define binary risk
\[
 r(\rho)=\sum_j\int\frac{\rho_{0,j}\rho_{1,j}}{\rho_{0,j}+\rho_{1,j}} .
\]
The integrand is increasing in both arguments and homogeneous, so
\[
                         r(\rho)\ge e^{-F_0}r(\mu).
 \tag{RBP11}
\]
Thus any legitimate ordinary coarse-copy risk floor supplies one for the refreshed population. At a fixed finite physical horizon, sufficiently broad additive kinetic copying makes \(r(\mu)\) approach the product of the two original tag masses, by tightness and translation continuity of the fixed copy kernel. The actual differing physical times on a diagonal remain part of this statement.

For a protocol whose total clock is not uniformly finite, the first inequality of RBP10 still gives its displayed interval-dependent floor. A uniform floor is not claimed without bounding that interval's integral.

## 5. Exact source square, finite positive log clock, and four faces

Copy the phase with the same joint independent kinetic copy and retain \(J\) exactly. Let \(b_j\) be the actual copied posterior of \(I\). For a colored measure \(a=(a_{0,j},a_{1,j})\), put
\[
 {\rm Err}_a(b)=\sum_j\int
                      [a_{0,j}b_j^2+a_{1,j}(1-b_j)^2].
\]
The total first-tag-mass cancellation in RBP9 gives the exact source contribution to binary information:
\[
                  S_{\rm ph}
                  =f(\tau)[{\rm Err}_m(b)-{\rm Err}_g(b)].
 \tag{RBP12}
\]
Although it does not cancel separately in each bin, it cancels after summation. The incoming measure obeys \(m\le\rho\), before and after copy. Therefore
\[
 S_{\rm ph}\le f(\tau)
      \{r(\rho)-r(g)-R(g,\rho)\}\le f(\tau)r(\rho),
 \quad
 R(g,\rho)=\sum_j\int g_j(b_{g,j}-b_j)^2 .
 \tag{RBP13}
\]
Both the literal birth risk and its actual receiving refit remain in this identity.

Let \(\mathcal T_k^J\) denote the genuine joint-phase residual current of the ORIGINAL bulk row, with the bin fixed in that bulk. Then
\[
              D E(\rho)=\mathcal T_k^J+S_{\rm ph}. \tag{RBP14}
\]
For \(\eta\ge0\), the positive source allowance satisfies
\(S_{\rm ph}/(r+\eta)\le f\).
On a diagonal, with its actual endpoint times,
\[
 \int_{\tau_0}^{H}
        \frac{\mathcal T_k^J(t_0-\tau,\tau)}{r+\eta}\,d\tau
 \ge
 \log\frac{r(t_0-H,H)+\eta}{r(t_0-\tau_0,\tau_0)+\eta}
                                  -\int_{\tau_0}^{H}f(\tau)d\tau .
 \tag{RBP15}
\]
Thus the source pays a finite positive logarithmic clock without an ordinary-population refit or a separate joint-TV reveal bound.

On a rectangle and with \(D w=0\),
\[
       \int w\mathcal T_k^J=\mathcal B_w(E(\rho))
                                      -\int wS_{\rm ph}.         \tag{RBP16}
\]
The boundary functional has the final and initial physical-time faces, the lower copy face, and the upper copy face, with the signs in CAP13. A later physical block has a genuine nonzero initial face.

The PHYSICAL row under \(Q^L\) is \(k+fh/\nu\), when written in density notation. If one uses that complete row while pretending the bin stays fixed, one must additionally retain the postreceiver label-update correction in RBP7. It is not valid to replace \(\mathcal T_k^J+S_{\rm ph}\) by the frozen-bin current of the complete row and discard that correction.

## 6. The revealed spatial source and the special additive sign

Project to \((X,I,J)\). The added event leaves \(X,I\) unchanged but may change \(J\). Its source is
\[
 g_{X,j}^i=q_j\int d_j(z)\,\bar\rho^i(dx,dv,d{\rm history}),
 \qquad
 m_{X,j}^i=\int d(z)\,\rho^{i,j}(dx,dv,d{\rm history}).
 \tag{RBP17}
\]
In general these are different. Its information contribution is exactly
\[
 S_X=f[{\rm Err}_{m_X}(b_X)-{\rm Err}_{g_X}(b_X)]
                                      \le f\,r(\rho_X).
 \tag{RBP18}
\]
The spatial current identity is \(D E_X=\mathcal W_X^J+S_X\), not \(D E_X=\mathcal W_X^J\).

After HIDING the bin, both source projections coincide at \((X,I)\), so the unlabelled spatial source is zero. If
\(G=E(X,J)-E(X)\) is the extra bin information, then the exact comparison is
\[
                 D G=\mathcal W_X^J-\mathcal W_X+S_X .
 \tag{RBP19}
\]
All four faces and \(S_X\) are retained in its integrated version. A finite unnormalized source variation does not by itself bound a difference of normalized currents.

There is a stronger sign when \(h_j(z,w)=\Gamma_j(w)\) are fixed additive probabilities. Then \(d=1\), and the full observed source is a COMMON Markov channel
\((o,\ell)\mapsto(o+(0,w),j)\), with law \(q_j\Gamma_j(w)dw\).
This statement follows from exact commutation with the independent copy; it is not true for a general hidden-history row.

The conditional-expectation square yields
\[
 S_{\rm ph}
  =-f\sum_{\ell,j}q_j\int
       \rho_\ell(o)\Gamma_j(w)
          [b_j(o+(0,w))-b_\ell(o)]^2\,do\,dw\le0 . \tag{RBP20}
\]
The corresponding spatial label reset has
\[
 S_X
   =-f\sum_{\ell,j}q_j\int
       \rho_{X,\ell}(x)[b_{X,j}(x)-b_{X,\ell}(x)]^2dx\le0.
 \tag{RBP21}
\]
These are exact squares for the current population, not source-birth score propagation. In this additive case the source term may be omitted in the favorable direction of RBP15 even if a particular protocol has a large integrated clock, provided its finite-parameter law and endpoint budgets are independently supplied.

## 7. Same-prior birth theorems now apply exactly

At every \((t,\tau)\), RBP8 has the common prior \(\bar\rho_{t,\tau}\). Therefore:

- GSB's additive gamma-bin bound applies to its actual revealed literal birth;
- EAS's enhanced finite-annulus bound applies to its actual row-dependent literal birth;
- FAR's scalar full-flux-plus-background bound applies to its actual receiving-localized literal birth.

The uniform pointwise-in-\(\tau\) bounds in those results do not require that this prior remain fixed as \(\tau\) varies. The SAME prior is needed across bins at each parameter value, and RBP8 supplies exactly that condition. Thus their integrated normalized birth bounds continue to hold along the actual diagonals with this changing prior.

For FAR, the aggregate mark assumption RBP2 follows for any fixed \(1<p<(1+\sigma)/2\) from the summable \(L^p\) roots proved in FAR18 and Minkowski. This uses one aggregate likelihood; no separate bin likelihood is introduced.

For EAS, the aggregate kernel is bounded by a structural multiple of the GSB gamma source at the same outer radius. Its mark is bounded, so RBP4 is available with \(p=2\). Its kernels are even. If \(fR^\sigma\) is sufficiently small, the additional physical density \(fh\) is bounded by a small fixed fraction of the original stable lower floor. The complete physical row then stays in the same admissible class, with a retained strict raw TSC curvature margin exactly as in MAS Section 5. This last assertion is about the physical law; the label correction in Section 5 remains necessary for its revealed current.

The birth scores are still literal-birth scores. RBP does not propagate them through positive physical age and does not identify the cohort posterior with the birth posterior in RBP13.

## 8. Native bounded-decoder fidelity and current realization

There is a simple native transfer which does not require a weighted raw-curvature estimate. Suppose the original actual law has a bounded deterministic decoder \(F_\alpha(t,Z)\in[0,1]\) with
\[
             \mathbb E_P|I-F_\alpha(t,Z_t)|\le\epsilon_\alpha,
                \qquad \epsilon_\alpha\longrightarrow0 .
\]
The label can be ignored. Hölder's inequality and RBP4 give
\[
 \mathbb E_{Q^L}|I-F_\alpha(t,Z_t)|
   \le\left(\mathbb E_P(W_t^L)^p\right)^{1/p}
                                  \epsilon_\alpha^{\,1-1/p}.
 \tag{RBP22}
\]
The same estimate holds on a fixed time block by Hölder in time and probability. Hence a uniform likelihood moment transfers the native bounded physical decoder with its actual, possibly slower exponent. No unbounded raw curvature is transferred by this argument.

For the native bounded continuous common phase decoder, the positive-copy face converges to the physical face at fixed \(\alpha\), by the common approximate-identity copy and the fixed-parameter likelihood/label continuity. Thus RBP22 and RBP11 supply the fine and coarse risk premises needed by RBP15. When the even EAS perturbation retains MAS's strict TSC margin, its stronger direct native field and curvature estimates can be used instead of RBP22.

All phase identities first hold for compact smooth tests and positive copy floor. To realize global spatial currents, retain the applicable CST/SFC output-cutoff and moment hypotheses. They are supplied directly by the bounded even complete row in the EAS specialization. In FAR's scalar \(\sigma>1\) case, its aggregate source receivers have conditional first moment at most \(C(1+|v|)\); the original stable upper bound and finite added rate give finite first moments under \(Q^L\) by the usual stopped Lyapunov/Gronwall estimate. That provides the physical spatial-flux realization there as well. A general abstract kernel satisfying only RBP1--2 is not claimed to have those spatial moments automatically.

## 9. Exact gain and remaining gate

One multiplicative source plus a refreshed bin supplies the common weighted prior needed by normalized revealed birth estimates. It also supplies an exact no-added-event joint floor, a finite positive logarithmic source clock, native bounded-decoder inheritance, and a precise additional spatial label source.

The remaining problem is concrete: bound the SAME live current \(\mathcal T_k^J\), or the correctly labelled complete-row current, using the literal birth budget and the negative birth/refit term in RBP13. The positive-age coefficient covariance and the birth/cohort refit have not disappeared. Any comparison to an unlabelled spatial current must additionally retain RBP18--19. This construction strengthens the source interface; it is not a proof of common occupation or of the unrestricted Hölder target.

