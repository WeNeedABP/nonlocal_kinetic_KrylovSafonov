# Ordered Galilean envelopes with a constant upper core

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Status: complete auxiliary construction and quantitative gate; independent audit requested.
Abbreviation: OEG. The exact target remains unresolved.

The useful ordering is a high SUP envelope and a low INF envelope. Replacing their small-jump row by the constant UPPER value has a paid one-sided error. Widening the outer rows also preserves a full absolute-curvature budget. Consequently the two new actual laws possess one common spatial decoder without transferring a decoder from the old laws. The remaining obstacle is obtaining a sufficiently large overlap of these full-stable-tail laws uniformly as the core radius tends to zero.

## OEG1. Native input, parameters, and conventions

Use the native classical failure sequence from `root_native_classical_failure_interface.md` (NCI), before any separate smooth realization. Fix a sufficiently small exponent

\[
 0<\alpha<\alpha _0<\min(1,\sigma)/16,
 \qquad p=1+\sigma,\qquad \kappa=2-\sigma.
\]

On a fixed buffered strip `0 <= t <= T+b_0`, the reflected native fields `W_n` obey

\[
 (\partial_t+v\cdot\nabla_x)W_n+L_{k_n}W_n=-h_n,
 \quad \lambda\le k_n\le\Lambda,
 \quad \|h_n\|_\infty\longrightarrow0.                  \tag{OEG1}
\]

The source identity may hold only almost everywhere. Inside growing classical phase boxes, `W_n` converges uniformly to the sharp field `U_alpha`, and its same-time seminorm for

\[
 \rho_0(a,w)=(|w|^8+|a|^{8/p})^{1/8}
\]

is at most `1+kappa_n`, with `kappa_n -> 0`. The original full receiving values have the global polynomial bound NCI6. The field is not made classical outside its native classical region.

Set

\[
 \nu(dw)=|w|^{-d-\sigma}dw,\quad
 L_kF=\frac12\int\delta_w^2F\,k(w)\nu(dw),\quad
 \ell=\lambda/2,\quad u=\Lambda+\lambda/2.
\]

Fix `0 < r <= 1` and `b >= 1` BEFORE sending `n` to infinity. Here `b` is the envelope parameter and is unrelated to the time buffer `b_0`. The useful iterated limits below are first `n -> infinity`, then `alpha -> 0`, and finally, when stated, `r -> 0` with `b=b(r)`.

## OEG2. Galilean envelopes and their native contact identities

Define

\[
 \begin{split}
 G_n(t,x,v)&=\sup_{a,w}\{W_n(t,x+a+t w,v+w)
                      -\alpha b(|a|^2+|w|^2)\},\\
 H_n(t,x,v)&=\inf_{a,w}\{W_n(t,x+a+t w,v+w)
                      +\alpha b(|a|^2+|w|^2)\}.
 \end{split}                                                   \tag{OEG2}
\]

In the variables `(Y=x-tv,V=v)`, these are ordinary quadratic sup and inf convolutions. They satisfy

\[
 H_n\le W_n\le G_n.                                           \tag{OEG3}
\]

Thus the low envelope retains a low anchor and the high envelope retains a high anchor in the useful direction.

The global polynomial bound, with exponent less than two, dominates the quadratic penalties at infinity. On every fixed center compact, all optimizing sequences lie in a fixed input compact, uniformly in `n` once the parameters are fixed. Eventually that input compact is native classical. Extrema are then attained. On growing center boxes one obtains the same statement by slowing the NCI diagonal: the possible displacement is bounded by a parameter-dependent sublinear power of the center radius plus a parameter-dependent constant. All required input and receiving boxes can therefore be placed inside the growing native classical region.

The envelopes are locally Lipschitz in phase. In Galilean coordinates they are locally Lipschitz in time, because the native time derivative there is the continuous transport derivative `T W_n`. At almost every differentiability point, the usual maximum/minimum difference-quotient argument gives, at any active input `z_*`,

