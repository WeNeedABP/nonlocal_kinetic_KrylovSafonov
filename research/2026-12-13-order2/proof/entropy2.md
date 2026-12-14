# Four-level entropy comparison and the all-ratios interval

13 December 2026. This is a refinement of the proof in
`research/2026-12-13-entropy/proof/entropy.tex` (E),
Git blob `fa03b0f9115f0c6a63604576085725bd1b5ca2c6`.
Use the definitions, solution convention, kinetic process test, and
original statement in E §1. The projection and positivity results
cited in E §8 are used with the same assumptions.

**Theorem.** Write $D=2d+1$ and $n=\max(32,D)$. Every finite ellipticity
ratio works if
$$
                       d(1-s)\log n\le 1/4000 .
$$
Here $\log$ is natural. The exponent and constant of the original
Euclidean interior estimate may depend on the full tuple.
This improves the sufficient constant. It still has a logarithmic
dimension loss.

The main changes are a sharper matrix affinity estimate, a smaller
penalty in the Gaussian infimum, an anisotropic reward and regularization,
and a covariance enlargement at the terminal comparison. The shorter lag
is important because the determinant loss adds once per residue class.

## 1. Parameters and matrix cost

Take $\sigma=2s$, $\Delta=2-\sigma$, $p=1+\sigma$ and retain the
occupation $\mu$, matrix measure $S$, remainder $B$ and all identities
of E §2 through its lower bound. Use
$$
 b=n^{48},\quad L=\log b,\quad C_0=n^4,\quad c=n^{-6},
 \quad\kappa=n^{-6},\quad \epsilon=\frac{1}{256D},\quad m=4 .
$$
In particular $d\Delta L\le0.024$. The terminal partition index is $N$,
which tends to infinity at each fixed tuple. As in E, negligible
probabilities are bounded by $C\exp(-aN)$ with $a>0$, uniformly in
the rule and starting distribution.

Use E §3 with exactly its update, matrix normalizations, $G_j$ and
$W_j$. In each conditional expectation write
$$
 H=H_j+cI,\quad T=H^{-1/2}U_j^{-1/2},\quad
 M=TA_{j+4}T^\top,\quad P=cTU_{j+4}T^\top .
$$
Thus $H_j=U_j^{-1/2}A_jU_j^{-1/2}$, $A_j=S(P_j)/\mu(P_j)$ at positive
cells and $W_j=\det(A_j+cU_j)^{1/(2d)}$. The count of failures of
$\operatorname{tr}H_j\le C_0$ in E §3 still holds since
$d/C_0<\epsilon/4$ and the same one-step estimate applies.

Here is a sharpened energy estimate. The deficit from missing mass gives
$$
 G_j=\mathbb E_j\|\sqrt M-I\|_F^2+\operatorname{tr}(I-\mathbb E_j M)
    =2d-2\mathbb E_j\operatorname{tr}\sqrt M .
$$
By the upper prediction bound in E §3 iterated four times,
$$
 \mathbb E_j\operatorname{tr}P
 \le d\big(c/(1-C_0^{-1})+C_0^{-4}\big)
 \le (1.001)^2d\,n^{-6}.
$$
Indeed $TA_jT^\top\preceq I$ and $cTU_jT^\top\preceq I$. By the
arithmetic-geometric mean inequality and the triangle inequality
for the sum of singular values,
$$
 \frac{W_{j+4}}{W_j}=\det(M+P)^{1/(2d)}
 \le\frac{\operatorname{tr}\sqrt{M+P}}d
 \le\frac{\operatorname{tr}\sqrt M+\operatorname{tr}\sqrt P}d .
$$
For the latter inequality use the rectangular concatenation
$[\sqrt M,\sqrt P]$, split into its two zero-padded blocks. Its
sum of singular values is the supremum of the matrix pairing over
rectangular matrices of operator norm at most one by singular value
decomposition. Thus conditional Cauchy-Schwarz gives
$$
 \mathbb E_j (W_{j+4}/W_j)\le
             \exp(1.001 n^{-3}-G_j/(2d)).
