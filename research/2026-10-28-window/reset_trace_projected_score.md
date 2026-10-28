# The projected reset score and a finite-information-length criterion

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: auxiliary likelihood calculus and conditional criterion, awaiting
independent reconstruction. No estimate proving the criterion is asserted.

Use the same actual FGR family $Q_q$, $q\ge1$, on one original filtered path
space as in `reset_trace_path_entropy.md`. Write $J_q(t,w)=q\gamma_q(V_{t-}+w)$.
The original predictable functional $K_t(w)$ is fixed on that space when the
parameter $q$ changes. This is a property of FGR's change of measure; it
does not mean the coefficient is frozen along the actual dynamics.

## PFS1. Exact path score

At receiving velocity $u$, set

$$ b_q(u)=1-\frac d2+\frac{|u|^2}{2q},\qquad
\partial_qJ_q(u)=\gamma_q(u)b_q(u). $$

The score process under $Q_q$ is

$$
S_q(t)=\int_0^t\!\int
\frac{\partial_qJ_q(s,w)}{K_s(w)+J_q(s,w)}
\big[N(ds,dw)-(K_s(w)+J_q(s,w))\,dw\,ds\big].          \tag{PFS1.1}
$$

It is a square-integrable martingale. Indeed

$$
\int\frac{(\partial_qJ_q)^2}{K+J_q}\,dw
\le\int\frac{(\partial_qJ_q)^2}{J_q}\,dw
=\frac1q E\left(1-\frac d2+\frac{|G|^2}{2}\right)^2
=\frac{1+d/2}{q}.                                    \tag{PFS1.2}
$$

The receiving change of variables removes the current velocity completely.
The Gaussian calculation uses $E|G|^2=d$ and
$\operatorname{Var}(|G|^2)=2d$.
Since $\int\partial_qJ_q,dw=1$, its uncompensated form is

$$ S_q(t)=-t+\sum_{s\le t}
\frac{\partial_qJ_q(s,\Delta V_s)}{K_s(\Delta V_s)+J_q(s,\Delta V_s)}.
                                                               \tag{PFS1.3}
$$

Absolute integrability of this sum follows from
$\int|\partial_qJ_q|\,dw=E|b_q(\sqrt qG)|<\infty$.
Thus there is no omitted small-jump compensation.

## PFS2. Differentiating the likelihood is justified in quadratic mean

For fixed $p\ge1$ and $q$ close to $p$, write $R_{q,p}=dQ_q/dQ_p=L_q/L_p$.
Its stochastic-exponential integrand under $Q_p$ is

$$ A_{q,p}=\frac{J_q-J_p}{K+J_p}. $$

The deterministic bound

$$
\int A_{q,p}^2(K+J_p)\,dw
\le\int\frac{(J_q-J_p)^2}{J_p}\,dw=:C_{q,p}            \tag{PFS2.1}
$$

is finite when $q<2p$. Direct Gaussian integration gives

$$
C_{q,p}=\frac{q^2}{p}
\left[\frac{p^2}{q(2p-q)}\right]^{d/2}-2q+p
=\left(1+\frac d2\right)\frac{(q-p)^2}{p}
 +O_p(|q-p|^3).                                     \tag{PFS2.2}
$$

The square-martingale identity and Gronwall give
$E_{Q_p}(R_{q,p}(t)-1)^2\le e^{tC_{q,p}}-1$.
After dividing its stochastic-integral equation by $q-p$, the integrand
converges in the same quadratic norm to
$\partial_pJ_p/(K+J_p)$. The remaining product error contains
$(R_{q,p}-1)A_{q,p}/(q-p)$; its squared integral tends to zero by the
preceding bound and (PFS2.1). Gaussian domination on a fixed neighborhood
of $p$ handles the difference-quotient integrand. Consequently

$$ \frac{R_{q,p}(T)-1}{q-p}\longrightarrow S_p(T)
       \quad\hbox{in }L^2(Q_p).                     \tag{PFS2.3} $$

This proves differentiation under expectations and quadratic-mean
differentiability of the square-root likelihoods. It avoids merely formal
termwise differentiation of an infinite product.

## PFS3. Exactly observed time and position retain only a conditional score

Let $U$ be independent uniform time on a fixed $[t_0,T]$, and put
$Y=(U,X_U)$. Define $\mu_q=\mathcal L_{Q_q}(Y)$ and
$\mu=\mathcal L_P(Y)$, with $w_q=d\mu_q/d\mu$ as in PET.
The projected score is exactly

$$ s_q(Y)=E_{Q_q}[S_q(U)\mid U,X_U].                  \tag{PFS3.1} $$

To verify it, first condition (PFS2.3) on $Y$, using contraction of conditional
expectation in $L^2$. The projected relative likelihood is
$E_{Q_p}[R_{q,p}(T)\mid Y]$. The future score increment has conditional
mean zero:
$E[S_p(T)-S_p(U)\mid U,\mathcal F_U]=0$.
This follows by first conditioning on the independent value of $U$ and
then using the martingale property. Thus the conditional terminal score
equals the one in (PFS3.1).

The projected Fisher information is

$$
\mathcal J_X(q)=\int|s_q|^2d\mu_q
=E_{Q_q}\left|E_{Q_q}[S_q(U)\mid U,X_U]\right|^2
\le\left(1+\frac d2\right)\frac{EU}{q}.              \tag{PFS3.2}
$$

For the exact failure law, the tag $I=\chi(Y)$ adds no information beyond
$Y$, so this same score describes the **joint tagged** projected law.
This last point is special to the exact spatial-label limit.

## PFS4. A sufficient finite-length estimate

The square-root projected densities satisfy, in $L^2(\mu)$,

$$ \partial_q\sqrt{w_q}=\tfrac12\sqrt{w_q}\,s_q. $$

On compact parameter intervals this follows from PFS2 and conditional
projection; the local quadratic bounds give local absolute continuity.
It follows that, for $q>p\ge1$,

$$
\|\sqrt{w_q}-\sqrt{w_p}\|_{L^2(\mu)}
\le\frac12\int_p^q\sqrt{\mathcal J_X(a)}\,da.        \tag{PFS4.1}
$$

Hence the additional estimate

$$ \int_1^\infty\sqrt{\mathcal J_X(q)}\,dq<\infty     \tag{PFS4.2}
$$

would make $\sqrt{w_q}$ Cauchy in $L^2(\mu)$, with a nonnegative limit of
norm one. Therefore $w_q$ converges in $L^1(\mu)$, and in particular is
uniformly integrable. PET4 would then contradict the actual observed risk
floor. Equivalently, the tagged measures would converge in total variation
while retaining the same disjoint carriers $\{\chi=0\}$ and $\{\chi=1\}$,
whereas FSD and the free-flight limit prescribe overlapping Gaussian
weak limits for those tags.

For example, any bound
$\mathcal J_X(q)\le Cq^{-2}(\log q)^{-2-\varepsilon}$ for $q\ge2$, with
$\varepsilon>0$, would suffice. This is a **sufficient hypothesis only**.
The available path-information estimate (PFS3.2) is of order $q^{-1}$ and
does not give (PFS4.2).

Thus the exact quantitative question is whether forgetting velocity and
the reset history forces enough cancellation in (PFS3.1). No conditional
independence of the future coefficient, no phase density, and no derivative
of that coefficient was used to derive this question. The necessary new
estimate must still use the actual stable/transport dynamics.