\[
 T G_n(t,z)=T W_n(t,z_*),\qquad
 T H_n(t,z)=T W_n(t,z_*).                                     \tag{OEG4}
\]

Choosing the SAME active shift at both receiving points yields, for every velocity increment `q`,

\[
 \delta_q^2G_n(t,z)\ge\delta_q^2W_n(t,z_*),\qquad
 \delta_q^2H_n(t,z)\le\delta_q^2W_n(t,z_*).                   \tag{OEG5}
\]

The quadratic envelopes also have the one-sided physical-velocity curvatures

\[
 \delta_q^2G_n(t,x,v)\ge-2\alpha b(1+t^2)|q|^2,\qquad
 \delta_q^2H_n(t,x,v)\le 2\alpha b(1+t^2)|q|^2.               \tag{OEG6}
\]

Indeed a fixed physical velocity increment becomes the Galilean phase increment `(-tq,q)`.

### Essential-source and Borel-tail repair

It would be invalid to evaluate an essential source bound directly at an active input: the contact map can collapse onto an exceptional source set. Here is the needed repair.

At a compact set of possible active inputs, truncate the original extremal operators to `|q| <= R_n`, with every such receiver still in the native classical region. These truncated extremals and `T W_n` are continuous. Their almost-everywhere inequalities therefore extend to every input point. The omitted tail is bounded, using the original polynomial receiving bound, by

\[
 C\{(1+M_n)^\alpha R_n^{-\sigma}+R_n^{\alpha-\sigma}\},        \tag{OEG7}
\]

where `M_n` bounds the input radius. Choose nested radii with `M_n <= R_n -> infinity`, with both boxes strictly inside the native classical region, by a slow diagonal. Reintroducing the original tail gives the everywhere input inequalities

\[
 T W_n+\mathcal M^+_{\lambda,\Lambda}W_n\ge-\eta_n,
 \qquad
 T W_n+\mathcal M^-_{\lambda,\Lambda}W_n\le\eta_n,
 \qquad\eta_n\longrightarrow0.                            \tag{OEG8}
\]

The allowance includes the original essential source norm. No continuity of the full Borel-tail extremal is asserted. Combining OEG4--5 with OEG8 gives the corresponding envelope inequalities almost everywhere at the valid centers.

For the weak Dynkin argument below, take an auxiliary common smooth cutoff `chi_n(x,v)`, between zero and one, equal to one on an expanding neighborhood of the stopped source box and its core receiving margin, and supported where ALL active inputs are native classical. Replace the two auxiliary envelopes by `chi_n G_n` and `chi_n H_n`. Continue to denote them by `G_n,H_n`. This is only an auxiliary envelope cutoff, not a change to the original native equation. It preserves `H_n <= G_n`, does not change the source/contact calculation in the inner box, and changes full receiving integrals there by another vanishing polynomial tail allowance of the form OEG7. Its support and active-input boxes can be accommodated by the same slow diagonal. The resulting auxiliary envelopes are bounded, globally Lipschitz in phase and buffered time for each fixed `n`; no uniform Lipschitz constant in `n` is claimed.

## OEG3. Constant upper core, widened outer rows, and full curvature

For the high envelope choose the Borel even multiplier

\[
 k^G_{n,r}(t,z,q)=
 \begin{cases}
 u,&|q|\le r,\\
 u,&|q|>r,\ \delta_q^2G_n(t,z)\ge0,\\
 \ell,&|q|>r,\ \delta_q^2G_n(t,z)<0.
 \end{cases}                                                \tag{OEG9}
\]

For the low envelope use `u` on the core, and use `ell` on positive and `u` on negative outer second differences. Outside the valid source neighborhood either row can be extended by the constant `u`.

Write

\[
 \mathcal W_F(t,z)=\int|\delta_q^2F(t,z)|\nu(dq).
\]

