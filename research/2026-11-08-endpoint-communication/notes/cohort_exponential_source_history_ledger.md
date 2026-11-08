# Exponential weighting of actual finite-source histories

Date: 2026-11-08. Author: `/root/cohort_communication`.
Status: auxiliary theorem with a written proof and author reconstruction;
independent audit requested. The exact Hölder target is unresolved.

This extends QOC's bounded causal source weights to exponential weights of
the entire earlier finite-source history. It also controls every finite
source genealogy. All displayed expectations are explicitly identified;
the result is not a relative-density estimate, an exponential moment of
the native height, or a spatial communication theorem.

## 1. Exact inputs and constants

The authoritative target is `../../../docs/research/TARGET.md`. The
following complete sources and their stated scopes were inspected:

| Input | Git blob |
|---|---|
| `../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md` (OEG) | `071c35ad2341df54ff0f8a12f5eabbf892149953` |
| `../../2026-11-05-native-overlap/notes/krylov_actual_own_field_source_cohort_budget.md` (QOC) | `617affca3c5a2a761eb3aa143c6b5f3201bb4f9b` |
| `../../2026-11-05-native-overlap/audits/root_audit_own_field_source_cohort_budget.md` | `4951a4c7e9423cbf60f0be7e0b95c03b3af72a57` |
| `../../2026-11-05-native-overlap/notes/krylov_actual_core_palm_final_block_comparison.md` (QPS) | `cce1a32869d96a2932e4f4aefadfd079130d4699` |
| `../../2026-11-05-native-overlap/notes/krylov_actual_core_palm_relative_power.md` (QPE) | `5e3e8f3ed6232f26a3d231b4d4f3708badeaa260` |
| `../../2026-11-05-native-overlap/notes/krylov_actual_core_palm_native_decoder_gate.md` (QPD) | `4a6b337eb1df522ac9150b041a67d0f05e910099` |

Fix one tag and suppress its subscript. Work with its literal conservative
OEG law, its own envelope, and its true validity exit \(\zeta\). Use QOC's
nonnegative corrected deficit \(U\), full absolute curvature \(W\), and
Lyapunov function \(q\). Before the exit their weak generator inequality is

\[
 (\partial_t+v\cdot\nabla_x+L)U+c_0W
 \le d_n:=C_T\alpha(q+b r^{2-\sigma})+\eta_n,
 \qquad c_0=\lambda/4.                                      \tag{ESH1}
\]

The global correction ensures \(U\ge0\), including actual receiving and
post-jump exit points. Its initial expected value is \(O(D_n)\), with
\(D_n\) exactly as in QOC10. In particular
\(D_n=\alpha(1+b r^{2-\sigma})+o_n(1)\), with every nonnegative endpoint,
source and exit allowance retained.

Let an independent actual source channel have intensity
\(\kappa g(w)\,dw\,dt\), where \(g\) is an even smooth compactly supported
probability density and

\[
             g(w)\le C_g|w|^{-d-\sigma}.                    \tag{ESH2}
\]

It is split from the original row as in QPS1--2. Let \(N_t\) count all
events of this channel up to time \(t\); every such event is an actual
jump. The count does not discard a source jump that itself exits the
validity region. After the exit the original conservative construction
still defines the count and state.

Choose \(\theta>0\), write \(z=e^\theta-1\), and require

\[
                         z\kappa C_g\le c_0.               \tag{ESH3}
\]

All constants below may depend on \(T,\kappa,g,\theta\), initial compactness
and the fixed structural tuple. They are independent of the native index
and of \(b,r,\alpha\), except through \(D_n\) and the fixed-parameter
native diagonal. The two tags need not have a common row.

## 2. A compensated source-count ledger on the original law

Set

\[
       Z_t^\theta=\exp\{\theta N_t-z\kappa t\}.             \tag{ESH4}
\]

Then for every deterministic \(0\le t\le T\),

\[
 \boxed{\;
 E[Z_{t\wedge\zeta}^\theta
                  U(t\wedge\zeta,Z_{t\wedge\zeta}^{\rm phase})]
 +\frac{c_0}{2}E\int_0^{t\wedge\zeta}Z_s^\theta W(s,Z_s^{\rm phase})\,ds
 \le C_TD_n .\;}                                          \tag{ESH5}
\]

