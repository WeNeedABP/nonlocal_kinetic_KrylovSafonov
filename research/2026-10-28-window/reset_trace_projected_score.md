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

## PFS5. An exact score covariance isolates adaptation to the original kernel

There is a useful actual-law identity before attempting any Gaussian
integration by parts in the reset marks. Fix a terminal time $t\le T$,
a bounded Borel spatial payoff $\phi$, and $r>0$. Let

$$ u_h^q(x,v)=E^{\mathrm{free},q}_{x,v}(\phi*\gamma_{r^2})(\bar X_h) $$

be FSD's free backward test. The actual predictable coefficient is retained
in the exact Duhamel discrepancy

$$
\Delta_q^i(\phi,r)=E_{Q_q}[1_{I=i}(\phi*\gamma_{r^2})(X_t)]
 -E^{\mathrm{free},q}[1_{I=i}(\phi*\gamma_{r^2})(\bar X_t)]
=E_{Q_q}\int_0^t1_{I=i}L_{K_s}u_{t-s}^q(X_s,V_s)\,ds.
$$

For fixed finite $q,r$, differentiation is legitimate by PFS2 and the
smooth, bounded free tests. Conditioning the terminal score on the past
at time $s$ gives the exact formula

$$
\partial_q\Delta_q^i
=E_{Q_q}\int_0^t1_{I=i}
 \left[S_q(s)L_{K_s}u_{t-s}^q
                  +L_{K_s}(\partial_qu_{t-s}^q)\right](X_s,V_s)\,ds.
                                                               \tag{PFS5.1}
$$

There is **no derivative of $K$** in this identity: $K$ is a fixed predictable
path functional in the likelihood construction. Its response to the changed
law is retained in the first, score-weighted term. Replacing that term by
zero would silently freeze the evolved coefficient/occupation.

The identity also gives the following quantitative, but still smoothed,
bound. With $B_\sigma(q,r)=q^{-\sigma}+q^{-1-\sigma}r^{-\sigma}$ as in FSD,

$$
\sum_i\|\partial_q(p_{q,i}^r-\bar p_{q,i}^r)\|_{L^1}
\le C_T\left[q^{-\sigma-1/2}
                     +q^{-\sigma-3/2}r^{-\sigma}\right].       \tag{PFS5.2}
$$

For the first term of (PFS5.1), use the deterministic FSD generator bound
and $E|S_q(s)|\le C\sqrt{s/q}$; its time integral is at most
$C_Tq^{-1/2}B_\sigma(q,r)$.

Here are the clock estimates paying the second term rather than hiding it.
Condition only inside the free reference on its rate-$q$ clock over duration
$h$. Write $N_h$ for its count, $A_0$ for its first flight, and
$Q_h=q\sum_{j\ge1}\ell_j^2$ for the receiving-mark spatial variance.
Differentiating its clock density and Gaussian variance, then using the
same centered-difference estimate as FSD, gives

$$
|L_K\partial_qu_h^q|
\le C E_{\mathrm{clock}}\left[
 \left(\frac{|N_h-qh|}{q}+\frac1q\right)
 A_0^\sigma(r^2+Q_h)^{-\sigma/2}\right].              \tag{PFS5.3}
$$

For the mark-variance derivative, the factor is $Q_h/q$, while two additional
spatial derivatives cost $(r^2+Q_h)^{-1}$; their product is at most $1/q$.
The no-reset branch of (PFS5.3) integrates to
$Cq^{-2-\sigma}r^{-\sigma}$ (including the harmless $1/q$ term).

After a first reset at time $a<h$, write $u=h-a$, $N=N_u$, $z=qu$, and
$b=\sigma/2$. Its weight splits as
$|N_h-qh|\le|1-qa|+|N-z|$. Integrating the first-reset factor
$qe^{-qa}a^\sigma$ gives $Cq^{-\sigma}$; adding $|1-qa|/q$ gives
$Cq^{-\sigma-1}$. The branch $N=0$ contributes at most
$Cq^{-2-\sigma}r^{-\sigma}$ after integration in $u$.
On $N\ge1$, the variance bound
$Q_u^{\mathrm{fresh}}\ge qu^2/(N+1)$ and the Poisson estimates

$$
E[(N+1)^b|N-z|1_{N\ge1}]
\le\begin{cases}Cz,&0<z\le1,\\ Cz^{b+1/2},&z\ge1\end{cases}
$$

give, after division by $q$, the integrands
$Cq^{-b}u^{1-\sigma}$ for $u\le1/q$, and
$Cq^{-1/2}u^{(1-\sigma)/2}$ for $u\ge1/q$.
The small-count estimate follows from bounded Poisson moments at $z\le1$;
the large-count one follows from Cauchy--Schwarz and
$E(N+1)^{2b}\le Cz^{2b}$. Both integrals are finite for $\sigma<2$.
After the first-reset factor, the total is bounded by

$$
\int_0^T\sup_{x,v,K}|L_K\partial_qu_h^q|\,dh
\le C_T[q^{-\sigma-1/2}+q^{-2-\sigma}r^{-\sigma}].    \tag{PFS5.4}
$$

Together with the first score term this proves (PFS5.2), by bounded-payoff
duality. All estimates are for the actual FGR family and retain every
zero/one/multiple-future-reset branch.

At the critical trace scale $r=Lq^{-1-1/\sigma}$, the upper bound still
contains $C_TL^{-\sigma}q^{-1/2}$, whose integral in $q$ diverges.
The derivative in (PFS5.2) is taken at **fixed $r$**. Substituting this
scale only evaluates that bound; differentiating a diagonal $r=r_q$
would additionally produce $r'_q\partial_r$ and is not justified by it.
Consequently this calculation does not prove the unsmoothed information-length
criterion. It does identify the live score/coefficient covariance in
(PFS5.1) without differentiating a merely measurable kernel. Any claimed
additional cancellation must pay that term on the same evolved law.
