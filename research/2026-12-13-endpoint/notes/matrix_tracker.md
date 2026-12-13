# Predictable positive-definite matrices on an adaptive partition

Let $d\ge 1$, let $N\ge1$ be an integer, and let $(\mathcal F_j)_{j=-1}^N$ be a filtration with $\mathcal F_{-1}$ trivial. All logarithms are natural. Write $A\preceq B$ for the Loewner order and
\[
 D(A,B)=\|\log(A^{-1/2}BA^{-1/2})\|_{\rm op}
 =\min\{r\ge0:e^{-r} A\preceq B\preceq e^r A\}
\]
for the Thompson metric of positive-definite real symmetric $d$-by-$d$ matrices. The order description proves symmetry, the triangle inequality and invariance under simultaneous invertible congruence.

Assume $0<\delta\le1\le K<\infty$, $A_{-1}=K I$, and $(A_j)$ is an adapted integrable positive-definite matrix process with
\[
 A_j\succeq\delta I,\qquad
 {\mathbb E}[A_{j+1}\mid\mathcal F_j]\preceq A_j .
\]
No deterministic upper bound is required after the initial index. The conclusions below hold uniformly over such processes, including ones whose partitions depend on the predictors constructed in the proof.

**Lemma.** Fix a positive integer $m$, two numbers $0<\eta,\gamma<1$, and $d$. There are $\kappa,c,C>0$ depending just on these four parameters with the following property. If $\log(1/\delta)\le \kappa N$, there are predictable matrices $U_j$ ($0\le j\le N$, each measurable at $j-1$) satisfying
\[
 U_0=K I,\qquad U_j\succeq\delta I,\qquad
 e^{-1}U_j\preceq U_{j+1}\preceq e U_j.
\]
Except on an event of probability at most $C(1+\sqrt K)e^{-cN}$, at most $\gamma N$ indices $0\le j\le N-m$ fail one or both of the conditions
\[
 D(U_j,A_j)\le\eta,\qquad
 {\mathbb E}\left[
     \min\left(1,\max_{1\le i\le m} D(A_j,A_{j+i})\right)
         \,\middle|\,\mathcal F_j\right]\le\eta .                 \tag{1}
\]
The same bound on the number of failures includes failures of the first condition alone for $N-m<j\le N$. In particular, the fraction of bad indices can be made as small as desired by taking the coefficient of $N$ in $\log(1/\delta)$ small enough, irrespective of the initial contrast $K$.

## Proof

### 1. Total variation in logarithmic distance

Set $\alpha=1/(2d)$ and $C_d=2d+2$. For every positive-definite $M$ and $0<t<\alpha$,
\[
 (\det M)^\alpha \exp(t D(I,M))
 \le e^{C_d t^2}\left(\frac12+\frac{\operatorname{tr} M}{2d}\right).              \tag{2}
\]
Indeed, let $\lambda_1,\dots,\lambda_d$ be the eigenvalues, put $\lambda_0=1$, $b_0=1/2$ and $b_i=\alpha$ for $i\ge1$. Choose $i\ge1$ and a sign $\varepsilon$ with $\varepsilon\log\lambda_i=D(I,M)$. Modify the weights by $a_i=b_i+\varepsilon t$, $a_0=b_0-\varepsilon t$ and $a_k=b_k$ otherwise. These are positive probability weights. The left side of (2) equals $\prod_k\lambda_k^{a_k}$. Applying weighted arithmetic-geometric means to $b_k\lambda_k/a_k$ bounds this by
\[
 \left(\sum_k b_k\lambda_k\right)
 \exp\left(\sum_k a_k\log(a_k/b_k)\right).
\]
The exponential's argument is at most $\sum_k(a_k-b_k)^2/b_k=C_dt^2$, by $\log x\le x-1$.

Apply (2) conditionally to $M=A_j^{-1/2}A_{j+1}A_j^{-1/2}$, for which the conditional expected trace is at most $d$. Multiplying the successive inequalities by the past factors and taking expectations gives, with $V=\sum_{j=-1}^{N-1}D(A_j,A_{j+1})$,
\[
 {\mathbb E}\left[e^{t V}
       \left(\frac{\det A_N}{\det A_{-1}}\right)^\alpha\right]
 \le \exp(C_d t^2(N+1)).
\]
Only the determinants must telescope. Noncommuting matrices pose no problem. Hence for every $u>0$,
\[
 {\mathbb P}(V>uN)
 \le \sqrt{K/\delta}\exp\big(C_dt^2(N+1)-tuN\big).                  \tag{3}
\]

### 2. Predictable update with bounded change

