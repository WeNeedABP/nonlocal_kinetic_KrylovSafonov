# A projected-likelihood entropy criterion for the exact reset trace

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: written conditional reduction and necessary concentration theorem;
independent reconstruction pending. No projected entropy upper bound is
claimed. The exact unrestricted target remains unresolved.

Inputs read in full: LSP (`limiting_spatial_label_partition_20261027a.md`),
FGR (`finite_gaussian_reset_equivalence_20261027a.md`), FSD
(`fast_reset_free_semigroup_duhamel_20261027a.md`), and FRTC
(`fast_reset_trace_resolution_criterion_20261027a.md`). Their conclusions
are used with their recorded hypotheses, especially the one actual limiting
failure law, the fixed Borel label, the joint initial law, and the positive
observation-time interval.

## PET1. The precise projected measures

Suppose failure at one fixed target parameter tuple yields LSP's law $P$,
tag $I$, and exact Borel label $I=\chi(t,X_t)$ for $dt\otimes P$ almost every
point. For every finite $q\ge1$, use the **same** FGR law $Q_q$ with genuine
rate-$q$ receiving resets $N(0,qI_d)$ and unchanged initial tagged law.
Let $U$ be independent uniform time on $[t_0,T]$, where $0<t_0<T$ is fixed.
Define probability measures on exactly observed physical time and position,

$$ \mu=\mathcal L_P(U,X_U),\qquad \mu_q=\mathcal L_{Q_q}(U,X_U). $$

FGR equivalence gives $\mu_q\sim\mu$. Write

$$ w_q=\frac{d\mu_q}{d\mu},\qquad
 H_q=\int w_q\log w_q\,d\mu=D(\mu_q\Vert\mu). $$

The same derivative is valid after adjoining the tag, since both laws have
$I=\chi(U,X_U)$ almost surely. It is also valid after adjoining an independent
standard spatial Gaussian $G$. No velocity density is involved.

For $r>0$, write

$$ R_P(r)=E_P\operatorname{Var}(I\mid U,X_U+rG),\qquad
R_q(r)=E_{Q_q}\operatorname{Var}(I\mid U,X_U+rG). $$

LSP gives, after restriction from $[0,T]$ to $[t_0,T]$,

$$ R_P(e^{-s})\le Cs^{-\theta},\qquad s\ge S_0,\quad
\theta=\frac\beta{d+\sigma+\beta}>0.                  \tag{PET1.1} $$

Restriction costs at most $T/(T-t_0)$ because physical time is observed
exactly. For one sufficiently large fixed $L$ depending on this law, FSD
and the critical-prefactor corollary give constants $\rho>0$, $q_0<\infty$
such that

$$ R_q(r_q)\ge\rho,\qquad
r_q=Lq^{-1-1/\sigma},\quad q\ge q_0.                 \tag{PET1.2} $$

In particular
$\delta_q:=R_P(r_q)\le C_1(\log q)^{-\theta}$ for all sufficiently large $q$.

## PET2. Entropy transfer for a squared-loss predictor

Let $g_q(t,y)=E_P[I\mid U=t,X_U+r_qG=y]$ be a Borel version of the base-law
posterior, with values in $[0,1]$. Define the conditional squared loss
on the unblurred projected space by

$$ e_q(t,x)=E_G|\chi(t,x)-g_q(t,x+r_qG)|^2\in[0,1]. $$

Then

$$ \int e_q\,d\mu=\delta_q,qquad
\int e_qw_q\,d\mu\ge R_q(r_q)\ge\rho.               \tag{PET2.1} $$

The second inequality is simply posterior optimality under $Q_q$; the base
posterior is one admissible predictor under that law.

Adjoin an independent uniform random variable $A\in[0,1]$ and take the event
$E_q=\{A\le e_q(U,X_U)\}$. Its base probability is $\delta_q$, and its
$Q_q$ probability $a_q$ is at least $\rho$. Adjoining $A$ does not change
relative entropy. Binary data processing therefore gives

$$
H_q\ge a_q\log\frac{a_q}{\delta_q}
 +(1-a_q)\log\frac{1-a_q}{1-\delta_q}
\ge a_q\log(1/\delta_q)-\log2.
$$

For $0<\delta_q<1$ this implies

$$ H_q\ge\rho\log(1/\delta_q)-\log2.                 \tag{PET2.2} $$