Here \(Z^\theta\) is a scalar likelihood and \(Z^{\rm phase}=(X,V)\)
is the phase process; the superscripts distinguish the two. One may
replace the endpoint on the left by its alive part, since the true exit
value is nonnegative.

### Proof by the exact source change of intensity

For each finite horizon, \(Z_t^\theta\) is the ordinary Poisson
exponential martingale. Under its tilted probability measure the source
rate is \(e^\theta\kappa\); the other independent driving proposal
clocks and additive core retain their laws. Their acceptance rules are
still evaluated on the changed actual past. In particular this change
does not freeze coefficient feedback or merely translate an endpoint.

The new row is exactly

\[
                         L^\theta=L+z\kappa L_g,
 \qquad L_gU(v)=\int g(w)[U(v+w)-U(v)]\,dw.                \tag{ESH6}
\]

Even pairing, QOC's polynomial correction and ESH2 give

\[
  L_gU=\tfrac12\int g(w)\delta_w^2U\,dw
       \le \tfrac12C_gW+C_{T,g}\alpha q.                   \tag{ESH7}
\]

Combining ESH1, ESH3 and ESH7 proves on this *new* actual row

\[
 (\partial_t+v\cdot\nabla_x+L^\theta)U
       +\tfrac12c_0W
 \le C_{T,g,\theta}\alpha(q+b r^{2-\sigma})+\eta_n.        \tag{ESH8}
\]

The added operator is finite and translation invariant. Thus OEG's
linear weak-Dynkin proof still applies: the additive part commutes with
mollification, the finite outer commutator vanishes on the actual
positive-age occupation, and uniform endpoint convergence retains the
actual exit value. This does not mollify a nonlinear Pucci inequality.

The tilted row remains between fixed stable bounds. The conditional
Lyapunov calculation for \(q\), including the true post-jump exit,
therefore gives the same uniform fixed-horizon moment bound with an
enlarged constant. Applying stopped Dynkin to ESH8 yields

\[
 E^\theta U(t\wedge\zeta,Z_{t\wedge\zeta}^{\rm phase})
       +\tfrac12c_0E^\theta\int_0^{t\wedge\zeta}W\,ds
 \le C_TD_n.
\]

For a stopped endpoint the Radon--Nikodym derivative is
\(Z_{t\wedge\zeta}^\theta\), by optional sampling of the Poisson
martingale. For the occupation integrand it is \(Z_s^\theta\).
This proves ESH5 entirely as an estimate of the original law.
Localizing the count and phase first, then using positivity and the
Lyapunov bound, justifies the unbounded exponential test.

An equivalent direct calculation on the extended state \((Z,N)\)
adds \(z\kappa\int gU(v+w)\,dw\) to the product generator.
The compensator in ESH4 cancels its \(z\kappa U\) part exactly;
the remaining second difference is ESH7. Dropping that compensator
without retaining this cancellation would give an incorrect identity.

## 3. Uncompensated histories and every finite genealogy

Since \(e^{-z\kappa s}\ge e^{-z\kappa T}\), ESH5 implies

\[
 \sup_{t\le T}E[1_{\{t<\zeta\}}e^{\theta N_t}U(t,Z_t)]
       +E\int_0^{T\wedge\zeta}e^{\theta N_t}W(t,Z_t)\,dt
                          \le C_TD_n.                      \tag{ESH9}
\]

The analogous weighted Lyapunov moments are bounded by a constant.
The constant in ESH9 retains the factor at most \(e^{z\kappa T}\).

For each integer \(m\ge0\), the binomial identity gives

\[
       {N\choose m}z^m\le(1+z)^N=e^{\theta N}.
\]

Consequently

\[
 \sup_{t\le T}E[1_{\{t<\zeta\}}{N_t\choose m}U(t,Z_t)]
       +E\int_0^{T\wedge\zeta}{N_t\choose m}W(t,Z_t)\,dt
                      \le C_Tz^{-m}D_n.                    \tag{ESH10}
\]

The factor \({N_t\choose m}\) counts ordered chronological choices
\(s_1<\cdots<s_m\le t\) from the actual source events. Thus all
fixed-depth causal source genealogies are paid by one estimate. A
bounded product weight attached to a genealogy only multiplies the
right side by its bound. This conclusion does not insert fictitious
jumps or identify the laws of the two tags.

