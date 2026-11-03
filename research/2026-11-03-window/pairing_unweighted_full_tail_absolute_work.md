# Unweighted full-tail absolute work when the stable order exceeds one

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete proper-order corollary of HMI/NPA.
Abbreviation: UAW.

This result keeps the ORIGINAL unweighted law and its full velocity tail.
It uses the genuine first-moment tail available for \(1<\sigma<2\).
It does not assert that moment for \(\sigma\le1\), and it does not
cancel the positive EWR copy heat.

## UAW1. Actual tail input and current decomposition

For the bounded-initial MRP law on a fixed finite interval \([0,T]\),
the uniform stable upper row gives, above a fixed initial threshold,
\[
     \mathbb P(|V_t|>R)\le C_T R^{-\sigma}.
\]
When \(\sigma>1\), layer cake therefore gives
\[
        \mathbb E[|V_t|1_{\{|V_t|>R\}}]
                         \le C_{T,\sigma}R^{1-\sigma}.
 \tag{UAW1}
\]
This is an original-law estimate; it is not a conditional posterior
moment or a truncation of the row.

At a fixed positive spatial copy write the original own posterior as
\(b\). Decompose only its physical velocity readout into
\(g_R(V)=V1_{\{|V|\le R\}}\) and \(h_R(V)=V1_{\{|V|>R\}}\).
For \(z\ge A^{-1}\), HMI/NPA's low-readout proof gives
\[
 \int_{1/A}^{H_0}v\int_0^T\omega\int
           2|\nabla b\cdot p\operatorname{Cov}(I,g_R(V)\mid X+G_z)|
                          \le C_T R\varepsilon,
 \tag{UAW2}
\]
where
\[
                \varepsilon=(\log A)^{-1/4}+\alpha^{1/4},
                   \qquad 0\le\omega\le1,\quad0\le v\le1,
\]
and \(v\) is decreasing.

For the tail readout, \(|\nabla b|\le C/\ell_z\),
\(|I-b|\le1\), and UAW1 yield
\[
 \int 2|\nabla b\cdot p\operatorname{Cov}(I,h_R(V)\mid X+G_z)|\,dy
                 \le C_T\ell_z^{-1}R^{1-\sigma}.
\]
The exact natural-floor integral
\(\int_{1/A}^{H_0}\ell_z^{-1}\,dz\le C_\sigma\)
then proves
\[
 \int_{1/A}^{H_0}v\int_0^T\omega\int
                  |\mathcal W_{\rm phys,density}|
            \le C_T[R\varepsilon+R^{1-\sigma}].
 \tag{UAW3}
\]
All terms are absolutely integrable on every such positive-copy
rectangle. No spatial-cutoff deletion limit is used.

Choose \(R=\varepsilon^{-1/\sigma}\), above its fixed initial
threshold for small \(\varepsilon\). It follows that
\[
 \boxed{\displaystyle
 \int_{1/A}^{H_0}v\int_0^T\omega\int
                  |\mathcal W_{\rm phys,density}|
       \le C_{T,\sigma}
             \bigl[(\log A)^{-1/4}+\alpha^{1/4}\bigr]^{
                                             (\sigma-1)/\sigma}.}
 \tag{UAW4}
\]
Thus the ORIGINAL full-tail physical current tends to zero in
absolute value on every joint \(\alpha\downarrow0,A\to\infty\)
diagonal, for \(1<\sigma<2\).

## UAW2. The same genuine bounded-source cohorts have a uniform tail

Suppose also that the BCM source has fixed bounded marks \(|W|\le B\).
Its true age population is
\[
 q_\eta(t)=e^{-t/\eta}\mu_t+
       {1\over\nu\eta}\mathbb E\sum_{s\le t}
            e^{-(t-s)/\eta}\delta_{(I,X_t,V_t)}
                       \quad\hbox{over actual source events }s .
\]
For \(R\) above a fixed multiple of \(B\) and the initial bound,
every actual source descendant satisfies the elementary split
\[
 \{|V_t|>R\}\subset
    \{|V_{s-}|>R/3\}
      \cup\{|V_t-V_s|>R/3\}.
\]
A harmless adjustment of the fixed constants absorbs the bounded
source mark. Conditional on the true POST-source history, the
unchanged original future has its structural maximal-increment
tail. The PRE contribution is averaged using the actual constant
source compensator; its incoming phase law is exactly the original
one. Thus actual source-stop disintegration and compensation give
\[
                 q_\eta(t)\{|V|>R\}\le C_{T,B}R^{-\sigma}
                        \quad\hbox{uniformly in }\eta.
 \tag{UAW5}
\]
Indeed the exponential coefficient integrates to at most one,
and the seeded term has the same original tail. No future-source
exclusion or new row under the age weight has been assumed.

Positive genuine killing only decreases this tail. Therefore the
same bound holds for
\((1-\eta)p^H+\eta q_\eta^H\), uniformly in \(\eta\).
The mixture's own risk is at most the original risk plus \(\eta T\),
as proved in NPA7. Repeating UAW1--4 gives
\[
 \boxed{\displaystyle
 \int_{1/A}^{H_0}v\int_0^T\omega\int
              |\mathcal W_{\rm phys,density}^{m_\eta^H}|
  \le C_{T,B,\sigma}
       \bigl[(\log A)^{-1/4}+\alpha^{1/4}+\sqrt\eta\bigr]^{
                                             (\sigma-1)/\sigma}.}
 \tag{UAW6}
\]
Every original jump and all source/death faces remain genuine.

## UAW3. Exact limitation

For the conservative original law the physical spatial equation
has no source, and its copied information identity is
\(\partial_tE=\mathcal W_{\rm phys}\).
For the actual coherent cohort, the identity additionally contains
the true perspective of its surviving births, age deaths and
PRE-weight/POST-phase genuine deaths.

In either case the directed EWR current remains
\[
                     \mathcal W_{\rm EWR}
                         =\mathcal W_{\rm phys}+\mathcal H_z,
                         \qquad \mathcal H_z\ge0.
\]
UAW4--6 do not make this total current small. The large-copy sharp
boundary ledger retains the positive heat described in NPA5/LCA.
At orders \(\sigma\le1\), UAW1 is unavailable; WNA's weighted
spatial population is a separate valid full-tail statement.

Exact dependencies:
HMI `pairing_heat_aware_information_multiplier.md`,
`6287d13e4f54930c171fdb519805f111a9e217bc`, with REQUIRED
`pairing_heat_multiplier_weight_scope.md`,
`96fae359c688b435f451bd8a32c64140b7a6e835`;
NPA `pairing_natural_copy_floor_absolute_work.md`,
`0e95e985f98ccb0a85dc43c7c7c321eccefbf545`;
WNA `pairing_weighted_full_tail_absolute_work.md`,
`b1f79d4fcf6ce84ac82f7751120662d56a1126e2`;
BCM `alternative_finite_clock_broad_cohort_mixture.md`,
`207d3b3f9874271190e66aa64703f9c5b06465f9`;
PST `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
`3bbea01809952f61915f6758eaa86d7ff5164f93`.