At the valid sources the precise inequalities are

\[
 \begin{split}
 T G_n+L_{k^G_{n,r}}G_n
 &\ge {\lambda\over4}\mathcal W_{G_n}
       -C\alpha b(1+t^2)r^\kappa-\eta_n,\\
 T H_n+L_{k^H_{n,r}}H_n
 &\le-{\lambda\over4}\mathcal W_{H_n}
       +C\alpha b(1+t^2)r^\kappa+\eta_n.
 \end{split}                                                \tag{OEG10}
\]

Here and below a structural constant absorbs the integral of `|q|^2 nu(dq)` on the unit ball.

For completeness, write `P=(delta^2 F)_+` and `N=(delta^2 F)_-`. On the outer region, the high widened row exceeds the original maximal integrand by `lambda(P+N)/4`; the low widened row is below the original minimal integrand by the same amount. On the core, the high difference is EXACTLY

\[
 {\lambda\over4}(P+N)-{\Lambda\over2}N,
\]

and the low difference is EXACTLY

\[
 -{\lambda\over4}(P+N)+{\Lambda\over2}P.
\]

OEG6 bounds the respective harmful signs. This proves OEG10 and explains why the constant UPPER core is useful here. The inequalities retain full absolute curvature, including the core; they are stronger than a mere truncated-curvature estimate.

## OEG4. Literal laws and a weak Dynkin interface for nonsmooth envelopes

For each fixed `n,r,alpha,b`, both rows have a literal construction: an additive truncated-stable inner driver with multiplier `u` on `|q| <= r`, and a finite outer potential Poisson clock with multiplier `u` on `|q|>r`, followed by the Borel acceptance rule `k/u`. Exact transport is `X'=V`. This construction uses the actual row in OEG9 and its low counterpart.

At every positive deterministic time the phase law is absolutely continuous. Conditional on the last of finitely many potential outer proposals before that time, the final interval is an additive truncated-stable kinetic evolution of positive age, independent of its starting history. That evolution has a phase density. One direct verification is that its Fourier exponent is bounded below by

\[
 c\int_0^h|\eta+a\xi|^\sigma da-C h r^{-\sigma},
\]

which gives an integrable Fourier transform for every `h>0`. Therefore the actual `dt` occupation, and every stopped suboccupation, ignore joint Lebesgue-null source sets. No uniform bound as the final interval shrinks is needed.

The envelopes are not called classical. Instead, the constant-core generator belongs to `L^1_loc`. Their locally semiconvex or semiconcave phase Hessians are finite signed measures on compact sets; the second-difference representation gives an `L^1` bound proportional to `|q|^2` after integrating over a compact source set. Integrating this against `nu` on the core is finite because `sigma<2`. The auxiliary smooth cutoff preserves the local measure-Hessian property. The outer operator is bounded for fixed `n,r`. Thus OEG10 is a legitimate distributional LINEAR inequality for the already selected row.

Mollify this LINEAR inequality, not the Pucci inequality. Use a smooth phase mollifier and a one-sided future time mollifier inside the available buffer. At stopped sources a fixed positive distance inside the valid neighborhood:

- The constant inner generator commutes with convolution.
- The transport commutator is bounded by `C delta Lip_x(F)` and tends uniformly to zero.
- For the finite outer operator,
  `L_out^k(F*eta_delta) - (L_out^k F)*eta_delta` is uniformly bounded for fixed `n,r`, and tends to zero almost everywhere. The first replacement uses uniform convergence of the globally Lipschitz `F*eta_delta` to `F`; the second is ordinary Lebesgue differentiation of the bounded Borel function `L_out^k F`.

Apply ordinary stopped Dynkin to the smooth envelope on its actual selected-row law. The bounded outer commutator vanishes in expectation by absolute continuity of the actual `dt` occupation. Endpoints converge uniformly, including the true post-jump exit. Fatou's lemma pays the nonnegative mollified curvature term. This proves OEG10 in integrated Dynkin form without asserting that nonlinear extremals commute with mollification or that arbitrary mollification preserves a viscosity inequality.