## 4. QOC with an unbounded ancestral source weight

At each actual source time \(s\), take a causal post-mark factor
\(0\le a_s\le a_*\), impose \(s<\zeta\), and attach the additional
ancestral weight \(e^{\theta N_{s-}}\). For a probability age density
\(k_h\) of mean at most \(h\le T\), define

\[
 \nu_{h}^{\rm anc}(t)
 =E\sum_{s<t,\ s\ {\rm source}}
 e^{\theta N_{s-}}a_s1_{\{s<\zeta,t<\zeta\}}
 k_h(t-s)\delta_{Z_t}.                                      \tag{ESH11}
\]

The actual future after the source jump is unchanged. The exponential
factor is measurable before the mark, whereas \(a_s\) may depend on it.

First, positivity and compensation give the cumulative birth bound

\[
 \begin{split}
 B_\theta
 &:=E\sum_s e^{\theta N_{s-}}a_s1_{\{s<\zeta\}}U(s,Z_s)\\
 &\le\kappa a_*\int_0^T
 E[1_{\{t<\zeta\}}e^{\theta N_t}
       \int g(w)U(t,X_t,V_t+w)\,dw]dt\\
 &\le C_{T,g,\theta,a_*}D_n.                               \tag{ESH12}
 \end{split}
\]

The last line uses ESH7 in the form
\(\int gU_{\rm receiver}\le U+(C_g/2)W+C\alpha q\), and ESH9.
Removing the post-jump validity restriction in this upper bound is
legitimate only because \(U\ge0\). The exponentially weighted source
birth \(q\) moment is likewise bounded.

Apply the **original-law** conditional inequality QOC9 after each
source, multiply by the nonnegative birth weight, and integrate the age
density. Truncation and monotone convergence handle its unbounded
ancestral factor. Since the age density has mass one and mean at most
\(h\),

\[
 \boxed{\quad
 \int_0^T\!\int U(t,z)\,\nu_h^{\rm anc}(t,dz)dt
                   \le C_{T,g,\theta,a_*}(1+h)D_n.
 \quad}                                                   \tag{ESH13}
\]

For exponential or uniform ages, the same damped/integrated conditional
Dynkin calculation as QOC18--19 yields

\[
 \int_0^T\!\int W(t,z)\,\nu_h^{\rm anc}(t,dz)dt
                 \le C_{T,g,\theta,a_*}(1+h^{-1})D_n.        \tag{ESH14}
\]

ESH13 has no inverse-age cost; ESH14 keeps the injection cost. Replacing
\(e^{\theta N_{s-}}\) by \({N_{s-}\choose m-1}\), for \(m\ge1\),
gives a recent-cohort estimate for every fixed ancestral depth with
the additional factor at most \(z^{-(m-1)}\).

Thus a proof may retain finitely many actual source generations without
discarding paths with large earlier source counts. It must still pay any
future source-age localization used for spatial receiving averages.

## 5. Precise scope and the unresolved communication step

This theorem supplies exponential moments of **source counts weighted
by the native deficit or curvature**. It supplies no exponential moment
of \(U/\alpha\), no bound on \(d\nu_h/dP\) uniform in \(h\), and no
common occupation component for the two tag laws. It also does not make
the QPE velocity-observed state into the Markov state of the original
process. Propagating an observed relative-density inequality through an
unobserved phase transition kernel would need a new interface.

The native parameters keep OEG's order: each fixed \(b,r,h,\theta,g,T\)
precedes the classical index; then take its native limit and the
small-exponent limit. At fixed positive age, the receiving-average
decoder argument extends as in QOC with the same logarithmic gap and
the retained \((1+h^{-1})\) curvature factor. No improvement to QPD's
missing affine-carrier error \(e_r=o(r^B)\) follows.

**Next mathematical test:** use ESH10--14 in a fixed-depth actual
source-to-current construction, preserving the birth, transport,
collision and death terms. A successful use must produce common
spatial occupation, or an unobserved source-carrier trace, without
silently replacing these field-weighted bounds by uniform relative
integrability of young-age source populations.

