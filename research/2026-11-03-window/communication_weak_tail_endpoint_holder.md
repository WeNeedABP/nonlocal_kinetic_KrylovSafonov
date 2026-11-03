# Weak stable derivative tails give the additive kinetic endpoint in the quadratic class

Date: 3 November 2026. Author: `/root/communication`.
Status: complete proper-class endpoint candidate; independent audit requested.
Root independently reconstructed the weak-tail convolution estimate.

This note improves the local additive analytic lemma at its
endpoint. Weighted derivative moments of order strictly below
\(\sigma\) had forced a strict loss in the local off-diagonal
estimate. A direct WEAK-\(\sigma\) tail estimate for the kernel
derivatives avoids that loss without asserting a finite critical
moment.

## EHT1. Endpoint statements and exact extra hypotheses

Put \(\sigma=2s\in(0,2)\) and
\[
                        \alpha_*=\frac{\sigma}{1+\sigma}.
 \tag{EHT1}
\]
For the exact classical problem, retain one deterministic measurable
increment-even additive reference \(a(t,w)\in[\lambda,\Lambda]\)
and
\[
 b(t,x,v)=\int|k(t,x,v,w)-a(t,w)|^2|w|^{-d-\sigma}dw.
\]

Under QHT's uniform per-base bound \(b\le B\), the endpoint estimate is
\[
 \|f\|_{C^{\alpha_*}((1/2,1)\times B_{1/2}\times B_{1/2})}
       \le C(1+B^{3/2})(M+H).
 \tag{EHT2}
\]
Here \(M=\|f\|_{L^\infty(D)}\), \(H=\|h\|_{L^\infty(Q)}\),
and the classical/essential-data conventions, null-set repair,
exterior extension and exact reference are those of QHT/VBA.
The constant depends only on \(d,\sigma,\lambda,\Lambda\) and the
fixed interior margins. No classical derivative norm is present.

More generally, replace \(b\le B\) by the LINEAR uniform-in-start
reference Kato bound
\[
 \sup_{(t,z)}E_{\mathsf R^{t,z}}\int_0^u b(t-r,Z_r)dr
                                      \le Bu,\quad 0<u\le u_0.
 \tag{EHT3}
\]
With the exact KQH scope and fixed structural \(u_0\), the same
endpoint holds, for example with the coarse right side
\[
                         C(1+B)^8(M+H).
 \tag{EHT4}
\]
A separate kinetic rescaling can improve these displayed \(B\)
powers. This note proves the endpoint exponent, not an optimal
coefficient-norm dependence.

For power Kato with \(0<\theta<1\), KIB proves every
\(\alpha<\alpha_*\). This note does not upgrade that class to the
endpoint.

## EHT2. A uniform weak-\(\sigma\) tail for all normalized kernel derivatives

Consider the normalized joint additive kinetic increment over
an interval of length \(u\). After changing the time variable to
\([0,1]\) and the velocity mark to \(w/u^{1/\sigma}\), its Lévy
measure is the pushforward of
\[
 \widetilde a(r,w)\,dr\,|w|^{-d-\sigma}dw,
       \qquad \lambda\le\widetilde a\le\Lambda,
\]
by the map \((r,w)\mapsto(rw,w)\), up to the harmless choice
\(r\leftrightarrow1-r\). All original time dependence of the
additive coefficient remains in \(\widetilde a\).

Split at \(|w|=1\). The small-mark law has a smooth density \(q\)
which is uniformly Schwartz, with all derivative Schwartz
seminorms bounded in terms of their orders and the structural
parameters. This is the same Fourier argument used in QHD/VBA:
\[
 \int_0^1|\eta+r\xi|^\sigma dr
                         \ge c(|\eta|^\sigma+|\xi|^\sigma)
\]
gives coercivity of the small-mark exponent up to an additive
constant. Derivatives of that exponent have polynomial growth
because all small-mark moments of order at least two are finite;
the first derivative uses its sine cancellation. Thus derivatives
of the characteristic function decay faster than every power,
uniformly in the measurable additive coefficient.

The large-mark law \(\Pi\) is compound Poisson with uniformly
bounded intensity. Conditional on its count \(N=n\), its joint
jumps have length at most \(C|w|\), and
\[
 P(|J|>R)\le C R^{-\sigma},\qquad R\ge1.
\]
The union bound for a sum of \(n\) jumps gives
\[
 P\!\left(\left|\sum_{j=1}^nJ_j\right|>R\right)
     \le C n^{1+\sigma}R^{-\sigma}.
\]
When \(R/n<1\), enlarge the constant and use the trivial probability
bound; the same displayed estimate still holds. Since every
Poisson count moment is finite uniformly,
\[
                       \Pi(|Y|>R)\le C R^{-\sigma}.
 \tag{EHT5}
\]
No finite \(\sigma\)-moment is asserted or used.