Let `zeta_n` be the exit from an expanding inner valid phase box, and let `S <= T wedge zeta_n` be any bounded stopping time for its OWN actual law. Put

\[
 F_{n,0}=H_n,\quad F_{n,1}=G_n,\quad
 Y_{n,0}=H_n,\quad Y_{n,1}=1-G_n.
\]

Then for either tag `i`,

\[
 E Y_{n,i}(S,Z_S)+{\lambda\over4}
 E\int_0^S\mathcal W_{F_{n,i}}(t,Z_t)dt
 \le E Y_{n,i}(0,Z_0)
    +C\alpha b r^\kappa(T+T^3)+T\eta_n.                    \tag{OEG11}
\]

No continuous joint-filtration coupling statement is used. The stopping time in OEG11 belongs to the individual constructed law.

## OEG5. Own-law near-bit and curvature budgets, uniform in b >= 1

Initialize tag zero and tag one with the same respective compact receiving laws used by NCI/DSC. By OEG3 their raw initial deficits are no larger than those of the native field, hence at most `C alpha+o_n(1)` in expectation.

The native sharp range estimate from AHB is

\[
 o_\alpha(t,z):=\operatorname{dist}(U_\alpha(t,z),[0,1])
 \le C_T\alpha[1+\log(2+|z|)](2+|z|)^\alpha.
\]

Fix `0<beta<min(1,sigma)`, with `alpha <= beta/8`. On every active input use native uniform convergence and

\[
 (1+\log R)R^\alpha\le C_\beta R^{\beta/2},\qquad R\ge1.
\]

The excess of the high envelope above one, and the deficit of the low envelope below zero, are bounded by the supremum of this overshoot minus the quadratic penalty. Since

\[
 \sup_{q\ge0}\{C_Tq^{\beta/2}-bq^2\}\le C_T\quad(b\ge1),
\]

and the other two overshoot signs are bounded by the native value at zero shift, both auxiliary envelopes satisfy, on their support,

\[
 \operatorname{dist}(F_{n,i}(t,z),[0,1])
       \le C_T\alpha(1+|z|)^{\beta/2}+o_n(1).               \tag{OEG12}
\]

The common cutoff between zero and one does not increase this distance. The bound is global after the cutoff. Its constant is independent of `b>=1` and `r`, while the slow native diagonal may depend on the fixed parameters.

All constructed rows lie between fixed stable bounds. Their fixed-horizon beta moments and the compact-initial maximal velocity estimate

\[
 P(\sup_{t\le T}|V_t|>R)\le C_T R^{-\sigma}                \tag{OEG13}
\]

are uniform in `n,b,r`. The full phase exit probability tends to zero as the valid box grows. The genuine post-jump exit is harmless: OEG12 and the polynomial native bound give uniform integrability, exactly as in NCI7. Combining these facts with OEG11 yields

\[
 \begin{split}
 \sup_{t\le T}E\big|\operatorname{clip}F_{n,i}(t,Z_t)-i\big|
 &\le C_T\alpha(1+b r^\kappa)+o_n(1),\\
 E\int_0^{T\wedge\zeta_n}\mathcal W_{F_{n,i}}(t,Z_t)dt
 &\le C_T\alpha(1+b r^\kappa)+o_n(1).
 \end{split}                                                \tag{OEG14}
\]

In the first line the law is continued after exit by its stated extension; its bounded clipped contribution after exit is absorbed in `o_n(1)`. The second line only claims the proved pre-exit curvature budget. The constants in OEG14 are independent of `b>=1,r`; the notation `C_T` includes the explicit horizon factors from OEG11 and the AHB range bound.

## OEG6. Exact sharp-modulus gap and its logarithmic size

At any center whose active inputs are in the sharp native region, subtract the two optimizing expressions in OEG2. The identity

