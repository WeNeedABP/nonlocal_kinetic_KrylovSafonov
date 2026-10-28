# Exact path-entropy cost of the genuine fast Gaussian resets

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: written auxiliary proof, awaiting independent reconstruction. This is
an estimate for the actual FGR changes of law, not a counterexample to the
kinetic Hölder target or to the FRTC trace premise.

Sources inspected in full: `finite_gaussian_reset_equivalence_20261027a.md`
(FGR), `fast_reset_trace_resolution_criterion_20261027a.md` (FRTC),
`limiting_spatial_label_partition_20261027a.md` (LSP), and
`fast_reset_free_semigroup_duhamel_20261027a.md` (FSD).

## PRE1. Setup and statement

Fix $0<\sigma<2$, $d\ge1$, $0<\lambda\le\Lambda$, and $T>0$.
Use exactly FGR's filtered probability space and its probability $P$, with
actual predictable even velocity jump compensator

$$\lambda |w|^{-d-\sigma}\le K_t(w)\le\Lambda |w|^{-d-\sigma}.$$

There is no continuous velocity martingale and the symmetric-truncation
velocity drift is zero. For each finite $q\ge1$, FGR constructs $Q_q$ with
the same initial law by the likelihood

$$
L_q=\exp(-qT)\prod_{s\le T}(1+a_{q,s}(\Delta V_s)),\qquad
a_{q,t}(w)=\frac{q\gamma_q(V_{t-}+w)}{K_t(w)},
$$

where $\gamma_q$ is the $N(0,qI_d)$ density. All probabilities below are on
this same original terminal sigma field; reset marks are only an optional
subsequent enlargement. Assume $E_P(1+|V_0|^2)^{\beta/2}=M<\infty$ for one
$0<\beta<\min(1,\sigma)$, as provided by the LSP application.

Then, uniformly over the predictable original coefficients in these bounds,

$$
D(Q_q\Vert P)=\left(1+\frac\sigma2\right)qT\log q+O(qT),
\qquad q\ge2.                                      \tag{PRE1.1}
$$

The implicit constant depends only on $d,\sigma,\lambda,\Lambda,\beta,M$.
Here $D(Q\Vert P)=E_Q\log(dQ/dP)$ is path relative entropy; it is not the
entropy of a position marginal. In particular the leading coefficient is
independent of $d$.

Moreover, the likelihoods satisfy $L_q\to0$ $P$-almost surely as
$q\to\infty$. Thus these finite equivalent changes of law are not uniformly
integrable as a family. The exact label survives every finite change, but
there is no single uniform likelihood bound to transfer its base-law trace.

## PRE2. Pointwise entropy-density bounds

Write $J=q\gamma_q(v+w)$ and $a=J/K$. The predictable entropy density is

$$
\Phi_q(v,K)=\int\big[(K+J)\log(1+J/K)-J\big],dw.       \tag{PRE2.1}
$$

Its integrand is nonnegative. Set $m=d+\sigma$, $z=(v+w)/\sqrt q$ and
$b=v/\sqrt q$. If $k(w)=K(w)|w|^{d+\sigma}\in[\lambda,\Lambda]$, then

$$
a=\frac{q^{1+\sigma/2}\gamma_1(z)|z-b|^m}{k(w)}
\le Cq^{1+\sigma/2}(1+|b|)^m.                         \tag{PRE2.2}
$$

The last inequality follows from boundedness of
$e^{-|z|^2/2}(1+|z|)^m$. Since

$$ (1+a)\log(1+a)-a\le a\log(1+a), $$

we obtain

$$
\Phi_q(v,K)\le q\left[\left(1+\frac\sigma2\right)\log q
                   +C+m\log(1+|v|/\sqrt q)\right].     \tag{PRE2.3}
$$

For the lower bound, the exact algebraic inequality

$$ (K+J)\log(1+a)-J\ge J\log a-J $$

holds for every $a>0$. Its right side is integrable. Changing variables to
$z$ yields

$$
\int J\log a,dw
=q\left[\left(1+\frac\sigma2\right)\log q
 +\int\gamma_1\log\gamma_1
 +m\int\gamma_1(z)\log|z-b|,dz
 -\int\gamma_1(z)\log k(\sqrt q(z-b)),dz\right].
$$

The logarithmic singularity has a uniform lower bound in $b$: its negative
part is at most
$\|\gamma_1\|_\infty\int_{|y|<1}|\log|y||\,dy<\infty$.
Also $\log k\le\log\Lambda$. Consequently

$$
\Phi_q(v,K)\ge q\left[\left(1+\frac\sigma2\right)\log q-C\right]
                                                        \tag{PRE2.4}
$$

uniformly in **every** $v$, with no localization needed. A negative right
side for small $q$ is harmless.

## PRE3. Logarithmic velocity moments under the actual reset law

Let $\varphi(v)=(1+|v|^2)^{\beta/2}$. Its second derivatives are bounded,
and for $|w|\ge1$,
$|\varphi(v+w)-\varphi(v)|\le C|w|^\beta$ uniformly in $v$.
Evenness and the stable upper bound therefore give
$|L_{K_t}\varphi(v)|\le C$ uniformly. The actual reset generator sends it to
$q(m_q-\varphi(v))$, where $m_q=\int\varphi\gamma_q\le Cq^{\beta/2}$.
The stopped Dynkin identity with integrating factor $e^{qt}$, followed by
the usual nonnegative Lyapunov localization, gives

$$
E_{Q_q}\varphi(V_t)
\le e^{-qt}M+m_q(1-e^{-qt})+C/q
\le M+Cq^{\beta/2}+C.                                \tag{PRE3.1}
$$

