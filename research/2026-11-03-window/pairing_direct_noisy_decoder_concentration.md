# Direct noisy-position anti-concentration for arbitrary Borel decoders

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new direct consequence of actual conditional PTC and independent
spatial observation. Independent audit requested.

This proof does not use a Burgers graph transform, a relative kernel
score, or a second moment of the original velocity. It gives a robust
small-ball statement for arbitrary Borel decoders at a positive noise
scale. It does not address an arbitrary decoder of the EXACT position.

Source read in full:
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
Git blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca` (PTC).
Its velocity-only conditional concentration and maximal estimate are
the only process inputs. The relation to this window's NPF/NPE/WPC
is specified below, without replacing those stronger-scope formulas.

## DOC1. Conditional natural-scale setup

Let the ORIGINAL adapted kinetic law satisfy
\[
 dX_t=V_tdt
\]
and PTC's predictable full stable upper and lower row assumptions,
increment evenness, zero symmetric-truncation drift and no continuous
velocity martingale part. Let \(S\) be an actual stopping time and
\(h>0\) a deterministic available future interval.

Condition on the actual incoming history \(\mathcal F_S\). Define
\[
 Z_h=V_{S+h}-V_S,\qquad
 Y_h=X_{S+h}-X_S-hV_S
       =\int_0^h(V_{S+u}-V_S)\,du,\qquad
 \ell=h^{1+1/\sigma}.                                \tag{DOC1}
\]
Let \(N\) be independent of the ENTIRE original path, with probability
density \(k\), and observe
\[
                 Q_h=Y_h+\ell N.                    \tag{DOC2}
\]
Assume only
\[
 \|k\|_\infty\le K_0,\qquad
 P(|N|>L)\le K_1 L^{-\tau_N}\quad(L\ge1),             \tag{DOC3}
\]
where \(\tau_N>0\). A bounded compactly supported or Gaussian density
satisfies this for any prescribed finite \(\tau_N\).
For a standard isotropic stable copy, one may take
\(\tau_N=\sigma\). A Student density can be chosen with the same
or a larger tail exponent.

The estimator receives \(\mathcal F_S\) and \(Q_h\). It does NOT
receive the separate value of \(N\). Let \(e(\mathcal F_S,y)\)
be any jointly measurable unit vector and \(b(\mathcal F_S,y)\)
any jointly measurable real number. They may be arbitrary Borel
functions of the output. No Lipschitz or continuity premise is imposed.

Let \(\beta_0>0\) be PTC's exponent for the original row, and set
\[
 \tau=\min\{\sigma,\tau_N\},\qquad
 \kappa=\frac{\beta_0\tau}{d+\tau}.                   \tag{DOC4}
\]
Then, almost surely conditionally on \(\mathcal F_S\),
\[
 \boxed{\quad
 P\left(\left|e(Q_h)\cdot Z_h-b(Q_h)\right|\le r
                  \,\middle|\,\mathcal F_S\right)
 \le \min\left\{1,\,
       C\left(\frac r{h^{1/\sigma}}\right)^\kappa\right\}.
 \quad}                                              \tag{DOC5}
\]
All constants are structural, including DOC3. The statement is uniform
over the Borel estimator and the incoming phase/history.

## DOC2. Exact bounded-kernel argument

PTC gives, conditionally on the same incoming history,
\[
 \sup_{|e|=1,\ a\in\mathbb R}
 P(|e\cdot Z_h-a|\le r\mid\mathcal F_S)
       \le C(r/h^{1/\sigma})^{\beta_0}               \tag{DOC6}
\]
when \(0<r\le h^{1/\sigma}\). The uniform conditional version can
be taken on one full history event, first for a countable dense
set of parameters and then by enlarging the radius and passing
to the limit.

Fix such a history and a fixed output \(y\). Integrating out ONLY
the independent observation noise gives the exact joint density
of the event at that output:
\[
 E\!\left[
    k_\ell(y-Y_h)
    1_{\{|e(y)\cdot Z_h-b(y)|\le r\}}
           \,\middle|\,\mathcal F_S\right].          \tag{DOC7}
\]
Here \(e(y)\) and \(b(y)\) are fixed parameters after the incoming
history and \(y\) have been fixed. Thus boundedness of \(k\), followed
by DOC6, bounds DOC7 by
\[
       C\ell^{-d}(r/h^{1/\sigma})^{\beta_0}.          \tag{DOC8}
\]
No conditional law given the sampled output has been assumed to
retain the original row. In particular the dependence of \(X\)
and \(V\) causes no omitted factor: it was discarded only by
the valid pointwise upper bound for the independent noise kernel.

Integrating DOC8 over \(|y|\le L\ell\) gives
\[
 C L^d(r/h^{1/\sigma})^{\beta_0}.
\]
For the omitted outputs, the pathwise estimate
\[
 |Y_h|\le h\sup_{0\le u\le h}|V_{S+u}-V_S|
\]
and the original conditional maximal estimate give
\[
 P(|Y_h|>L\ell/2\mid\mathcal F_S)
      \le C h(L\ell/h)^{-\sigma}
      =C L^{-\sigma}.                               \tag{DOC9}
\]
Together with DOC3,
\[
 P(|Q_h|>L\ell\mid\mathcal F_S)\le C L^{-\tau}.
\]
Hence the exact two-term bound is
\[
 P(|e(Q_h)\cdot Z_h-b(Q_h)|\le r\mid\mathcal F_S)
 \le C\left[L^d a^{\beta_0}+L^{-\tau}\right],
 \qquad a=r/h^{1/\sigma}.                            \tag{DOC10}
\]
For \(0<a\le1\), choose \(L=a^{-\beta_0/(d+\tau)}\).
Both terms are \(a^\kappa\), proving DOC5.

Without a polynomial tail assumption on \(N\), the same proof gives
DOC10 with \(C L^{-\sigma}+P(|N|>L/2)\) in place of \(C L^{-\tau}\).
Choosing \(L\) first and \(a\) second still gives a structural positive
failure probability, with constants depending on that noise law.

## DOC3. Positive physical times and a robust prediction floor

For a fixed terminal time \(T>0\) and observation
\[
                      Q=X_T+\ell N,
\]
take \(h=\ell^{\sigma/(1+\sigma)}\le T\) and \(S=T-h\).
Given \(\mathcal F_S\), the output differs from DOC2 only by the
known translation \(X_S+hV_S\), and the velocity differs from \(Z_h\)
by the known \(V_S\). Consequently, for every Borel
\(e(y)\in\mathbb S^{d-1}\) and \(g(y)\in\mathbb R\),
\[
 \boxed{\quad
 P(|e(Q)\cdot V_T-g(Q)|\le r)
       \le C(r/\ell^{1/(1+\sigma)})^\kappa
 \quad}                                              \tag{DOC11}
\]
in the nontrivial range \(0<r\le\ell^{1/(1+\sigma)}\).
The estimator could also receive the actual history \(\mathcal F_S\);
the same bound would hold. Revealing the independent noise itself
would be different and is not allowed.

Choose a small structural \(c_0>0\) so that \(C c_0^\kappa\le1/2\).
Then every such estimator obeys
\[
 P(|e(Q)\cdot V_T-g(Q)|>c_0\ell^{1/(1+\sigma)})\ge1/2.
                                                               \tag{DOC12}
\]
In particular,
\[
 E\min\left\{1,\,
  \frac{|e(Q)\cdot V_T-g(Q)|^2}{\ell^{2/(1+\sigma)}}\right\}
       \ge c>0.                                     \tag{DOC13}
\]
This bounded-loss lower bound has no moment premise and cannot be
explained solely by very rare large velocity tails.

An arbitrary vector estimator \(G(Q)\) has the same lower bound
for its Euclidean error, because that error dominates any one of
the scalar errors in DOC11. More strongly, DOC11 already permits
an output-dependent unit direction.

## DOC4. Selected covariance, including copy-dependent selection

The direct probability estimate can be multiplied by ANY
\(0\le A\le1\), even if \(A\) depends on the observation noise.
No independence premise on this weight is needed here.
Assume only that
\[
 M_A=EA>0,\qquad E[A|V_T|^2]<\infty.
\]
Let \(\rho_A(y)dy=E[A1_{\{Q\in dy\}}]\) and let \(m_A,\Sigma_A\)
be the selected posterior mean and covariance, defined
\(\rho_A\,dy\)-almost everywhere. The output density exists because
\(A\le1\) and \(Q\) has a density. It need not be positive everywhere,
and it need not obey a relative-score bound.

For a Borel output set \(E\), put
\[
 \mathfrak m=\int_E\rho_A>0,\quad
 \zeta_A=\lambda_{\min}\Sigma_A,\quad
 \eta_E=\int_E\rho_A\zeta_A,\quad
 p_{\rm dir}=\frac2\kappa
            =\frac{2(d+\tau)}{\beta_0\tau}.           \tag{DOC14}
\]
Take a Borel minimum-eigenvector \(e_A(y)\) and center
\(g_A(y)=e_A(y)\cdot m_A(y)\), extending them arbitrarily off the
selected output support. Under the selected posterior,
\[
 E[A|e_A(Q)\cdot V_T-g_A(Q)|^21_{\{Q\in E\}}]=\eta_E.
\]
DOC11 bounds the selected mass inside a radius \(r\) by the same
UNSELECTED small-ball probability. Choose
\[
       r=c\,\mathfrak m^{1/\kappa}\ell^{1/(1+\sigma)}
\]
so that this upper bound is at most \(\mathfrak m/2\). At least half
the selected mass in \(E\) is then outside that radius. Therefore
\[
 \boxed{\quad
 \eta_E\ge c\,\mathfrak m^{\,1+p_{\rm dir}}
                          \ell^{2/(1+\sigma)}.
 \quad}                                              \tag{DOC15}
\]
The residual direction is output-measurable, so the displayed
posterior variance identity is exact. No correlated-history direction
is substituted into an ordinary conditional variance.

Layer cake, exactly as in WPC4, gives for \(0<q<1/p_{\rm dir}=\kappa/2\),
\[
 \boxed{\quad
 \int\rho_A(y)\zeta_A(y)^{-q}dy
 \le C_q M_A^{\,1-p_{\rm dir}q}
                     \ell^{-2q/(1+\sigma)}.
 \quad}                                              \tag{DOC16}
\]
This is an integrated assertion; it does not give WPC's
density-weighted pointwise floor for copy-dependent weights.

The whole construction, including the selected posterior, can also
be carried out conditionally on an actual incoming history at the
start of the interval. Its constants remain uniform. The future
selection is NEVER used to change the physical characteristics.

## DOC5. A genuinely unbounded terminal weight has an explicit price

If \(A\ge0\), \(M_A=EA>0\), \(E[A|V_T|^2]<\infty\), and
\(H_p=\|A\|_{L^p}<\infty\) for some \(1<p\le\infty\), then Hölder and
DOC11 give
\[
 E[A1_{\{|e(Q)V_T-g(Q)|\le r\}}]
       \le C_p H_p
            (r/\ell^{1/(1+\sigma)})^{\kappa_p},
 \qquad
 \kappa_p=\kappa(1-1/p).                             \tag{DOC17}
\]
The \(p=\infty\) convention is \(\kappa_\infty=\kappa\).
Set \(P_p=2/\kappa_p\). Repeating the selected-mass proof yields
\[
 \eta_E\ge c_p H_p^{-P_p}\,
                  \mathfrak m^{1+P_p}\ell^{2/(1+\sigma)},          \tag{DOC18}
\]
and, for \(0<q<1/P_p\),
\[
 \int\rho_A\zeta_A^{-q}
 \le C_{p,q}H_p^{P_pq}M_A^{1-P_pq}
                           \ell^{-2q/(1+\sigma)}.    \tag{DOC19}
\]
Thus source-age/count weights are allowed only with their actual
moment costs. These formulas do not make such costs uniform in age.

## DOC6. Small-jump lower floors and comparison with the other results

For an original lower floor only on \(|w|\le R_*\), complete the
VELOCITY semimartingale by an independent finite stable tail.
PTC applied to the completed velocity, followed by its independent
no-added-jump event, gives DOC6 with an extra factor \(e^{q_*h}\).
Choose \(h\le1/q_*\) to keep it bounded. This completion is used
only to establish the scalar velocity concentration bound after
the observation kernel was discarded in DOC8. The physical
position, original future, and actual observation remain unchanged.
The original maximal estimate DOC9 already needs only the upper row.
Hence DOC5--19 extend with this fixed time restriction.

NPF and NPE obtained natural-scale covariance through posterior
score comparison and an exact Burgers straightening. DOC supplies
a simpler proof of an integrated covariance floor and, additionally,
a robust arbitrary-decoder small-ball estimate, using boundedness
and tail control of the independent noise instead of its score.
It also permits copy-dependent subpopulation weights.

NPE/WPC retain their separate selected-mass exponent
\[
       p_*=\frac2\beta+\frac2{\sigma(1+\sigma)},
\]
where \(\beta\) is the exponent AFTER the BGS matrix transformation.
DOC uses \(\beta_0\) for the original row. With a common weakened
exponent the NPE formula is the better selected-mass power; without
identifying those exponents, no universal numerical ordering is
asserted. WPC also supplies a pointwise density-weighted floor for
its independent-of-copy terminal weights. DOC does not replace it.

Finally, every threshold in DOC11--19 tends to zero with \(\ell\).
The actual JFG terminal Borel graph is therefore not contradicted.
No approximation rate is supplied for evaluating its rough decoder
at the noisy coordinate rather than at exact \(X_T\).
Neither actual same-clock overlap nor an EWR current sign follows
from this noisy-position theorem alone.
