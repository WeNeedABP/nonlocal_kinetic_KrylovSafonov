# Spectral tracking with a penalty for deficient directions

13 December 2026. Auxiliary calculation for improving the dimension
dependence of the argument in research/2026-12-13-endpoint/proof/endpoint.tex
(blob 7653f4d78b71301fa61f129ef9e7995975aae11b, denoted E).
This note checks the matrix penalty suggested by the lead author, gives
a direct estimate for the unit inflation error, and explains the
geometry. For unit inflation use the preferred estimate and the separate
large-eigenvalue test. The optional rank calculations are independent.
This note does not establish the required local entropy estimate.

## Setting and clipping

Use the cell filtration of E with all grid shifts frozen. Write
$A_j=\widehat S(P_j)/\mu(P_j)$ and $A_{-1}=K I$. Only the following
facts are needed for the tracking estimates,
$$
 A_j\succeq\delta I,\qquad
 \mathbb E[A_{j+1}\mid\mathcal F_j]\preceq A_j,
 \qquad K\ge1,\qquad\delta=\exp(-4\Delta L N).
$$
These hold also for the first transition and for the non-absolutely-continuous
matrix measure. The constant $K$ has a uniform upper bound at the fixed
tuple. Put $U_0=KI$, choose $C>2$ and $0<c<1$, and let
$$
 H_j=U_j^{-1/2}A_j U_j^{-1/2},\qquad
 U_{j+1}=U_j^{1/2}\phi(H_j)U_j^{1/2},\qquad
 \phi(t)=\min(C,\max(C^{-1},t)).
$$
The update is Borel by continuous functional calculus and uses the
current matrix only after drawing the current grid. Directly,
$$
 C^{-1}U_j\preceq U_{j+1}\preceq C U_j,\qquad
 U_{j+1}^{\pm1}\preceq A_j^{\pm1}+C^{-1}U_j^{\pm1}.
$$
For the second assertion use $\phi(t)\le t+C^{-1}$ and
$\phi(t)^{-1}\le t^{-1}+C^{-1}$. In particular
$U_j\succeq (1-C^{-1})\delta I$. Also
$\operatorname{tr}U_j\le(1-C^{-1})^{-1}\max_{-1\le i< j}
\operatorname{tr} A_i$. Thus E's minimum velocity width changes by
at most a fixed factor, and the terminal determinant argument costs
at most $(1-C^{-1})^{-d}$ in addition to its previous bound. The
factor is independent of $N$.

## Preferred estimate for the unit inflation error

For unit inflation $J_j=\max(H_j,I)$ use the squared error
$R_j=\sum_i(1-\sqrt{\lambda_i(H_j)})_+^2$ and take $C\ge16$.
The following scalar potential controls all these errors at once,
$$
 P_j=\frac{\det(A_j+U_j)^{1/d}}{2\det(U_j)^{1/(2d)}}.
$$
In particular $\mathbb E P_0\le\sqrt K$ by arithmetic-geometric
means and the initial trace bound. Also $P_j\ge\det(A_j)^{1/(2d)}$
by $1+x\ge2\sqrt x$ applied to each eigenvalue of $H_j$.
Condition on level $j$. Normalize $A_{j+1}+U_{j+1}$ by
$A_j+U_{j+1}$ and apply the trace bound on the determinant root.
Using the exact update of $U_{j+1}$, we get
$$
 \frac{\mathbb E_jP_{j+1}}{P_j}
 \le\prod_{\lambda\ {\rm eig.}\ H_j}
 \left(\frac{\lambda+\phi(\lambda)}
 {(1+\lambda)\sqrt{\phi(\lambda)}}\right)^{1/d}.
$$
For $C^{-1}\le\lambda\le C$ the fraction is
$$
 \frac{2\sqrt\lambda}{1+\lambda}
 =1-\frac{(1-\sqrt\lambda)^2}{1+\lambda}
 \le\exp\big(-\tfrac12(1-\sqrt\lambda)_+^2\big).
$$
Outside that interval the fraction is at most $2/\sqrt C\le1/2$,
which gives the same bound. Accordingly,
$\mathbb E_jP_{j+1}\le P_j\exp(-R_j/(2d))$.
Iterate and use $P_N\ge\sqrt\delta$ to find
$$
 \Pr\left\{\sum_{j=0}^{N-1}R_j>6d\Delta L N\right\}
 \le\sqrt K e^{-\Delta L N}.