Given $U_j$ and $A_j$, put $D_j=D(U_j,A_j)$ and $\theta_j=\min(1,1/D_j)$, using $\theta_j=1$ at zero. Define
\[
 U_{j+1}=U_j^{1/2}(U_j^{-1/2}A_j U_j^{-1/2})^{\theta_j}U_j^{1/2}.
\]
By congruence and spectral calculus, $D(U_j,U_{j+1})=\min(1,D_j)$ and $D(U_{j+1},A_j)=(D_j-1)_+$. To see the lower bound on $U_{j+1}$, the scalar weighted harmonic-geometric mean inequality applied to each eigenvalue gives
\[
 U_{j+1}\succeq[(1-\theta_j)U_j^{-1}+\theta_j A_j^{-1}]^{-1}\succeq\delta I.
\]
The triangle inequality gives
$D_{j+1}\le D_j-\min(1,D_j)+D(A_j,A_{j+1})$.
Telescoping and including the last term yields
\[
 \sum_{j=0}^N\min(1,D_j)\le D_0+\sum_{j=0}^{N-1}D(A_j,A_{j+1})=V.
\]
Thus the first condition fails at no more than $V/\eta$ indices.

### 3. Conditional probabilities of poor descendants

Let $Y_j$ denote the variable inside the conditional expectation in (1), and $Z_j=\mathbb E[Y_j\mid\mathcal F_j]$. The triangle inequality gives $\sum_{j=0}^{N-m}Y_j\le m V$. Put $a=1-e^{-1}$. Since $0\le Y_j\le1$, convexity gives
\[
 {\mathbb E}[e^{-Y_j}\mid\mathcal F_j]\le1-a Z_j\le e^{-a Z_j}.
\]
For each residue class modulo $m$, $Y_j$ is measurable by the next index of this class. Iterating along that class shows
$\mathbb E\exp(\sum_{j\ \mathrm{in\ class}}(aZ_j-Y_j))\le1$.
A union bound yields
\[
 {\mathbb P}\Big\{a\sum_j Z_j>\sum_jY_j+m uN\Big\}\le m e^{-uN}.
\]
Outside this exceptional event and that of (3), the total number of failures of either condition is bounded by
$uN(1+2m/a)/\eta$.
Choose
\[
 u=\gamma\eta/(1+2m/a),\qquad
 t=\min\{\alpha/2,u/(4C_d)\},\qquad
 \kappa=tu/2 .
\]
When $\log(1/\delta)\le\kappa N$, (3) is at most $\sqrt K e^{-tuN/4}$ since $N+1\le2N$. This proves the lemma.

## Adaptive cells and matrix-valued measures

Let $\mu$ be a probability measure and $S$ a positive-semidefinite matrix-valued measure of finite trace. On any nested countable measurable partitions, for the cell $P_j$ containing the sampled point use
\[
 A_j=\frac{S(P_j)}{\mu(P_j)}+\delta I,\qquad
 K=1+\operatorname{tr} S(\mathrm{whole\ space}).
\]
Ignore cells of zero $\mu$-mass when defining $A_j$. The sum of the matrices $S(D)$ over positive-mass children $D$ is at most $S(P_j)$, so the supermartingale hypothesis holds even if $S$ charges null cells. At the root the same computation proves $\mathbb E A_0\preceq K I$. The partition at depth $j$ may be generated using $U_j$, since that predictor depends only on the ancestral cells. For independently randomized grids one may freeze the whole grid design, apply the lemma with the filtration of cells under $\mu$, and average the conclusions afterwards. This convention ensures the conditional expectation in (1) describes the actual descendants in the realized partition.

For clarity, on a cell satisfying (1) write $\widehat S=S+\delta I\mu$ and $B=U_j$. For every descendant $D$ at depth $j+m$ put
\[
 p_D=\frac{\mu(D)}{\mu(P_j)},\qquad
 M_D=\frac{B^{-1/2}\widehat S(D)B^{-1/2}}{\mu(P_j)}.
\]
Then
\[
 \sum_D\|M_D-p_D I\|_{\rm tr}
 \le d\big(e^\eta-1+4\eta\big),                                \tag{4}
\]
where $\|\cdot\|_{\rm tr}$ denotes the sum of absolute eigenvalues. Indeed $\sum_D M_D\preceq e^\eta I$ by (1). For $p_D>0$ the eigenvalues of $M_D/p_D$ are at least $\exp(-\eta-D(A_j,A_D))$. Thus
\[
 \sum_D\operatorname{tr}\big[(p_D I-M_D)_+\big]
 \le d\sum_{p_D>0}p_D(\eta+\min(1,D(A_j,A_D)))\le 2d\eta .
\]
Null cells have zero negative part, and the trace norm equals the signed trace plus twice the trace of the negative part, proving (4). In particular small conditional variation controls the full matrix measure, including its possible singular part, after testing at the descendant scale.

More explicitly, represent $P_j$ in any coordinate chart in which all its depth-$m$ descendants have diameter at most $\varepsilon$. For a bounded Lipschitz matrix test $F$, with bounds measured in operator norm, freezing $F$ once per descendant and using (4) shows
\[
 \frac{1}{\mu(P_j)}
 \left|\int_{P_j} F:(B^{-1/2}\,d\widehat S\, B^{-1/2}-I\,d\mu)\right|
 \le d(e^\eta-1+4\eta)\|F\|_\infty+
       d(e^\eta+1)\varepsilon\,\mathrm{Lip}(F).
\]
To replace $\widehat S$ here by $S$ one must pay the extra term $\delta\operatorname{tr}(B^{-1})\|F\|_\infty$. The matrix lemma does not control that term alone. A separate lower bound for the actual jump flux on typical cells is needed.