$$
If all $W_j\ge b^{-0.28\Delta N}$, then except on a negligible event
$$
           \sum_{j=0}^{N-4}G_j
         \le 8d(0.30\Delta L+1.01n^{-3})N\le0.062N . \tag{1}
$$
In fact on each residue class mod four, multiply by the inverse
exponential and telescope. Initial expectations are bounded as in E.
A class sum exceeding $2d(0.30\Delta L+1.01n^{-3})N$ on the indicated
event has probability at most $C\exp(-0.02\Delta LN)$. Take the union
and use $d\le n/2$, $n\ge32$.

## 2. Geometry

Use the partition and chart of E §4 unchanged with
$\alpha=\sqrt{C_0/b}=n^{-22}$. The shrinkage estimate and the
interiority and common margin arguments there apply, since
$40D^2\kappa<\epsilon/2$ and $4D\alpha<\kappa/20$. In the lower
bound take $a_N=b^{-0.55N}$ as before. In all ancestral charts the
velocity displacement is bounded by
$$
             a_N b^{N/2} C_0^{N/2}=b^{-N/120}<b^{-\epsilon N}.
$$
This yields simultaneously $A_j\succeq c_{d,s,\lambda}b^{-0.55\Delta N}I$
outside a negligible event in the joint experiment. Hence
$W_j\ge b^{-0.28\Delta N}$ and $U_j\succeq b^{-\Delta N}I$ for
large enough $N$ by the inverse update in E. We will use (1).

In the parent chart, for a descendant tile $k$ steps down the velocity
block has operator norm at most $n^{-22k}$, the position block at most
$n^{-70k}$, and the shear column has norm at most $\sqrt d\,n^{-48k}$.
The inverse velocity and position blocks have operator norms at most
$n^{26k},n^{74k}$ respectively. These follow from the two clipping
bounds and the formula for the chart in E.

## 3. A shorter logarithmic comparison

Use E §5 with the same Gramian $\Sigma_l$, precision $R_l$ and
$w_l=\log P_l^H e^F$. Use instead the envelope
$$
 f_l(t,\xi)=\min_y\{w_l(t,y)+(3/5)(\xi-y)^\top R_l(\xi-y)\}.
$$
It is smooth for smooth compact rewards $0\le F\le M_0=2DL\le n^3$.
Indeed $D^2_y w_l\succeq -R_l$, so the objective has Hessian at
least $R_l/5$. For any positive semidefinite $M$,
$$
 (\partial_l-\mathcal L_{H^{1/2} M H^{1/2}})f_l
                \ge-\frac{12}{5l}\|\sqrt M-I\|_F^2 .
 \tag{2}
$$
At the minimizer the gradient is $q=(6/5)R_l(\xi-y)$.
In E's differentiated formula the remaining gradient term has
coefficient $1-1/(2\cdot3/5)=1/6$, and the competitor comparison
costs $(3/5)4/l$. This proves (2), with $\mathcal L_A$ denoting
transport plus $A:D_v^2$. Moreover
$$
 -6R_l\preceq D^2_\xi f_l\preceq(6/5)R_l,\qquad
 |\sqrt H\nabla_v f_l|\le\sqrt{8M_0/l},\qquad
 |\sqrt H\nabla_x f_l|\le\sqrt{24M_0/l^3}.
$$
Indeed the lower Hessian bound follows by eliminating the $y$ block,
$(6/5)R_l-(6/5)^2R_l(D_y^2 w_l+(6/5)R_l)^{-1}R_l\succeq-6R_l$.
For the gradient bounds, $q^\top R_l^{-1}q\le(12/5)M_0$ and the
position and velocity blocks of $R_l$ are $6H^{-1}/l^3$ and
$2H^{-1}/l$.

Set
$$
 \tau=n^{-26},\quad l_0=n^{-126},\quad
 \Psi_u=\int_{l_0}^u f_l\,dl,\qquad \tau\le u\le2\tau .
