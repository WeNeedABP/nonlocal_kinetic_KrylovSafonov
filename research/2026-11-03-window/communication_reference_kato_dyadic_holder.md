# Sharper local Holder exponents under the reference-Kato budget

Date: 2026-11-03. Author: /root/communication.
Status: proved corollary of KQH and the independently audited QHD
local smoothing principle; independent audit requested.

The frozen KQH note is unchanged:
communication_reference_kato_quadratic_holder.md,
e73a5d4ce6ca4801ca17d75a5edf3389830396ff.
Its elementary exponents remain valid. This companion improves them.

## KQD1. Statement

Retain EXACTLY KQH1--2: one fixed measurable even additive reference,
the original even full row, the standard classical stopped-test
convention, and the uniform-in-start additive-reference bound
\[
 \kappa(h)=\sup_{t,z}E_{R^{t,z}}\int_0^h b(t-r,Z_r)dr
                          \le B h^\theta,\qquad 0<\theta\le1.
\]
Then the local target conclusion holds in this proper class with
\[
 \boxed{\qquad
 \alpha_{\rm Kato}=\frac{\theta\sigma}{2(1+\sigma)},\qquad
 \|f\|_{C^{\alpha_{\rm Kato}}}
       \le C(d,\sigma,\lambda,\Lambda,\theta)
                  (1+\sqrt B)(M+H).
 \qquad}                                               \tag{KQD1}
\]
The norm is on the target's final cylinder
(1/2,1) times B_(1/2) times B_(1/2).
The right-hand bounds are the exact essential M and H of KQH.

The stronger separate equal-time exponents are
\[
              \beta_v=\theta\sigma/2,\qquad
              \beta_x=\theta\sigma/[2(1+\sigma)].
                                                               \tag{KQD2}
\]
No optimality or unrestricted-target conclusion is asserted.

## KQD2. The abstract local approximation hypotheses are all paid

KQH5 proves, with the SAME additive reference evolution at all
times, states and durations,
\[
 |f(t,z)-R_{t,h}G(t-h,\cdot)(z)|
       \le C(M+H)h+C M\sqrt B\,h^{\theta/2}.
\]
The cutoff G is fixed independently of h, is globally bounded
by M, and equals f on the larger retained phase interior.

Set
\[
             \delta=\theta/2,\qquad
             A=C(1+\sqrt B)(M+H).
\]
Since 0<delta<=1/2 and h<=1, the displayed error is at most
A h^delta. The exact local comparison also holds on the slightly
enlarged time buffer (3/8,1): its proof only needs a fixed distance
from time zero, and its structural short comparison horizon stays
inside Q. No coefficient assumption is strengthened by this buffer.

The reference is ONE fixed time-dependent profile. Consequently
the adjacent-interval evolution identity used by QHD is valid.
A family of unrelated references chosen anew for each duration
would not justify that identity; no such choice is made here.

## KQD3. Local dyadic smoothing and time comparison

QHD's weighted additive derivative bound holds for every
0<pi<sigma. Choose delta sigma<pi<sigma. Its derivative tail
then pays the globally bounded part of the local error outside
the retained interior. The local dyadic difference has bounds
\[
 \|F_h-F_{2h}\|_\infty\le C A h^\delta,
\]
\[
 |\nabla_v(F_h-F_{2h})|\le C A h^{\delta-1/\sigma},
 \qquad
 |\nabla_x(F_h-F_{2h})|\le C A h^{\delta-1-1/\sigma}.
\]
These estimates involve no derivatives of the original profile
or of its cutoff. The geometric sums in QHD therefore give
precisely the exponents in KQD2.

For a time increment h, the additive velocity noise costs
h^(beta_v/sigma)=h^delta, and the integrated position noise
costs h^((1+1/sigma)beta_x)=h^delta.
The bounded incoming ballistic velocity separately costs
h^beta_x. The true reference-exit complement costs C M h.
Since beta_x<delta, the Euclidean time exponent is beta_x.
This proves KQD1 with exactly the same type of A-dependent
constant as the local approximation.

The use of QHD is entirely local. Its independently proved
weighted derivative tail is the required localization argument;
no global PDE, terminal density of an arbitrary row, or discarded
exit face is substituted.

## KQD4. Explicit larger proper classes

For KQH6's actual Borel even coefficient with
\[
 b(v)\asymp\epsilon^2|v|^{-p},\qquad 0<p<\min(d,\sigma),
\]
the proven Kato exponent is theta=1-p/sigma. Thus
\[
             \alpha_{\rm Kato}=\frac{\sigma-p}{2(1+\sigma)},
 \qquad
             \beta_v=\frac{\sigma-p}{2}.             \tag{KQD3}
\]
That coefficient has unbounded instantaneous L2 mark action and
infinite L1 mark discrepancy at every active velocity. Its actual
law and comparison are supplied by KQH's full likelihood argument.

For the concrete all-dimensional choice p=sigma/2,
gamma=3sigma/4 in KQH16, one obtains
\[
                    \alpha_{\rm Kato}=\frac{\sigma}{4(1+\sigma)}.
\]
This still does not cover arbitrary leading small-mark state
dependence: the Kato premise is an additional coefficient
condition.

For the mixed-norm corollary, if
b belongs to L_t^q L_phase^p and
theta=1-1/q-d(1+2/sigma)/p>0, insert that theta into KQD1 with
B bounded by the mixed norm as in KQH20.

## Exact dependencies

* KQH: communication_reference_kato_quadratic_holder.md,
  e73a5d4ce6ca4801ca17d75a5edf3389830396ff — exact full-row
  likelihood, random-clock entropy, and local approximation.
* QHD: root_local_dyadic_additive_holder_upgrade.md,
  d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c — abstract local
  smoothing theorem.
* Independent QHD audit:
  communication_audit_local_dyadic_holder_upgrade.md,
  35f027907982adedd9eb6819b9b4f70c42a2426a.