\[
 |q_1|^2+|q_0|^2\ge\tfrac12|q_1-q_0|^2
\]

gives the precise variational upper bound

\[
 G_n-H_n\le\sup_{a,w}\left\{(1+\kappa_n)
          \rho_0(a+t w,w)^\alpha
          -{\alpha b\over2}(|a|^2+|w|^2)\right\}.           \tag{OEG15}
\]

This uses the sharp native modulus only between the two active inputs; it does not assume a sharp global exterior modulus.

Put

\[
 C_T^\circ=1+(1+T^2)^{1/(2p)},\quad
 q_\alpha=\alpha/p,\quad A_n=(1+\kappa_n)(C_T^\circ)^\alpha.
\]

For `R=(|a|^2+|w|^2)^(1/2)`,

\[
 \rho_0(a+t w,w)\le C_T^\circ\max(R,R^{1/p}).
\]

If `b >= 4(C_T^circ)^alpha_0` and `n` is large, the `R>=1` branch is decreasing. On `R<=1`, direct one-variable maximization gives

\[
 \boxed{\quad G_n-H_n\le M_{\alpha,b,T,n}:=
 (1-q_\alpha/2)A_n
 \left({A_n\over bp}\right)^{q_\alpha/(2-q_\alpha)}.\quad} \tag{OEG16}
\]

Let `M_{alpha,b,T}` denote the limit as `n -> infinity`. Its exact small-exponent expansion is

\[
 {1-M_{\alpha,b,T}\over\alpha}\longrightarrow
 D_{b,T}:={1+\log(bp)\over2p}-\log C_T^\circ.              \tag{OEG17}
\]

Choose `b` so `D_{b,T}>0`. Then for sufficiently small `alpha`, and subsequently sufficiently large `n`, the ordered envelopes have a positive gap deficit

\[
 \delta_{\alpha,b,T,n}:=1-M_{\alpha,b,T,n}>0,
 \qquad \delta/\alpha\longrightarrow D_{b,T}
\]

in the stated iterated limits. This grows like `alpha log b` before dividing by `alpha`. For reference, the velocity-only variational problem has the exact value

\[
 \sup_{R\ge0}\{R^\alpha-(B/2)R^2\}
       =(1-\alpha/2)(\alpha/B)^{\alpha/(2-\alpha)}.
\]

The joint formula OEG16 retains the transport shear and the spatial exponent; it is the one used here.

## OEG7. One common spatial decoder on the two NEW actual laws

This step does not compare paths with an old controlled law.

Fix the globally positive even finite kernel

\[
 J(w)=j_0(1+|w|)^{-d-\sigma}\le C\nu(w).
\]

Apply the deterministic even-paired calculation UCT6 to `H_n` on its own tag-zero law and to `G_n` on its own tag-one law. OEG12 pays the full receiver overshoot, and OEG14 pays the full absolute raw curvature. On the pre-exit occupations this yields

\[
 E_i\int_0^{T\wedge\zeta_n}\int J(w)
 \big|\operatorname{clip}F_{n,i}(t,X_t,V_t+w)-i\big|dw\,dt
       \le C_T\alpha(1+b r^\kappa)+o_n(1).                 \tag{OEG18}
\]

For `R>=1`, form TWO deterministic averages using the SAME velocity ball,

\[
 m_{n,0,R}(t,x)=\fint_{B_R}\operatorname{clip}H_n(t,x,c)dc,
 \quad
 m_{n,1,R}(t,x)=\fint_{B_R}\operatorname{clip}G_n(t,x,c)dc.
\]

The common-ball density comparison in UCT3 gives

\[
 E_i\int_0^{T\wedge\zeta_n}1_{\{|V_t|\le R\}}
 |m_{n,i,R}(t,X_t)-i|dt
       \le C_T R^\sigma\alpha(1+b r^\kappa)+o_n(1).         \tag{OEG19}
\]