$$
Convolve additively in the starting coordinates with a smooth product
probability $\zeta$ of radii $n^{-168}$ in time and position and
$n^{-69}$ in velocity, to obtain $\psi_u=\Psi_u*\zeta$. In each
coordinate use E's construction, with the appropriate radius so the
first derivative has $L^1$ norm at most five divided by that radius.
On admissible parents $n^{-6}I\preceq H\preceq2n^4 I$. We have
$$
 0\le\psi_u\le2\tau M_0,\quad
 |\sqrt H\nabla_v\psi_u|\le8\sqrt{\tau M_0},\quad
 D_v^2\psi_u\preceq5.1 L H^{-1},\quad
 \|D_v^2\Psi_u\|_{\rm op}\le n^9 .
$$
Here $(12/5)\log(u/l_0)\le 5.1L$ and
$12n^6\log(u/l_0)\le n^9$. Also
$\|\nabla_x\Psi_u\|_\infty\le 10n^3\sqrt{M_0} n^{63}$.
Thus the commutator of convolution with the transport costs at most
$\sqrt d\, n^{-69}10n^3\sqrt{M_0}n^{63}\le10/n<1$.
After integration and convolution, (2) gives
$$
 f_{l_0}*\zeta\le w_u*\zeta-\mathcal L_{H^{1/2} M H^{1/2}}\psi_u
                  +5.1L\|\sqrt M-I\|_F^2+1 .             \tag{3}
$$

## 4. Recovering all rewards

Use admissible parents, $\pi,\mathcal S,\Omega$, full children $C$,
full grandchildren $Q$, volumes $V_i$ and rewards $Z_j$ exactly as
in E §6. In particular the scaled weak identity costs at most
$b^{-30}$ times the sup norm of the test. We prove
$$
                       \mathbb E_j Z_j\le 6+5.1 L G_j .      \tag{4}
$$
On inadmissible parents $Z_j=0$.

In an admissible parent form the maximum of the positive values $Z_j(Q)$
extended to all points whose difference $(\delta t,\delta x,\delta v)$
from some $(t,x,v)\in Q$ satisfies
$$
 |\delta t|\le n^{-110},\qquad
 |\delta v|_\infty\le n^{-56},\qquad
 |\delta x-\delta t\,v|_\infty\le n^{-166}.
$$
Use zero outside the union. Smooth by an ordinary smooth product
probability of radius $n^{-180}$ to form $F$. There are only finitely
many such grandchildren in this parent by the bounds on their volumes.
As in E the values are bounded by $M_0$. The smoothed function still
dominates the corresponding reward on half the stated radii, and is
bounded above by the maximum with twice the stated radii. In the
grandchild chart the change of coordinates in time is at most
$2n^{96-110}$, in velocity is at most $2\sqrt d\,n^{52-56}$, and in
position is at most
$$
 n^{148}\big(2\sqrt d\,n^{-166}+2 n^{-110}\sqrt d\,n^{-44}\big).
$$
For the last bound use $|v-v_{j+2}|\le \sqrt d\,n^{-44}$ in parent
velocity coordinates, with $v_{j+2}$ the grandchild's center velocity.
All changes are below $n^{-3}$. Thus the volume factor of enlargement
is at most $(1+2n^{-3})^D\le2$. By shrinkage these enlarged
grandchildren remain in their children and at distance greater than
$3\kappa/4$ from $\Omega^c$. As in E, with volume in parent coordinates,
$$
                 \int_C(e^F-1)\le2|C| .                    \tag{5}
$$