$$
This needs no rank counting or deficit threshold. The square-root
coupling estimate below then uses $2G_j+2R_j$ instead of $2G_j+2r_j$
because for $T=J_j^{-1/2}U_j^{-1/2}A_j^{1/2}$ its orthogonal-factor
distance satisfies $\|T-O\|_F^2=R_j$. One still needs the separate
upper-eigenvalue test below to keep geometric constants bounded.
For example, $C=D^{16}$, $c=D^{-16}$ give the required cap and
upper threshold with $v=1/(64D)$.

## Direction counts without discarding entire low-eigenvalue steps

Let $r_j$ count eigenvalues of $H_j$ below $c/C$. For
$T_j=\det(A_j+cU_j)^{1/d}$, we have
$$
 \mathbb E_j T_{j+1}
 \le \det(A_j+cU_{j+1})^{1/d}
 \le (1+c)(2/C)^{r_j/d} T_j .
$$
For the first inequality normalize $A_{j+1}+cU_{j+1}$ by
$A_j+cU_{j+1}$ and use the arithmetic mean of its eigenvalues.
For the second inequality the individual determinant ratios, in
$U_j$ coordinates, are
$$
 \frac{t+c\phi(t)}{t+c}\le
 \begin{cases}
 2/C & 0<t<c/C,\\
 1 & c/C\le t\le 1/C,\\
 1+c & t\ge1/C .
 \end{cases}
$$
Thus using $\mathbb ET_0\le(1+c)K$ and $T_N\ge\delta$ gives
$$
 \Pr\left\{\sum_{j=0}^{N-1}r_j>uN\right\}
 \le (1+c)^{N+1}K\exp(4\Delta L N-uN\log(C/2)/d).
$$
Taking $u=(5d\Delta L+2dc)/\log(C/2)$ suffices. This estimate counts
the total number of deficient directions rather than counting the
number of steps at which at least one direction is deficient.

Very large eigenvalues require a different argument. Put
$Y_j=1+c\operatorname{tr} H_j$. From the same clipping inequalities,
$$
 \mathbb E_jY_{j+1}\le 1+cd+C^{-1}(Y_j-1)
 \le(1+cd)(2/3)^{\mathbf1_{\{Y_j\ge2\}}}Y_j