The normalized full density is \(p=q*\Pi\). For ANY multi-index
\(m\), split the convolution into \(|Y|>R/2\) and its complement:
\[
 \begin{split}
 \int_{|z|>R}|D^m p(z)|dz
 &\le \|D^m q\|_1\,\Pi(|Y|>R/2)
            +\int_{|z|>R/2}|D^m q(z)|dz\\
 &\le C_m R^{-\sigma},\qquad R\ge1 .
 \end{split}
 \tag{EHT6}
\]
This is the critical WEAK tail needed below. The corresponding
weighted \(\sigma\)-moment of \(|D^m p|\) may diverge; (EHT6)
does not claim otherwise.

## EHT3. Local dyadic smoothing at approximation order one

Assume on an enlarged interior cylinder that a bounded function
\(f\) and ONE fixed bounded cutoff extension \(F\) satisfy
\[
 |f(t,z)-R_{t,u}F(t-u)(z)|\le A u,\qquad
               0<u\le u_0,\quad A\ge M,
 \tag{EHT7}
\]
where the additive evolution is the exact common \(R\) above.
This is only a LOCAL approximation; no global equation is assumed.

Put \(F_u=R_{t,u}F(t-u)\). Exact evolution composition gives
\[
 F_u-F_{2u}
  =R_{t,u}\big[F(t-u)-R_{t-u,u}F(t-2u)\big].
 \tag{EHT8}
\]
On a larger interior region the bracket is \(O(Au)\), because
\(F=f\) there and (EHT7) applies at the earlier time.
Globally it is bounded by \(2M\).

For an inner starting point and sufficiently small \(u\), reaching
the complement of that larger region requires a normalized
increment of magnitude at least \(c u^{-1/\sigma}\). The
ballistic center remains inside a fixed buffer. Thus (EHT6)
bounds every normalized derivative tail there by \(Cu\).
After restoring the physical derivative scales, the exact
local/global split in (EHT8) gives
\[
 \begin{split}
 \|F_u-F_{2u}\|_\infty&\le CAu,\\
 \|\nabla_v(F_u-F_{2u})\|_\infty
                              &\le CAu^{1-1/\sigma},\\
 \|D^2_{vv}(F_u-F_{2u})\|_\infty
                              &\le CAu^{1-2/\sigma},\\
 \|\nabla_x(F_u-F_{2u})\|_\infty
                              &\le CAu^{1-1/\sigma-1}.
 \end{split}
 \tag{EHT9}
\]
The last exponent is written to display the position derivative
loss \(1+1/\sigma\). Initial-velocity derivatives are fixed
linear combinations of the two normalized coordinate derivatives
with scale \(u^{-1/\sigma}\); second derivatives have the
corresponding squared scale. No derivative of the arbitrary
coefficient is taken.

The function difference in (EHT9) can also be bounded directly
by comparing both \(F_u,F_{2u}\) with \(f(t,z)\). The coarse-scale
term has bounded derivatives. Sum the exact dyadic telescoping
series.

