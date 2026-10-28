# The exact binary-risk derivative and a defect-localized reset-score bound

Date: 2026-10-28. Author: `/root/reset_trace`.
Status: auxiliary actual-law calculation, awaiting independent reconstruction.
This strengthens the crude full-score Cauchy bound but does not prove the
changing-reset-law trace criterion.

Use the FGR family $Q_q$ and its path score justified in
`reset_trace_projected_score.md` (PFS). Retain an initial binary tag $I$ with
fixed masses under every $Q_q$. Let $U$ be independent uniform time on one
fixed positive interval contained in $[0,T]$, and let $G$ be independent
standard Gaussian. Fix an observation radius $r>0$ throughout all parameter
derivatives. Write $Z_r=(U,X_U+rG)$ and

$$ R(q,r)=E_{Q_q}\operatorname{Var}(I\mid Z_r). $$

## SDL1. Exact conditional-score formula

Let $p_i=p_{q,i}^r$ be the unnormalized tagged density of $Z_r$, let
$p=p_0+p_1$, and set $\eta=p_1/p$. Gaussian convolution makes $p_i>0$
where needed. Define the branch scores

$$ s_i(z)=E_{Q_q}[S_q(U)\mid Z_r=z,I=i],\qquad
s(z)=(1-\eta(z))s_0(z)+\eta(z)s_1(z). $$

PFS's likelihood differentiation gives $\partial_qp_i=p_is_i$, so

$$ \partial_q\eta=\eta(1-\eta)(s_1-s_0).             \tag{SDL1.1} $$

Since $R=\int p_0p_1/p$, direct differentiation gives

$$
\partial_qR(q,r)
=\int p\eta(1-\eta)[\eta s_0+(1-\eta)s_1]
=E_{Q_q}\big[S_q(U)(I-\eta(Z_r))^2\big].             \tag{SDL1.2}
$$

The terms differentiating the posterior cancel by conditional-mean
optimality. One may justify this directly from PFS's $L^1$ differentiability
of the tagged densities: the partial derivatives of $ab/(a+b)$ lie in
$[0,1]$, and difference quotients are uniformly integrable.

An exact unblurred label $I=\chi(U,X_U)$ says that $I$ is redundant when
conditioning on $(U,X_U)$. It does **not** make the two noisy branch scores
$s_0,s_1$ equal, and does not set either term in (SDL1.2) to zero.

For a precise elementary falsification of that implication, take a parameter
$a\in(-1,1)$ and a spatial variable $Y$ with masses

$$ P_a(Y=-2)=(1+a)/4,\quad P_a(Y=0)=(1-a)/4,\quad
P_a(Y=1)=1/2. $$

Set $I=1_{Y=1}$, so all these equivalent laws have the same exact spatial
label and the same tag masses. After independent Gaussian observation of
variance $r^2$, the tag-one score is zero whereas the tag-zero score is

$$
\frac{\gamma_{r^2}(z+2)-\gamma_{r^2}(z)}
     {(1+a)\gamma_{r^2}(z+2)+(1-a)\gamma_{r^2}(z)},
$$

which is nonzero on an open set. This finite-measure example only refutes
the claimed logical consequence of exact label visibility; it is not an
actual kinetic law or a counterexample to the target.

## SDL2. The actual reset score has a law-independent exponential bound

On FGR's marked extension, a complete reset-data score is

$$ \widetilde S_q(t)=-t+\frac1q\sum_{S_j\le t}
 b(G_j),\qquad b(G)=1-\frac d2+\frac{|G|^2}{2},       \tag{SDL2.1} $$

where the reset count has rate $q$ and the standardized receiving marks
$G_j$ are independent standard Gaussians. Its conditional expectation given
the original path variables is exactly $S_q(t)$: conditional reset-mark
probabilities are $J_q/(K+J_q)$, as in FGR. No future coefficient is
conditioned to be independent of the marks.

The exponential counting identity is exact:

$$
\log E_{Q_q}e^{\theta\widetilde S_q(t)}
=qt\left[M_b(\theta/q)-1-\theta/q\right],
\qquad M_b(z)=e^{(1-d/2)z}(1-z)^{-d/2},\ z<1.
$$

Since $M_b(0)=M_b'(0)=1$ and its second derivative is bounded on
$[-1/2,1/2]$, for $|\theta|\le q/2$,

$$ \log E_{Q_q}e^{\theta S_q(U)}
\le C_dT\theta^2/q.                                 \tag{SDL2.2} $$

First condition on $U=t$ and use the displayed counting identity; Jensen
under the conditional projection from complete to original score proves
the same bound for $S_q(U)$. The reset process is independent of the initial
tag, so the bound also holds conditionally on either initial tag. It uses
neither a velocity moment nor any regularity of the original coefficient.

## SDL3. Localizing covariance to the actual binary defect

Put $e=(I-\eta(Z_r))^2\in[0,1]$ and $R=E_{Q_q}e$. For $0<R<1$, tilt the
current law by density $e/R$. The resulting probability has relative
entropy at most $\log(1/R)$, since $e\le1$.
The entropy variational inequality and (SDL2.2), applied to either sign
of the score, give for $0<\theta\le q/2$

$$
\frac{|E_{Q_q}S_q(U)e|}{R}
\le\frac{\log(1/R)}\theta+C_dT\theta/q.
$$

Choosing $\theta$ to be the smaller of its unconstrained optimizer and
$q/2$ gives the actual-law defect-localized estimate

$$
|\partial_qR(q,r)|
\le C_dR(q,r)\left[
 \sqrt{\frac{T\log(1/R(q,r))}{q}}
 +\frac{\log(1/R(q,r))}{q}\right].                  \tag{SDL3.1}
$$

The proof is also valid with the complete score throughout, since the loss
uses only original path variables, the tag, and independent observation
noise. It improves the direct Cauchy bound
$|\partial_qR|\le C\sqrt{TR/q}$ when $R$ is small.
At $R=0$, the score-loss expectation is zero; the displayed estimate is
interpreted by continuity. In the nontrivial Gaussian-observed tagged
setting $R>0$ for every fixed $r>0$.

## SDL4. What remains unpaid

This estimate genuinely localizes the parameter-score covariance to the
current label defect. It does not assert branch independence, and it does
not control the unsmoothed projected score in PFS3.
Writing $F(q)=\log(1/R(q,r))$, (SDL3.1) gives only

$$ |F'(q)|\le C_d\left[\sqrt{TF(q)/q}+F(q)/q\right]. $$

For the known base trace, the certified lower bound for $F$ is only
$\theta\log\log(1/r)-O(1)$; the true $F$ may be much larger.
The displayed inequality permits that certified size to be lost long
before $q$ reaches the inverse power of $r$ needed by FSD. Thus these
available bounds do not interchange the trace limits.
Every derivative above is at fixed $r$. Evaluating an upper bound at a
changing radius is not differentiation along that radius; the latter
would add the separate noise-scale derivative.

The next possible improvement must use more than the reset-count/mark
distribution. In particular it must control the conditional correlation
between the score and the same evolved label defect using the retained
stable transport dynamics. No such additional cancellation is claimed here.