$$
for $C\ge3$. For $Y_j\ge2$ the quotient of the middle expression by
$Y_j$ decreases, so it suffices to test $Y_j=2$. Iterate with
$\mathbb E Y_0\le1+cd$, $Y_N\ge1$. For every $v>0$,
$$
 \Pr\left\{\#\{0\le j<N:H_j\not\preceq c^{-1}I\}>vN\right\}
 \le(1+cd)^{N+1}(2/3)^{vN}.
$$
Choose $v=1/(64D)$ or smaller if desired, with $D=2d+1$. This bound
requires only $cd<v\log(3/2)$. The two estimates concern all levels
simultaneously and persist after averaging over grid shifts.

## Normalization at an admissible level

For $H_j\preceq c^{-1}I$ let $B_j=\max(H_j,(c/C)I)$ in spectral
calculus. Work in parent coordinates of E and normalize the velocity
and position simultaneously by $B_j^{-1/2}$. If
$M=A_j^{-1/2}A_{j+m}A_j^{-1/2}$, put
$$
 T=B_j^{-1/2}U_j^{-1/2}A_j^{1/2},\qquad
 TT^\top=B_j^{-1/2}H_j B_j^{-1/2}\preceq I.
$$
The normalized covariance on positive-mass descendants is $TMT^\top$.
The trace mass on null descendants is
$\operatorname{tr}(T(I-\mathbb E_jM)T^\top)\le
\operatorname{tr}(I-\mathbb E_jM)$, where the full positive measure
$\widehat S$ was used. As $I-TT^\top$ is positive with rank at most
$r_j$, the linear part of the error is still bounded by
$2\sqrt{G_j}$ times the weighted $L^2$ Frobenius Hessian norm and
the quadratic part by $G_j+r_j$ times the weighted sup norm.
Here $G_j$ is the energy in E §3 and the weighted Hessian in parent
coordinates is $B_j^{1/2}D_v^2\varphi B_j^{1/2}$. Only the trace of
$I-TT^\top$ is charged. For the artificial matrix correction use
$\delta\|A_j^{-1}\|\ll1$, which implies
$\delta B_j^{-1/2}U_j^{-1}B_j^{-1/2}\preceq
\delta\|A_j^{-1}\|TT^\top$.

For a squared diffusion coupling cost, a useful bound on positive-mass
descendants is
$$
 \mathbb E_j \|\sqrt{TMT^\top}-I\|_F^2
 \le 2\mathbb E_j\|\sqrt M-I\|_F^2+2r_j .
$$
Indeed if $O=(TT^\top)^{-1/2}T$ then $O$ is orthogonal. We have
$\|T\sqrt M-O\|_F\le\|\sqrt M-I\|_F+\sqrt{r_j}$, since
$\|T-O\|_F^2=\sum_i(1-\sigma_i(T))^2\le r_j$. For a square matrix
$F$ with singular values $\sigma_i(F)$, the minimum of
$\|F-Q\|_F^2$ over orthogonal $Q$ is $\sum_i(1-\sigma_i(F))^2$.
Use a singular value decomposition and bound each diagonal entry of
an orthogonal matrix by one. Applying this to $F=T\sqrt M$ proves
the claim. One may also couple directly using the factors $T\sqrt M$
and $O$.

## Example constants for the geometry

Choose $b=D^{4096}$, $L=\log b$, $C=D^{48}$, $c=D^{-64}$,
$\tau=D^{-400}$, $\kappa=D^{-12}$. Then $cd<v\log(3/2)$ for
$v=1/(64D)$ and even $v=1/(1024D)$. The cost per level in the rank
estimate is at most
$$
 \frac{5d\Delta L+2dD^{-64}}{47\log D}.
$$
The averaged energy estimate (E §3) is unchanged. A loss of at most
$K_0 L^k(G_j+r_j)$ in logarithmic cell mass per parent therefore
contributes at most
$$
 K_0 L^{k-1}\left(12md\Delta L+
 \frac{5d\Delta L+2dD^{-64}}{47\log D}\right)
$$
in units of $\log b$ after averaging. This is the conditional step.
If $k$ or $K_0$ is very large, change $c$ or use the error-free
rank variant below.

An ancestral contraction factor is now $\sqrt{C/b}=D^{-2024}$ in the
Euclidean velocity metric. The per-step sup norm bound for the inverse
coordinate map is $4D C^{1/2}b^{3/2}$, using the two-sided step
inequality. For a grandchild this gives $16D^2 C b^3$, so enlargement
by $2b^{-4}$ still changes total volume of individual grandchildren
by at most a factor two. The free covariance eigenvalues in
parent coordinates obey $D^{-112}I\preceq B_j\preceq D^{64}I$.
The $L^1$ variation sum for the time-averaged free law in E §6
is at most $100D^{58}\tau^{-3/2}$ by the same calculation with
$\|B_j^{-1/2}\|\le D^{56}$. The cube mean error is then at most
$400D^{60-2024}\tau^{-3/2}\le D^{-100}$. The cutoff cross term
costs at most $20\sqrt d D^{16+32}\sqrt\tau$ by the covariance-weighted
Gaussian gradient. The term from the cutoff generator costs at most
$10 D^{34+64}\tau$.

In mass telescoping, omitting at most $6vN$ bad transitions costs
at most $C^{6dvN}$ for the volume determinants, contributing
$6dv\log(C)/L\le 3\cdot48/(64\cdot4096)<0.001$ to the scale loss.
Here $v=1/(64D)$, so all geometry losses of E remain small. In the
minimum velocity margin argument one may use
$a_N=b^{-N}\sqrt{(1-1/C)h_N\delta}$, which does not change the
exponential decay power.

## Optional variant with no additive $dc$ in the rank budget

Here take $a=\tfrac12\log C\ge2$. Define for positive definite
$P,Q$ and real $s\ge0$
$$
 J_s(P,Q)=\sum_{i=1}^d(\log\lambda_i(Q^{-1/2}P Q^{-1/2})-s)_+ .
$$
For any $P,Q,R$, $J_{s+t}(P,R)\le J_s(P,Q)+J_t(Q,R)$.
Indeed multiplying $R^{-1/2}Q^{1/2}$ by $Q^{-1/2}P^{1/2}$ and
taking the operator norm of the $k$th exterior power proves
subadditivity of the top $k$ summed logarithmic singular values.
Double them for the eigenvalue ratios, subtract $k(s+t)$ and
maximize over $0\le k\le d$.

Let $W_j=J_a(A_j,A_{j+1})$ and $Z_j=J_a(U_j,A_j)$. Then
$$
 Z_{j+1}\le J_0(U_{j+1},A_j)+W_j
 \le Z_j-a\,r_j+W_j .
$$
The last comparison follows by simultaneous diagonalization in
$U_j$ coordinates, where the positive log ratios after clipping are
$(\log(1/\lambda_i(H_j))-2a)_+$. Every deficient direction from
$r_j$ has $\log(1/\lambda_i(H_j))>2a$. Also $Z_0=W_{-1}$,
so $a\sum r_j\le\sum_{j=-1}^{N-1}W_j$.

For $M=A_j^{-1/2}A_{j+1}A_j^{-1/2}$, use weights
$\alpha=1/(2d)$ on its eigenvalues and $1/2$ on one. Transfer
all weights on eigenvalues $\lambda_i<e^{-a}$ to the entry one.
For $k$ transferred indices the relative entropy cost is
$(1/2+k\alpha)\log(1+2k\alpha)\le2k\alpha\le ak\alpha$.
Weighted arithmetic-geometric means now gives
$$
 (\det M)^\alpha e^{\alpha W_j}
 \le \frac12+\frac{\operatorname{tr}M}{2d}.
$$
Indeed the changed geometric product is the old one times
$\exp(\alpha W_j+\alpha ak)$, and its cost above the original
arithmetic mean is at most $\exp(\alpha ak)$. Removing zero weights
only decreases the sum used in that arithmetic mean. Iterate
conditionally and telescope the determinants to find
$$
 \Pr\{\sum r_j> 6d\Delta L N/a\}\le\sqrt K e^{-\Delta L N}.
$$
This uses only the original floor and works also for $c=1$ in the
low-eigenvalue test, independently of the large-eigenvalue threshold.

## Unit inflation and an even shorter interlacing argument

For the local entropy envelope with $J_j=\max(I,H_j)$ one needs
$R_j=\sum_i(1-\sqrt{\lambda_i(H_j)})_+^2$, rather than the rank
of the entire subunit spectrum. In this paragraph let
$r_j^*=\#\{i:\lambda_i(H_j)<1/C\}$. Use the variant above with
$c=1$ **only for this rank count**, while keeping $c$ as small as
needed for the large-eigenvalue test. There is a direct inequality
$$
 R_j\le r^*_{j-1}+Z_j,\qquad
 Z_j=\sum_i\left(1-\sqrt{\lambda_i(A_{j-1}^{-1/2} A_j
 A_{j-1}^{-1/2})}\right)_+^2 .
$$
Take $r_{-1}^*=0$, so $R_0=Z_0$. For $j\ge1$ put
$X=U_j^{-1/2}A_{j-1}^{1/2}$, $Y=A_{j-1}^{-1/2}A_j^{1/2}$.
Then $(XY)(XY)^\top=H_j$ and the eigenvalues of $X^\top X$ are
$\lambda_i(H_{j-1})/\phi(\lambda_i(H_{j-1}))$.
The positive part $(I-X^\top X)_+$ has rank $r_{j-1}^*$. Since
$$
 Y^\top X^\top X Y\succeq Y^\top Y-Y^\top(I-X^\top X)_+Y ,
$$
the $(i+r_{j-1}^*)$th eigenvalue on the left, in ascending order,
is at least the $i$th eigenvalue of $Y^\top Y$ for
$1\le i\le d-r_{j-1}^*$. This follows by restricting to the intersection
of the kernel of the rank correction with the spectral subspace at
and above the $i$th eigenvalue of $Y^\top Y$ and using the minimum
Rayleigh quotient there. Applying the decreasing function
$(1-\sqrt{\lambda})_+^2\le1$ proves the bound.

Now $0\le Z_j\le d$ and $\mathbb E_{j-1}Z_j\le G_{j-1}^{(1)}$,
the energy of E §3 with lag one. Include the initial step or bound
$Z_0$ by $d$. For each remaining step
$\mathbb E_{j-1}e^{Z_j/d}\le
\exp((e-1)G_{j-1}^{(1)}/d)$ by convexity. Hence, off a set of probability
at most $e^{-\Delta LN}$,
$$
 \sum_{j=1}^N Z_j\le(e-1)\sum_{j=0}^{N-1}G_j^{(1)}+d\Delta LN .
$$
Together with (E §3, lag one), the rank estimate and absorption of
$d$ for $N$ sufficiently large, this gives
$$
 \sum_{j=0}^{N-1} R_j\le(24+12/\log C)d\Delta LN
$$
outside exponentially negligible events. The use of $J_j$ gives a
coupling cost at most $2G_j+2R_j$ in place of $2G_j+2r_j$, by the
same orthogonal-factor estimate above with
$\|T-O\|_F^2=R_j$. Here $G_j$ again denotes the original lag $m$.
This estimate uses the square-root coupling, not the linear trace
of $I-TT^\top$, which need not be bounded by $R_j$.