For position, splitting the sum at
\(u\asymp |x-x'|^{\sigma/(1+\sigma)}\) gives
\[
 |f(t,x,v)-f(t,x',v)|
                \le CA|x-x'|^{\sigma/(1+\sigma)}.
 \tag{EHT10}
\]
This exponent is strictly between zero and one, so its dyadic
sum has no logarithmic endpoint ambiguity.

For velocity:

- If \(0<\sigma<1\), the first-derivative split gives actual
  \(C^\sigma_v\).
- If \(1<\sigma<2\), the first derivative series converges
  uniformly, and the second-derivative split gives
  \(C^{1,\sigma-1}_v\).
- If \(\sigma=1\), use the second difference of each dyadic
  term. Splitting at \(u\asymp|w|\) gives
  \(|\delta_w^2 f|\le CA|w|\), the usual Zygmund bound.
  In particular \(f\) is \(C^\beta_v\) for every fixed
  \(0<\beta<1\), with constants depending on \(\beta\).

All bounds hold on a smaller fixed buffer with norm controlled
by \(CA\). No critical stable moment was used in this spatial
smoothing argument.

## EHT4. Full Euclidean time exponent

Choose one noninteger \(\beta<\sigma\) such that
\[
                    \beta>\max(\alpha_*,\sigma\alpha_*).
 \tag{EHT11}
\]
Such a choice exists because both quantities on the right are
strictly less than \(\sigma\). At \(\sigma=1\), choose for example
\(\beta=3/4\). The velocity regularity just established implies
the corresponding \(C^\beta_v\) bound; for \(\beta>1\) this is
\(C^{1,\beta-1}\).

On a further inner buffer, replace \(F\) if necessary by a fixed
smooth cutoff of \(f\) supported within the proved regularity
region. This changes (EHT7) by at most \(CMu\), because the two
extensions agree near the actual starting point and the additive
exit probability is \(O(u)\). Its global spatial
\(C^{\alpha_*}\) and velocity \(C^\beta\) norms are controlled
by \(CA\), with only fixed cutoff constants.

Compare \(R_{t,u}F(t-u)(x,v)\) with
\(F(t-u,x-uv,v)\). The integrated spatial noise has scale
\(u^{1+1/\sigma}\); its \(\alpha_*\)-moment is finite and
costs exactly \(CAu\). For the velocity noise:

- If \(\beta<1\), the \(\beta\)-moment costs
  \(CAu^{\beta/\sigma}\).
- If \(\beta>1\), necessarily \(\sigma>1\).
  The exact additive velocity has a finite zero mean.
  Subtract the linear Taylor term, whose expectation is zero,
  and bound the remainder by \(CA|V_u-v|^\beta\).
  The same cost \(CAu^{\beta/\sigma}\) follows.

By (EHT11), these noise errors are bounded by
\(CAu^{\alpha_*}\). The genuine ballistic shift contributes
\[
 |F(t-u,x-uv,v)-F(t-u,x,v)|
                 \le CAu^{\alpha_*}
\]
on bounded interior velocities. The approximation and true exit
errors are \(O(Au)\), hence also smaller. Therefore
\[
               |f(t,x,v)-f(t-u,x,v)|
                             \le CAu^{\alpha_*}.
 \tag{EHT12}
\]
Combining (EHT10), the stronger velocity modulus, and (EHT12)
gives the full Euclidean endpoint from the local hypothesis
(EHT7). Large separations are paid by the boundedness of \(f\).
This avoids using the divergent critical velocity moment in
the time argument.

## EHT5. Application to the exact quadratic and linear-Kato equations

For the uniform quadratic bound \(b\le B\), VBA1--5 establish
strict local velocity regularity above \(\sigma/2\), then the
exact ORIGINAL full-tail generator estimate
\[
 |(L_k-L_a)f|\le C\sqrt B(1+B)(M+H).
\]
The same original solution therefore solves a local additive
equation with bounded forcing. Its own-exit formula, including
the actual overshoot, fixed cutoff-tail commutator and essential
original forcing, yields
\[
 |f-R_{t,u}F(t-u)|
          \le C(1+B^{3/2})(M+H)\,u .
 \tag{EHT13}
\]
This is exactly the local hypothesis (EHT7). Applying EHT3--4
proves (EHT2). No global equation or unproved cutoff approximation
is inserted.

For (EHT3), KVB2--4 supply a strict velocity exponent
\(\beta_0\in(\sigma/2,\min(1,\sigma))\) with amplitude at most
\(C(1+B)^7(M+H)\). KIB2's interpolation gives
\[
 |(L_k-L_a)f|\le C A_0 b^{q_0},
       \qquad q_0=1-\beta_0/\sigma\in(0,1/2).
\]
The exact reference inequality
\[
 E_{\mathsf R}\int_0^u b^{q_0}
          \le u^{1-q_0}(Bu)^{q_0}=B^{q_0}u
\]
and the true stopped formula give (EHT7) with
\(A\le C(1+B)^8(M+H)\). Hence EHT3--4 prove (EHT4).
This extension uses the full uniform-in-start reference Kato
premise; it does not follow from one unconditional action bound.

Only finitely many nested buffers are used: the previously
audited initial strict-regularity construction, the original
coefficient-error estimate on a smaller buffer, then the local
dyadic and time comparison buffers. All can be chosen between
a fixed interior enlargement and the requested target region.

## EHT6. Scope and dependency ledger

The endpoint here is a genuine Euclidean Hölder exponent for
the stated extra quadratic class, in every dimension and every
stable order. At \(\sigma=1\), the intermediate velocity endpoint
is Zygmund, but the requested full Euclidean exponent is
\(1/2\), so the final conclusion is an ordinary Hölder bound.

This does not make a structural estimate for arbitrary merely
comparable even rows. Its constants retain the additional action
budget. Power-Kato classes with \(0<\theta<1\) retain KIB's every
strict subendpoint result; an endpoint for them is not claimed.

Exact dependencies:

- QHT `root_quadratic_reference_classical_holder.md`,
  `a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5`;
  audit `communication_audit_quadratic_reference_holder.md`,
  `6271a236199587abe9b19985e4d8fc89f0e492a2`.
- QHD `root_local_dyadic_additive_holder_upgrade.md`,
  `d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c`;
  audit `35f027907982adedd9eb6819b9b4f70c42a2426a`.
- VBA `communication_variance_bootstrap_quadratic_holder.md`,
  `936cac40116b754cb58a40648755773ddd6a4080`.
- KVB `communication_kato_variance_bootstrap_holder.md`,
  `71004e62d0250ecbdf085528bdcd3e519d48b8aa`;
  combined independent audit
  `alternative_audit_variance_holder_bootstraps.md`,
  `f679772197879c07844f8ae4380916be5fc2cc18`.
- KIB `communication_kato_contrast_interpolation_bootstrap.md`,
  `5c5841ffb8d09a35df417b691290083c14a2ed7b`.

The new analytic content is the direct derivative tail (EHT6)
and its endpoint local consequence (EHT9--12). Every true
physical exit and exterior receiver in the preceding PDE
comparison remains unchanged.