At valid spatial centers, the clipping map is monotone and one-Lipschitz, while `H_n <= G_n`. Hence OEG16 implies

\[
 0\le m_{n,1,R}-m_{n,0,R}\le1-\delta.
\]

The sets

\[
 A_0=\{m_{n,0,R}\le\delta/4\},\qquad
 A_1=\{m_{n,1,R}\ge1-\delta/4\}
\]

are disjoint: belonging to both would force their difference to be at least `1-delta/2`, larger than `1-delta`. Choose one Borel decoder `a_n(t,x)` equal to zero on `A_0`, one on `A_1`, and arbitrarily elsewhere or outside the valid spatial region. OEG13, OEG19, and the vanishing exit probability prove

\[
 \boxed{\quad
 \sum_{i=0}^1E_i\int_0^T|a_n(t,X_t)-i|dt
 \le C_T\left\{ {R^\sigma\alpha(1+b r^\kappa)\over\delta}
                       +R^{-\sigma}\right\}
       +{o_n(1)\over\delta}.
 \quad}                                                     \tag{OEG20}
\]

In particular,

\[
 \limsup_{\alpha\downarrow0}\limsup_{n\to\infty}
 \sum_iE_i\int_0^T|a_n(t,X_t)-i|dt
 \le C_T\left\{{R^\sigma(1+b r^\kappa)\over D_{b,T}}
                        +R^{-\sigma}\right\}.             \tag{OEG21}
\]

When the right-hand ratio is small, optimize `R` to obtain

\[
 C_T\sqrt{\frac{1+b r^\kappa}{D_{b,T}}}.
\]

For any fixed `0<q<kappa`, the choice `b=r^{-q}` therefore gives, as `r -> 0` AFTER the preceding limits, a common decoder risk bounded by

\[
 C_T[\log(1/r)]^{-1/2}.                                    \tag{OEG22}
\]

All laws in this statement are the two actual native-envelope laws constructed in OEG4. The proof uses different high and low fields, their deterministic ordering, and their separate full-curvature ledgers. It does not assume a common coefficient row or a common scalar field on the mixture.

## OEG8. Exact remaining interface

The construction is not yet a contradiction. Its rows have full stable outer tails. At every fixed `r` the additive core provides a positive communication component, but the existing lower bound can shrink much faster than the risk in OEG22. No uniform overlap of all these full-tail laws has been proved here.

UDR provides a universal covariance-based overlap floor only after a bounded-maxjump family reaches its diffusive small-jump onset. Its onset may depend on the fixed inner ratio. Passing OEG to that setting must pay the large-jump suppression or a different actual-law tail mechanism, the physical horizon/range cost, and the transformed envelope penalties. A likelihood factor `exp(CN)`, an ancient-horizon debit, or a class-dependent onset cannot be omitted. OEG20 removes the OLD-law decoder-fidelity obligation for this particular new pair of envelope laws, but does not remove those tail and scaling obligations.

## Provenance and scope

- NCI, `root_native_classical_failure_interface.md`: native original rows, sharp prelimit modulus, buffered classicality, polynomial Borel exterior, actual exit accounting.
- AHB, `../2026-10-30-window/current_ancient_horizon_curvature_budget.md`: deterministic sharp-profile overshoot and upper-stable-law moments.
- UCT, `../2026-11-03-evening/defect_controlled_curvature_uncapped_spatial_trace.md`: even-paired receiving calculation and common-ball comparison. Here their hypotheses are proved anew for EACH envelope law by OEG10--14.
- UDR, `regularization_universal_diffusion_risk_floor.md`: universal local-diffusion floor with a class-dependent finite-clock onset; cited only to identify the unpaid interface.

Independent scrutiny is requested especially for the essential-source repair, the linear weak Dynkin interface, and the use of two ordered averages in OEG20. No full theorem for arbitrary measurable increment-even kinetic stable rows is claimed.