For precision, one may first stop on exit from balls and truncate large
jumps, use the displayed uniform original-generator bound and the finite
Gaussian $\beta$ moment, and then use Fatou. This provides the integrability
needed to remove the localization in the Dynkin formula itself.
By Jensen and $(1+a)^\beta\le C(1+a^\beta)$,

$$
\sup_{q\ge1,,t\le T}E_{Q_q}\log(1+|V_t|/\sqrt q)\le C_{\beta,M}. \tag{PRE3.2}
$$

Combining (PRE2.3) and (PRE3.2) proves integrability of
$\int_0^T\Phi_q(V_{t-},K_t)\,dt$ under $Q_q$.

## PRE4. Entropy identity and the asymptotic

FGR gives $dQ_q=L_q,dP$ and the new jump compensator $K+J$.
The logarithm is the uncompensated sum

$$ \log L_q=-qT+\sum_{s\le T}\log(1+a_{q,s}(\Delta V_s)). $$

The nonnegative jump sum has finite $Q_q$ expectation: its compensator
integral equals $\int_0^T(\Phi_q+q)dt$, finite by PRE3. Thus Tonelli and
compensation apply without an unverified exponential-moment criterion and
give the exact identity

$$ D(Q_q\Vert P)=E_{Q_q}\int_0^T\Phi_q(V_{t-},K_t)\,dt. \tag{PRE4.1} $$

Integrating (PRE2.3)--(PRE2.4), and using (PRE3.2), proves (PRE1.1).
The same formula holds before any bounded stopping time, with the stopped
likelihood and corresponding stopped integral. In particular on
$\{|V_{t-}|\le R\sqrt q\}$ the pointwise upper bound is at most
$q[(1+\sigma/2)\log q+C+(d+\sigma)\log(1+R)]$.

## PRE5. Almost-sure escape of the likelihood family

For $p=d+\sigma>\sigma$, the stable upper bound implies

$$ \sum_{s\le T}|\Delta V_s|^p<\infty\qquad P\text{-almost surely}. $$

Indeed the expectation of the sum over $|\Delta V_s|\le1$ is bounded by
$CT\int_0^1r^{p-\sigma-1}dr$, and the number of larger jumps is finite
almost surely. Each jump is finite because the paths are conservative.
The lower bound on $K$ and $\sup\gamma_q\le Cq^{-d/2}$ give

$$
\log L_q\le -qT+\sum_s a_{q,s}(\Delta V_s)
\le -qT+Cq^{1-d/2}\sum_s|\Delta V_s|^{d+\sigma}.       \tag{PRE5.1}
$$

The second term is $o(q)$ for every $d\ge1$, proving $L_q\to0$ almost surely.
Since every $E_PL_q=1$, uniform integrability is impossible. Equivalently,
the full path laws become asymptotically singular relative to $P$ in total
variation. For a direct check, under $Q_q$ the genuine resets have rate $q$
and receiving law $N(0,qI_d)$. For each fixed $R$, the probability that no
reset receives $|u|>R$ is
$\exp[-qT\,P(|N(0,qI_d)|>R)]\to0$; any such reset forces
$\sup_{t\le T}|V_t|>R$. Under $P$ that supremum is finite almost surely.
Take first $q\to\infty$ and then $R\to\infty$.

## PRE6. Consequence and its exact limit

For a binary event $E$ with $P(E)=\varepsilon\in(0,1)$, the elementary
binary entropy inequality gives

$$ Q_q(E)\le\frac{D(Q_q\Vert P)+\log2}{\log(1/\varepsilon)}. \tag{PRE6.1} $$

The same argument applies on the enlarged space with independent physical
observation time and Gaussian observation noise, because adjoining their
identical laws changes neither the entropy nor the likelihood.
The base-law LSP risk at $r=q^{-\kappa}$ is only known to be
$O((\log q)^{-\theta})$. Thresholding a base-law predictor at $1/2$ makes
its misclassification probability at most four times its squared error.
Inserting that **available upper bound** in (PRE6.1) cannot yield a useful
vanishing estimate: it provides a denominator of only order $\log\log q$,
whereas the path entropy is of order $q\log q$.

This is a limitation of that direct entropy-transfer proof from the
currently known rate, not a lower bound on the actual prediction error.
The true base-law error might be far smaller; the path-entropy estimate
does not rule that out. Nor does path asymptotic singularity imply singular
position marginals. The FSD observed spatial overlap and the FRTC predictor
problem are unchanged.

## PRE7. A useful neighboring-rate comparison

For $q,p\ge1$ on the same FGR space, the predictable original $K$ is the
same path functional. Convexity of relative entropy (the scalar log-sum
inequality) gives

$$
(K+J_q)\log\frac{K+J_q}{K+J_p}-(J_q-J_p)
\le J_q\log\frac{J_q}{J_p}-(J_q-J_p).
$$

After integration in receiving velocity and time, the right side is
deterministic. The Gaussian formula therefore yields

$$
D(Q_q\Vert Q_p)\le T\left[q\log\frac qp-q+p
       +\frac{dq}{2}\left(\frac qp-1-\log\frac qp\right)\right]. \tag{PRE7.1}
$$

One can justify the likelihood identity by localization and the integrable
Gaussian log density ratio; alternatively apply the jump relative-entropy
formula first after localization and then lower semicontinuity. This is an
upper bound, since forgetting the latent classification of a jump as an
original jump or a reset can only decrease entropy.
When $|q-p|\le p/2$, it is at most $C_dT(q-p)^2/p$.
Thus nearby reset laws have a controlled path variation. This alone does
not compactify the family at $q=\infty$: its natural square-root-rate
parameter still has infinite total length, consistently with PRE5.