If $\delta_q=0$, absolute continuity gives
$\int e_qw_q\,d\mu=0$, contradicting (PET2.1), so this case cannot occur in
the putative failure law at these scales. If $H_q=\infty$, the bound remains
valid without further qualification.

More generally, without using a risk floor, the same proof gives the useful
transfer inequality

$$ R_q(r)\le
\frac{H_q+\log2}{\log(1/R_P(r))},\qquad 0<R_P(r)<1.  \tag{PET2.3} $$

Indeed the $Q_q$ error of the base posterior bounds the optimal $Q_q$ error
from above; the binary entropy estimate bounds that posterior error by the
right side. Exact labels for the same $\chi$ are essential to using only
the projected derivative $w_q$ here.

## PET3. Necessary concentration and sufficient closure

Combining (PET1.1)--(PET2.2) gives the new necessary condition

$$ H_q\ge\rho\theta\log\log q-O(1).                 \tag{PET3.1} $$

Thus every putative LSP failure law must create at least a logarithmic-in-
logarithm divergence of its **projected occupation** entropy under the
genuine fast resets. This is much smaller than the actual full path-entropy
cost $(1+\sigma/2)qT\log q+O(qT)$ proved in
`reset_trace_path_entropy.md`; data processing alone cannot bridge them.

Conversely, for the particular LSP law it would suffice to prove along one
sequence $q_n\to\infty$ that

$$ H_{q_n}=o(\log\log q_n).                           \tag{PET3.2} $$

Indeed (PET2.3) and $\log(1/\delta_q)\ge\theta\log\log q-O(1)$ would then
give $R_{q_n}(r_{q_n})\to0$, contradicting (PET1.2). This is a new sufficient
quantitative projected-entropy criterion for the existing exact trace route.
Its bound may depend on this one law. No uniform structural estimate is
needed to exclude that fixed-tuple failure law.

The criterion is **not proved** here: the actual stable/reset characteristics
must still supply such a projected entropy upper bound. In particular the
full path-entropy estimate supplies only an upper bound of order $q\log q$,
and fixed-$q$ finiteness of entropy supplies no diagonal control.

## PET4. Relative $L^p$ and high-likelihood tails

For every fixed $p>1$, Holder's inequality and $0\le e_q\le1$ give

$$
\rho\le\int e_qw_q\,d\mu
\le\|w_q\|_{L^p(\mu)}\left(\int e_q^{p/(p-1)}d\mu\right)^{1-1/p}
\le\|w_q\|_{L^p(\mu)}\delta_q^{1-1/p}.
$$

Therefore a failure law necessarily obeys

$$ \|w_q\|_{L^p(\mu)}
\ge c_p(\log q)^{\theta(1-1/p)}.                     \tag{PET4.1} $$

This includes the possibility that the norm is infinite. A subsequential
upper bound $o((\log q)^{\theta(1-1/p)})$ for any one fixed $p>1$ would
instead close the trace route.

There is also an explicit relative-concentration statement. For any $A>0$,

$$ \rho\le A\delta_q+\int_{\{w_q>A\}}w_q\,d\mu. $$

Taking $A_q=\rho/(2\delta_q)$ shows

$$ \mu_q(w_q>A_q)\ge\rho/2,\qquad
\mu(w_q>A_q)\le1/A_q\le C(\log q)^{-\theta}.         \tag{PET4.2} $$

The first inequality is an actual necessary concentration of a positive
reset occupation mass on sets of vanishing base occupation. It refers to
the exact same time/position space, not to high velocities in path space.

Uniform integrability of $\{w_{q_n}\}$ relative to $\mu$ would already
contradict (PET4.2), and hence suffice, without a prescribed rate. This is
weaker than a uniform $L^p$ hypothesis but still currently unproved for
the actual changing-reset laws. Conversely (PET3.2) is a useful quantitative
sufficient hypothesis even though it allows unbounded entropy.

## PET5. Next executable mathematical step

Estimate $E_P[L_q\mid U,X_U]$ directly, because this conditional expectation
is exactly $w_q$ (with the terminal likelihood and the independent $U$).
The test must preserve the live original predictable coefficient. A bound
on $L_q$ itself is inadequate by PRE1/PRE5; a fixed-law young-age estimate
does not control these changing-$q$ projected derivatives. A successful
subloglog entropy bound, the stated $L^p$ bound, or uniform integrability
along one sequence would each contradict the established observed risk
floor. No such upper bound has yet been supplied.