At any point of $Q$ the convolved $f_{l_0}*\zeta$ is at least
$Z_j(Q)-1$. To check this at $z=(t,x,v)\in Q$ perturb the starting
coordinates within the support of $\zeta$, writing them as $(t',\xi')$.
At the minimizing $y$ in the definition of $f_{l_0}$, the whitened norm
$|\Sigma_{l_0}^{-1/2} E_{l_0}(y-\xi')|$ is at most $\sqrt{5M_0/3}$
by the penalty. By Jensen $w_{l_0}(t',y)\ge P_{l_0}^H F(t',y)$.
The Gaussian displacement in this expectation has whitened norm
$\le n^3$ outside probability $2d/n^6\le n^{-5}$. On that event
of high probability the combined whitened bound is $2n^3$. The
displacements from $z$ at the terminal point obey
$$
 \begin{aligned}
 |\delta t|&\le n^{-168}+l_0,\\
 |\delta v|_\infty&\le n^{-69}+4n^5\sqrt{l_0},\\
 |\delta x-\delta t\,v|_\infty
     &\le 2n^{-168}+l_0 n^{-69}+4n^5 l_0^{3/2},
 \end{aligned}
$$
using the two diagonal covariance blocks and $|v|_\infty\le1/2$.
These are below half the enlargement radii. The exceptional loss
is at most $n^{-5}M_0<1$, proving the lower bound.

### Terminal average with enlarged covariance

Uniformly for starts in $[-1,1]^D$,
$$
       \tau^{-1}\int_\tau^{2\tau}w_u\,du\le\log 11.            \tag{6}
$$
For this estimate denote by $g_l^H$ the centered Gaussian density of
covariance $\Sigma_l$ and set $\widetilde H=(1+1/D)H$. In a child
take two points with durations $l,l'$ from the same start, the first
in $[\tau,2\tau]$. Thus $|l-l'|\le n^{-48}$ and both lie in
$[\tau/2,3\tau]$. Write $\xi,\xi'$ for the phase displacements from
the corresponding free flights. Then
$$
             g_l^H(\xi)\le 2 g_{l'}^{\widetilde H}(\xi').       \tag{7}
$$
In fact the change in the velocity displacement is at most
$\sqrt d\, n^{-22}$ and in position is at most $3\sqrt d\, n^{-48}$.
Using the inverse covariance from E §6 with $l'\ge n^{-26}/2$ gives
$$
 \big|\Sigma_{l'}^{-1/2}(\xi'-\xi)\big|
 \le n^3\left(\sqrt6(l')^{-3/2}3\sqrt d\,n^{-48}
               +\sqrt2(l')^{-1/2}\sqrt d\,n^{-22}\right)
 \le 50 n^{-11/2}.
$$
Here $\Sigma$ uses $H$. Also $0\preceq\Sigma_a'\preceq(4/a)\Sigma_a$
by $\Sigma'_a=2E_a JH J^\top E_a^\top$ and
$J^\top R_a J=2H^{-1}/a$. Hence
$\Sigma_{l'}^{-1}\preceq e^{8n^{-22}}\Sigma_l^{-1}$.
The squared norm of $\xi'$ in this new inverse covariance is at most
$$
 (1+1/(4D)) e^{8n^{-22}}\xi^\top\Sigma_l^{-1}\xi
                +(1+4D)\,2500 n^{-11}.
$$
The first coefficient is below $1+1/D$ and the additive term below
$1/100$. The ratio of normalizing constants when comparing the
densities in (7) is $(l'/l)^{2d}(1+1/D)^d\le e^{2dn^{-22}+1/2}$.
This proves (7).

Average $P_u^H(e^F-1)$ for $u\in[\tau,2\tau]$. On any contributing
child the entire duration range lies in the extended slab. By (7)
and (5), the integral on that child is at most four times the mass
of the enlarged Gaussian on that child with time weight $1/\tau$.
The children are disjoint. Thus the average is bounded by
$4(3-1/2)=10$, which proves (6) by Jensen. We can use (6) also after
convolution in the starting variables by $\zeta$ on the parent chart.

### Returning to the weak identity

Use E §6's cutoff $\chi$, equal to one on the enlarged grandchildren.
Here $\|\nabla_v\chi\|\le n^8$, $\|\mathcal T\chi\|_\infty\le n^9$,
$\|D_v^2\chi\|_{\rm op}\le n^{16}$ by the derivative bounds
$(40/\kappa)^k$ per coordinate through order two. We need the
oscillation of $\chi D_v^2\psi_u$ on a level $j+4$ descendant.
By smoothing the Hessian of $\Psi_u$, derivatives of this product
in each time or position variable have operator norm at most
$6n^{177}$, and those in each velocity variable have norm at most
$6n^{78}$. On a descendant, the changes in time, position and
velocity are at most $n^{-192},2\sqrt d\,n^{-192},\sqrt d\,n^{-88}$
respectively by the block estimates. The oscillation times the
total trace of $\mathcal S$ is therefore at most
$$
 6n^4\left(n^{177}(1+2d)n^{-192}
                      +n^{78}d n^{-88}\right)<1/4 .
$$

Apply (3) to positive-mass descendants, multiply by $\chi$ and
integrate. As in E §6, use the identity
$H^{1/2} M H^{1/2}=\mathcal S(Q')/\pi(Q')$ there. The replacement
of this matrix by the actual matrix measure on each such descendant
costs at most the oscillation bound just proved. For the null cells
the one-sided upper bound on $D_v^2\psi_u$ charges
$5.1 L\operatorname{tr}(I-\mathbb E_j M)$ since their total matrix,
after congruence by $H^{-1/2}$, is at most this trace deficit in
trace. Together with the squared error of (3) the cost is
$5.1 L G_j$. The transport and matrix terms are now the integrals
of $-\chi\mathcal T\psi_u$ and $-\chi D_v^2\psi_u$ against $\pi$
and $\mathcal S$ respectively.

Use the scaled weak identity with test $\chi\psi_u$. Since
$\operatorname{tr}\mathcal S(\mathbb R^D)\le n^4$ and
$\operatorname{tr}(H^{-1}\mathcal S(\mathbb R^D))\le d$,
the cross term with the gradient of $\chi$ costs at most
$$
 2\|\nabla_v\chi\|_\infty \|\sqrt H\nabla_v\psi_u\|_\infty
       \sqrt{n^4 d}\le 16 n^{8+2+1/2}\sqrt{\tau M_0}\le16/n .
$$
This is Cauchy-Schwarz for the positive matrix measure.
The other terms cost at most
$2\tau M_0(b^{-30}+n^9+n^{20})$. All these errors sum to less
than one. Finally $0\le\chi\le1$ and $\chi=1$ on every rewarded
grandchild. The initial comparison therefore loses at most one.
Average in $u$ and use (6) for a total additive bound
$1+1+\log11+1/4+1<6$, proving (4).

## 5. Summation and projection

In each parity use exactly the martingale difference argument of E §7,
with total centered threshold $0.005 L N$ combined over the two
parities. With (1) and (4) this proves, outside a negligible event,
$$
 \sum_{j=0}^{N-4} Z_j\le
   (6/L+5.1\cdot0.062+0.005)LN<0.358LN.
$$
The source remainder condition, discarded levels and determinant
telescoping of E §7 use only $m$ fixed and the previous estimates.
Here $5D\epsilon=5/256$ and $\log C_0/L=1/12$. Thus with the
same endpoint determinant bound $b^{N/1000}$ we get
$$
 \mu(P_N)\le b^{-(D-0.39)N},\qquad
 0.358+5/256+5/(2\cdot256\cdot12)+1/1000<0.39 .
$$
For E's intrinsic ball $\mathcal B_r$, take again
$r_N=b^{-(1+4\epsilon)N/\sigma}$. Since
$\Delta\le 1/(2000d\log n)<\epsilon/2$, the same margin calculation
fits the ball in $P_N$. With $Q_0=d(p+1)$,
$$
 \frac{1+4\epsilon}{\sigma}(\sigma+Q_0-0.90)
    =(1+4\epsilon)(D+d\Delta/\sigma-0.90/\sigma)<D-0.39.
$$
This follows from $d\Delta\le1/(2000\log 32)$ and $1<\sigma<2$.
As in E §7, we thus have
$$
 \mu\{z:\mu(\mathcal B_r(z))>C r^{\sigma+Q_0-0.90}\}\le Cr^a
$$
for some $a>0$, $0<r\le1$. The same individual-time slice argument
and convolution calculation hold with $0.90$ in place of $3/4$
and $1<q<10/9$ sufficiently close to one, so the $q$-power phase
density cost is at most $C r^{-0.90(q-1)}$. Since
$0.90(q-1)<(q-1)/q$, the entire projection and positivity implication
of E §8 applies. Its observation criterion gives the claimed estimate.
No uniform lower bound on $q-1$ is needed.
