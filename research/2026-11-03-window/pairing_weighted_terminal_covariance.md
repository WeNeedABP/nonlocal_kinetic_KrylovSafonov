# Weighted terminal subpopulations retain observed covariance coercivity

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new extension of NPE; independent audit requested. The proof keeps
the original dynamics throughout. Terminal selection is used only as a
bounded multiplier in the probability ledger.

Exact inputs, read at their stated versions:

- NPF, \`pairing_natural_scale_observed_covariance_floor.md\`,
  \`2f3fe17c8d1cc49384ed7af5d26b5012b341344f\`.
- NPE, \`pairing_selected_output_inverse_covariance.md\`,
  \`9005fc548032506f1174921393f8c27a690c06a6\`; independently audited
  in Communication's receipt \`8e3b44965eda6d8393d86719648fac0a42eae1cd\`.
- BGS, \`pairing_burgers_straightening_graph_tubes.md\`,
  \`a935b84da29d86a1e3d7c55344cef92f1fe33aad\`.
- For a lower floor only on small jumps, SBG
  \`communication_small_floor_burgers_graph_tubes.md\`,
  \`0bd2280dd819daf034483a513641f8f91fe6c024\`, with its required scope
  companion \`8ca8aa822c4a52996c8dd7b7f9edd231b0f4fec4\`.

## WPC1. Original law and an arbitrary bounded terminal weight

Let \((X,V)\) be the original conservative kinetic law in BGS/NPF:
\(dX_t=V_tdt\), with its actual predictable increment-even stable-comparable
velocity characteristics, no continuous velocity martingale part and zero
symmetric-truncation drift. No Markov assumption or original second
moment is imposed. The small-floor SBG variant is also allowed, with
its additional fixed time bound.

Fix \(T>0\), and let \(\mathfrak a\) be ANY random variable measurable
from the original trajectory and auxiliary randomness independent of the
spatial observation noise, with
\[
 0\le\mathfrak a\le1,\qquad
 M_{\mathfrak a}=E\mathfrak a>0,\qquad
 E[\mathfrak a|V_T|^2]<\infty.                         \tag{WPC1}
\]
It may be a genuinely future-dependent terminal restriction. We do not
condition the dynamics on it.

Let \(N_\ell\) be independent of the entire original law and of the
auxiliary randomness in \(\mathfrak a\), with positive \(C^1\) probability
density \(k_\ell\), where \(k_\ell(z)=\ell^{-d}k(z/\ell)\) and
\(|\nabla k|\le A k\). Put \(Q=X_T+N_\ell\) and define the UNNORMALIZED
selected output density and its velocity posterior by
\[
 \begin{split}
 \rho_{\mathfrak a}(y)&=E[\mathfrak a k_\ell(y-X_T)],\\
 m_{\mathfrak a}(y)&=
    \frac{E[\mathfrak a V_T k_\ell(y-X_T)]}
         {\rho_{\mathfrak a}(y)},\\
 \Sigma_{\mathfrak a}(y)&=
    \frac{E[\mathfrak a(V_T-m_{\mathfrak a}(y))
          \otimes(V_T-m_{\mathfrak a}(y))k_\ell(y-X_T)]}
         {\rho_{\mathfrak a}(y)},\\
 \zeta_{\mathfrak a}(y)&=\lambda_{\min}\Sigma_{\mathfrak a}(y).
 \end{split}                                         \tag{WPC2}
\]
The denominator is positive everywhere. Boundedness of a probability
density with bounded relative score follows, for example, by integrating
its pointwise exponential lower bound on a unit ball; hence WPC1 gives
finite, continuous posterior moments and their first derivatives.

Use exactly the structural exponent \(\beta\) supplied by PTC after
the BGS matrix change, and write
\[
 p_*=\frac2\beta+\frac{2}{\sigma(1+\sigma)},\qquad
 a_*=\frac2{1+\sigma}.                                \tag{WPC3}
\]
For every Borel \(E\subset\mathbb R^d\) of positive selected mass
\[
 \mathfrak m=\int_E\rho_{\mathfrak a}(y)dy
     =E[\mathfrak a1_{\{Q\in E\}}]>0
\]
and every sufficiently small \(\ell\), with
\(c_*\ell^{\sigma/(1+\sigma)}\le T\), one has
\[
 \boxed{\quad
 \int_E\rho_{\mathfrak a}(y)\zeta_{\mathfrak a}(y)dy
       \ge c\,\mathfrak m^{1+p_*}\ell^{a_*}.
 \quad}                                               \tag{WPC4}
\]
The constants do not depend on the geometry of \(E\), on the weight,
on \(M_{\mathfrak a}\), or on \(E[\mathfrak a|V_T|^2]\).
The latter is only a finiteness premise for the posterior formulas.
There is NO ordinary velocity-tail subtraction.

## WPC2. Weighted posterior algebra

The posterior likelihood comparison in NPE6 works for the finite
weighted measure \(E[\mathfrak a\delta_{(X_T,V_T)}]\) without alteration:
\[
 \Sigma_{\mathfrak a}(y)
   \preceq e^{2A|y-z|/\ell}\Sigma_{\mathfrak a}(z),
 \qquad
 \Sigma_{\mathfrak a}(z)
   \preceq e^{2A|y-z|/\ell}\Sigma_{\mathfrak a}(y).       \tag{WPC5}
\]
Likewise, for every fixed unit \(e\),
\[
 |\nabla(e\cdot m_{\mathfrak a})(y)|
       \le A\ell^{-1}
             \sqrt{e^T\Sigma_{\mathfrak a}(y)e}.         \tag{WPC6}
\]
The normalization \(M_{\mathfrak a}\) cancels in these posterior facts;
it will NOT cancel from the probability ledger.

Enlarge the initial filtration only by the independent observation
noise. At \(S=T-\delta\), set
\[
 C=X_S+\delta V_S+N_\ell,\qquad
 e_C=e_{\min}(\Sigma_{\mathfrak a}(C)),                 \tag{WPC7}
\]
using NPE's Borel minimum-eigenvector selection. These are measurable
from the enlarged left history. The posterior function in WPC2 is
a deterministic function determined by the original joint law and
the chosen weight; knowing that function does not reveal the future
value of \(\mathfrak a\).

On \(|Q-C|\le\ell\), WPC5 gives
\[
 e_C^T\Sigma_{\mathfrak a}(Q)e_C
       \le e^{4A}\zeta_{\mathfrak a}(Q).               \tag{WPC8}
\]
Let \(R=V_T-m_{\mathfrak a}(Q)\), and define
\[
 H=R^T\Sigma_{\mathfrak a}(Q)^+R.
\]
For \(\mathfrak a\,dP\)-almost every realization, \(R\) belongs to
the range of \(\Sigma_{\mathfrak a}(Q)\). On one such full selected
measure event, for EVERY \(e\),
\[
 |e\cdot R|^2\le(e^T\Sigma_{\mathfrak a}(Q)e)H.          \tag{WPC9}
\]
The exact selected conditional identity is most cleanly written as a
measure identity in \(y\):
\[
 E[\mathfrak a H\,1_{\{Q\in dy\}}]
   =\rho_{\mathfrak a}(y)
            \operatorname{rank}\Sigma_{\mathfrak a}(y)\,dy
   \le d\,\rho_{\mathfrak a}(y)\,dy.                   \tag{WPC10}
\]
It is NOT an assertion that \(E[H\mid Q]\le d\) under the unselected law.

Write \(\eta_E=\int_E\rho_{\mathfrak a}\zeta_{\mathfrak a}\).
WPC8--10 pay the correlated direction exactly:
\[
 E[\mathfrak a1_{\{Q\in E,\ |Q-C|\le\ell,\
                        |e_C\cdot R|>\epsilon\}}]
       \le d e^{4A}\eta_E/\epsilon^2.                \tag{WPC11}
\]

## WPC3. The original characteristic argument, with all losses retained

Choose
\[
 \begin{split}
 M&=M_0\mathfrak m^{-1/\sigma},\\
 c_0&=c_{00}\mathfrak m^{1/(1+\sigma)},\\
 \delta&=c_0\ell^{\sigma/(1+\sigma)},\\
 b&=b_0\mathfrak m^{1/\beta},\qquad
 \epsilon=b\delta^{1/\sigma}.
 \end{split}                                         \tag{WPC12}
\]
Here \(M_0\) is chosen large, then \(c_{00}\) small, then \(b_0\)
small. They depend only on the structural data and on \(A\).
The original maximal estimate gives
\[
 P(|V_T-V_S|>M\delta^{1/\sigma})\le\mathfrak m/16,
 \qquad
 P(|Q-C|>\ell)\le\mathfrak m/16.                      \tag{WPC13}
\]
Since \(\mathfrak a\le1\), the same numerical bounds hold for the
selected masses of these bad events. No selected process estimate
is invoked.

On the left-history event
\(\{\zeta_{\mathfrak a}(C)\le e^{2A}\epsilon^2\}\), the scalar function
\(e_C\cdot m_{\mathfrak a}\) has gradient at most
\(A e^{2A}\epsilon/\ell\) on \(B(C,\ell)\), by WPC5--6.
Compose with the metric projection onto this ball to make a global
Lipschitz extension. Outside the stated left-history event use a
constant scalar. Insert it in direction \(e_C\), and set the other
components to \((I-e_C\otimes e_C)V_S\). Shift its spatial argument
by the already known \(N_\ell\). This gives the same jointly measurable,
left-history-selected vector graph as NPE4, with deterministic
Lipschitz bound \(L_*=A e^{2A}\epsilon/\ell\).

Apply BGS to this graph on \([S,T]\). The Burgers matrix satisfies
\(\|A_T-I\|\le C\delta L_*\). The transverse residual is paid because
\[
 M c_0^{1+1/\sigma}=M_0c_{00}^{1+1/\sigma}.           \tag{WPC14}
\]
In particular, on
\[
 \begin{split}
 \mathcal G_E=\{&
 Q\in E,\ |Q-C|\le\ell,\
 |V_T-V_S|\le M\delta^{1/\sigma},\\
 &\zeta_{\mathfrak a}(Q)\le\epsilon^2,\
 |e_C\cdot[V_T-m_{\mathfrak a}(Q)]|\le\epsilon\},
 \end{split}                                         \tag{WPC15}
\]
one has \(|e_C\cdot Z_T|\le3\epsilon\). This assertion uses the original
\(V_T\), so no clipping/core event is required.

PTC applies conditionally on the enlarged left history to the ORIGINAL
transformed process. Thus
\[
 E[\mathfrak a1_{\mathcal G_E}]
   \le P(\mathcal G_E)
   \le C(3b)^\beta\le\mathfrak m/4.                  \tag{WPC16}
\]
Conversely WPC11, WPC13 and selected Markov give
\[
 E[\mathfrak a1_{\mathcal G_E}]
   \ge \tfrac78\mathfrak m
           -(1+d e^{4A})\eta_E/\epsilon^2.           \tag{WPC17}
\]
The upper bound never conditions on \(\mathfrak a\), and the lower
bound never assumes that it was known at \(S\). Combining gives
\[
 \eta_E\ge c\mathfrak m\epsilon^2
       =c\mathfrak m^{1+2/\beta+2/[\sigma(1+\sigma)]}
                             \ell^{2/(1+\sigma)},
\]
which is WPC4.

For the SBG small-floor case, the internal \(\delta\) is also chosen
below its fixed tail-completion time bound. Completion occurs only
after graph straightening, exactly as in SBG. Original futures and
the terminal selection variable are unchanged on the no-added-tail
event; the proof still uses original-event probabilities.

## WPC4. Inverse moments and the density-weighted pointwise floor

Applying WPC4 to
\(E_u=\{\zeta_{\mathfrak a}\le u\ell^{a_*}\}\) gives
\[
 \int_{E_u}\rho_{\mathfrak a}
        \le \min\{M_{\mathfrak a},\,C u^{1/p_*}\}.
                                                               \tag{WPC18}
\]
Consequently, for every \(0<q<1/p_*\),
\[
 \boxed{\quad
 \int\rho_{\mathfrak a}(y)
          \zeta_{\mathfrak a}(y)^{-q}dy
   \le C_q M_{\mathfrak a}^{\,1-p_*q}
                           \ell^{-a_*q}
   \le C_q\ell^{-a_*q}.
 \quad}                                               \tag{WPC19}
\]
For completeness, layer cake bounds the dimensionless integral by
\(q\int_0^\infty u^{-q-1}
  \min\{M_{\mathfrak a},Cu^{1/p_*}\}\,du\).
Split at \(u=(M_{\mathfrak a}/C)^{p_*}\); both pieces have exactly
the power \(M_{\mathfrak a}^{1-p_*q}\). The endpoint is not claimed.

The output density also has relative score at most \(A/\ell\).
For \(E=B(y,\ell)\), its mass satisfies
\(\mathfrak m_y\asymp\ell^d\rho_{\mathfrak a}(y)\).
WPC5 gives
\(\eta_E\le e^{2A}\mathfrak m_y\zeta_{\mathfrak a}(y)\).
Hence, at EVERY output,
\[
 \boxed{\quad
 \Sigma_{\mathfrak a}(y)\succeq
   c[\ell^d\rho_{\mathfrak a}(y)]^{p_*}
                             \ell^{a_*}I_d.
 \quad}                                               \tag{WPC20}
\]
Positive definiteness is a conclusion. No positive lower bound for
the selected density is asserted.

## WPC5. Full-tail weighted moments and exact scope

A principal application is
\[
              \mathfrak a=w(V_T),\qquad
              w(v)=e^{-|v|^2}.                       \tag{WPC21}
\]
Then \(0<\mathfrak a\le1\) and
\(E[\mathfrak a|V_T|^2]\le\sup_v|v|^2e^{-|v|^2}\)
for EVERY original full-tail stable order. Thus WPC18--20 apply with
no ordinary velocity moment premise, no changed law, no deleted jump,
and no auxiliary clipping tail. This is the Gaussian-weighted
conditional covariance appearing in PWI's positive moment tensor.

The same proof works conditionally on an actual incoming history:
form the posterior from that regular conditional original law and
choose any bounded terminal weight satisfying its conditional
second-moment premise. The posterior functions are measurable from
the incoming history, and the later focal center and eigenvector
are measurable at the internal left time. Revealing only independent
copy noise preserves the conditional characteristics. A positive-age
interval of the required length must remain available.

For example, on an interval of length \(h\), take
\(\ell=h^{1+1/\sigma}\) and
\(\mathfrak a=\exp[-|V_{S+h}-V_S|^2/h^{2/\sigma}]\).
Conditional weighted inverse covariance is bounded by
\(C_qh^{-2q/\sigma}\), uniformly in the incoming phase.
The original maximal estimate gives a structural positive lower
bound for its selected mass. This is a weighted assertion about
the actual future, not a new normalized process.

If a desired weight exceeds one, WPC applies after division by a
deterministic bound \(C\), and the unnormalized selected mass in
WPC4 must also be divided by \(C\). Undoing that normalization costs
\(C^{p_*}\) in the lower bound and analogous factors in inverse
moments. A source-age/count truncation therefore brings its genuine
normalization costs; WPC does not remove them.

WPC does not give a scale-independent covariance tail, a favorable
EWR current sign, or arbitrary Borel graph exclusion. In particular
its pointwise lower bound degenerates with both observation scale
and selected output density. Its substantive addition is that the
actual covariance coercivity and inverse moments survive arbitrary
bounded original terminal restrictions with finite selected moments.
