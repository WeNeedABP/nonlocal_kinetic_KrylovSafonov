# Relative mass from a logarithmic Gaussian envelope

13 December 2026. This note uses the chart, positive matrix measure,
conditional energy and partition of
`research/2026-12-13-endpoint/proof/endpoint.tex` (blob
`7653f4d78b71301fa61f129ef9e7995975aae11b`, called E).
It supplies a local replacement for E §§5–6. I give parameters also
allowing untracked small eigenvalues and a tracker argument below.

Write $D=2d+1$, $b=D^{1000}$, $L=\log b$, $T=D^{16}$,
$\kappa=D^{-12}$, $\tau=D^{-112}$, $m=64$, $\eta=b^{-100}$.
Suppose $T^{-1}U_k\preceq U_{k+1}\preceq T U_k$ at every step.
Then E §4 applies with $\alpha=\sqrt{T/b}=D^{-492}$.
It suffices to have $U_j\succeq(\delta/2) I$. The local hypotheses are

$$
 H=U_j^{-1/2}A_jU_j^{-1/2}\preceq TI,\qquad
 h_j B(P_j)\le\eta\mu(P_j),\qquad
 \delta\|U_j^{-1}\|\le\eta .
$$

There is **no lower bound required on H**. Use the constant reference
diffusivity $J=H\vee I$ by eigenvalue truncation. Set
$R_j=\|(I-H^{1/2})_+\|_F^2$, where the positive part is spectral.
The per-cell result is

$$
 \mathbb E_j Y_j\le D^{-12}+80 L(G_j+R_j).                 \tag{1}
$$

Here $G_j$ is E's lag-$m$ conditional energy. Take $Y_j$ on eligible
grandchildren $Q$ of positive-mass full children $C$ to be
$$
 Y_j=\left(\log\frac{\mu(Q)|C|}{\mu(C)|Q|}-\frac L{32}\right)_+ .
$$
It is zero for ineligible grandchildren and null cells. The eligibility
test is precisely the two interior tests of E §6. The estimate holds
uniformly in the initial law and annular rule. The absolute bound
$0\le Y_j\le 2D L\le D^9$ follows from the tile volume formula and
the two-sided step bound.

## A bounded smooth reward

In parent coordinates let $f_0(z)$ be the maximum of $Y_j(Q)$ over
all eligible grandchildren whose sup-norm $b^{-4}$ enlargement
contains $z$, with value zero if there are none. Let $F$ be its
convolution with a smooth product probability of radius $b^{-4}$. For each coordinate use a
uniform law of radius $b^{-4}/2$ convolved with a smooth probability of
that same radius. Then $0\le F\le D^9$, $F\ge Y_j$ on eligible cells
and $\|\nabla F\|_\infty\le D^{12}b^4$, including time.
Only a finite number of eligible cells occur in this bounded chart.

The linear part of an inverse tile inclusion, parent coordinates to
child coordinates, has sup norm at most $4D\sqrt T b^{3/2}$, by E's
block formula and the inverse step bound. The twice enlarged
grandchildren thus change by at most $32D^2T/b$ in their own
coordinates. This changes their volume by a factor at most
$(1+64D^2T/b)^D<2$. They stay in their corresponding children, since
the original tiles have diameter at most $4D\alpha$ and meet the
$\kappa$-interior there. Likewise $\operatorname{supp} F$ is at least
$3\kappa/4$ from $\Omega^c$ for the interior $\Omega$ of the parent.
On each such child,
$$
 \int_C(e^F-1)\le 2\sum_{Q:Y_j(Q)>0}|Q|e^{Y_j(Q)}
                     \le 2 b^{-1/32}|C| .                 \tag{2}
$$
This follows directly from the maximum over the twice enlarged cells.
As in E let $\chi$ be supported compactly in $\Omega$, equal to one
on $\operatorname{supp} F$, with $0\le\chi\le1$ and derivatives of
orders $k=1,2,3$ bounded individually by $D^{16k}$.

## The logarithmic envelope

Use phase coordinates $X=(x,v)$, $BX=(v,0)$ (here $B$ denotes a
linear map, distinct from the earlier source measure),
$S_l=I+lB$, $a=\operatorname{diag}(0,J)$, and
$$
 \Sigma_l=2\int_0^l S_r a S_r^\top dr
    =2\begin{pmatrix}l^3J/3&l^2J/2\\l^2J/2&lJ\end{pmatrix},
 \qquad K_l=S_l^\top\Sigma_l^{-1}S_l.
$$
Thus $K_l'=B^\top K_l+K_lB-2K_l a K_l$ and
$(K_l)_{vv}=2J^{-1}/l$. For $l>0$ define
$$
 u_l(t,Y)=\log\mathbb E\exp F(t+l,S_lY+Z_l),\quad
 Z_l\sim N(0,\Sigma_l),\qquad
 V_l(t,X)=\inf_Y\{u_l(t,Y)+(X-Y)^\top K_l(X-Y)\}.
$$

All time derivatives below are partial derivatives at the common
initial time coordinate $t$. Differentiating the heat semigroup
gives
$$
 (\partial_l-\partial_t-BY\cdot\nabla_Y)u_l
        =a:D_Y^2 u_l+|\nabla_Y u_l|_a^2 .
$$
The Gaussian integral written in terminal coordinates gives
$D_Y^2u_l\succeq-K_l$ since the remaining term is a covariance.
The infimum is attained uniquely with Hessian in $Y$ at least $K_l$
and the minimizer depends smoothly on $(l,t,X)$ by the implicit
function theorem. These computations are classical for each fixed
$l>0$ and all tests are smooth and bounded. No derivative bound
exponential in the reward enters the proof.

At the minimizing point $Y$, write $p=\nabla_Yu_l=2K_l(X-Y)=\nabla_XV_l$.
Differentiating the envelope at fixed $Y$ gives
$$
 (\partial_l-\partial_t-BX\cdot\nabla_X)V_l
       =a:D_Y^2u_l+\tfrac12 |p|_a^2.                      \tag{3}
$$
In fact the derivative of the quadratic cost minus
$p\cdot B(X-Y)$ equals $-|p|_a^2/2$. Let $P,Q_0$ be any $d$ by $d$
matrices with $Q_0Q_0^\top=J$. For each column move $X$ in the velocity
direction of the column of $P$ and move the competitor $Y$ in the
corresponding column of $Q_0$. The resulting second derivative bounds
that of $V_l$ from above by tangency. Summing,
$$
 PP^\top:D_v^2 V_l\le J:D_v^2u_l+
                       \frac4l\|J^{-1/2}(P-Q_0)\|_F^2 .
$$
In particular for $\mathcal L_A=\partial_t+BX\cdot\nabla_X+A:D_v^2$,
$$
 (\mathcal L_{PP^\top}-\partial_l)V_l
       \le \frac4l\|J^{-1/2}(P-Q_0)\|_F^2 ,
 \qquad D_v^2 V_l\preceq 4J^{-1}/l.                       \tag{4}
$$
The last inequality uses a stationary competitor. It is used for
the singular matrix mass.

## Uniform derivative control by post-smoothing

One has $0\le V_l\le u_l(t,X)\le D^9$ and
$|\nabla_v V_l|\le\sqrt{8D^9/l}$ by the cost bound and the block of
$K_l$. A different uniform Lipschitz estimate holds even near $l=0$.
For $0<l\le2\tau$ the function $u_l$ has Lipschitz constant
at most $2D^{12}b^4$ in $(t,Y)$, by translating the inputs and
using $\|S_l\|\le2$ in the positive integral. The identical bound
holds for $V_l$, by shifting $Y$ together with $X$ so that the cost
stays fixed.

Convolve $V_l$ in $(t,X)$ with a smooth product probability
$\psi$ of sup radius $b^{-6}$, made of four uniform factors and a
smooth factor each of radius $b^{-6}/5$ per coordinate. Write
$W_l=V_l*\psi$. Then
$$
 |W_l-V_l|\le D^{14}b^{-2},\qquad
 \|\chi W_l\|_{C^3}\le b^{19},\qquad
 |\nabla_v W_l|\le\sqrt{8D^9/l}.
$$
Indeed each derivative of order $k\le3$ on the kernel has $L^1$ norm
at most $(5b^6)^k$, differentiating separate uniform factors. This
also controls pure and mixed time derivatives. The constant
coefficient terms of (4), including $\partial_l$, commute with
convolution. The commutator with transport costs at most
$2\sqrt d\,D^{12} b^{-2}$ by the Lipschitz estimate. Consequently (4)
holds for $W_l$ with this additive error in the first inequality and
no error in the second.

Set $l_0=b^{-10}$. On the unit chart,
$W_{l_0}\ge F-D^{-40}$. Indeed, Jensen gives
$$
 u_l(t,Y)\ge F(t,X)-D^{12}b^4
  (l+l\sqrt d+2|X-Y|+\sqrt{\operatorname{tr}\Sigma_l}).
$$
Here $\operatorname{tr}\Sigma_l\le 3dTl$ and
$\|K_l^{-1}\|\le 12 T l$ for $l\le1$ by the shear formula.
Taking the infimum with the quadratic cost subtracts at most
$12T l(D^{12}b^4)^2$ for the displacement term. At $l=l_0$
this and the other errors, including post-smoothing, total less
than $D^{-40}$. Thus no differentiation at zero duration is needed.

## The matrix measure in the inequality

Use $\pi$ of E §5 and normalize $\widehat S$ in this chart to
$\mathcal S=U_j^{-1/2}\widehat S U_j^{-1/2}/\mu(P_j)$, pushed
forward after restriction. Then $\mathcal S(\Omega)$ has trace
at most $dT$, as does the full measure including the boundary.
For a level $j+m$ descendant $Z$ of positive mass the ratio of
its matrix to its probability is $PP^\top$ where we take
$$
 P=H^{1/2} O M^{1/2},\qquad Q_0=J^{1/2} O,
 \qquad H^{1/2}O=U_j^{-1/2}A_j^{1/2},\quad
 M=A_j^{-1/2}A_{j+m} A_j^{-1/2}.
$$
Here $O$ is orthogonal. Thus
$$
 \|J^{-1/2}(P-Q_0)\|_F^2\le
      2\|M^{1/2}-I\|_F^2+2R_j .
$$
The sum of $J^{-1}$-weighted traces of the matrix masses on null
descendants is at most $\operatorname{tr}(I-\mathbb E_j M)$
since $J\succeq H$.

Apply E's weak equation in the chart with $\chi W_l$ and the
above matrix masses. On positive descendants the Hessian contribution
may use density $PP^\top$ with errors at most
$8d^2 T D^2\alpha^m b^{19}$ by freezing on each descendant. On null
descendants keep the actual measure. The cost of adding the artificial
matrix and the source error is at most $(1+d^2)\eta b^{19}$.
The sum of these errors and the transport commutator is below
$D^{-40}$. Set $I(l)=\int\chi W_l\,d\pi$. The one-sided inequalities
(4) on positive and null descendants, multiplied by $\chi$, therefore
give the lower derivative bound
$$
 I'(l)\ge-\frac8l(G_j+R_j)-D^{-40}
          -\left|\int W_l(\partial_t+v\cdot\nabla_x)\chi\,d\pi\right|
          -\left|\int (W_l D_v^2\chi+
                   2\nabla_v\chi\otimes\nabla_v W_l):d\mathcal S\right|.
$$
One may use $\mathcal S$ here on null descendants and its
descendant-averaged version on positive descendants, which we denote
by the same symbol. This convention follows from freezing the
Hessian of the whole product $\chi W_l$. The derivative is
classical for $l\ge l_0$ by smoothness on the compact support.

On the chart $|(\partial_t+v\cdot\nabla_x)\chi|\le D^{17}$,
$|\nabla_v\chi|\le D^{17}$ and $\|D_v^2\chi\|_{\rm op}\le D^{33}$.
Integration from $l_0$ to $u\in[\tau,2\tau]$ thus costs at most
$$
 2\tau(D^{26}+D^{59})+4D^{34}\sqrt{8D^9}\sqrt{2\tau}
             < D^{-13}
$$
for the last two terms. We used $dT\le D^{17}$. Since
$\log(u/l_0)\le10L$ we have
$$
 \mathbb E_jY_j\le \int\chi F\,d\pi
    \le I(u)+80L(G_j+R_j)+D^{-13}+2D^{-40}.              \tag{5}
$$

## Multiplicative comparison at the terminal times

A total variation error times $\|e^F\|_\infty$ would be too large.
For fixed starting point $(t,X)$ in the chart consider the average
over $l\in[\tau,2\tau]$ of the free flight laws. Its density is
$f(t+l,Y)=g_{\Sigma_l}(Y-S_lX)/\tau$ on this band. Extend this
formula to $[\tau/2,3\tau]$. Within any full child meeting the
original band, this extension is defined throughout the child and
has sup/inf ratio at most two.

Indeed on the extended band and unit chart,
$\|\Sigma_l^{-1}\|\le 8 l^{-3}$ by the scalar $2$ by $2$ inverse
and $J\succeq I$. The covariance derivative is positive with
$\operatorname{tr}(\Sigma_l^{-1}\Sigma_l')=4d/l$. Hence
$\|\Sigma_l^{-1}\Sigma_l'\Sigma_l^{-1}\|\le32d l^{-4}$.
The mean speed is at most $\sqrt d$, and $|Y-S_lX|\le3\sqrt D$.
Differentiating the log density gives sup-norm Lipschitz constant
at most $D^{12}\tau^{-4}$ (the time derivative is bounded by
$2d/l+24D l^{-3}+144D^2 l^{-4}$, and phase gradient by
$24\sqrt D l^{-3}$). Multiplying by $4D\alpha$ gives less than
$\log 2$. Convexity of the full tile permits the straight segment.

By (2) the integral of $e^F-1$ against the original density is at
most $4 b^{-1/32}$ times the total mass of the extension, at most
$10 b^{-1/32}$ overall. Jensen in duration, followed by
$V_l\le u_l$ and the post-smoothing bound, gives
$$
 \frac1\tau\int_\tau^{2\tau} I(l)\,dl
        \le D^{14}b^{-2}+10b^{-1/32}.
$$
Averaging (5) proves (1).

## Tracking without discarding small eigenvalues

Use the clipped update
$$
 U_{j+1}=U_j^{1/2}\,\operatorname{clip}_{[1/T,T]}(H_j)\,U_j^{1/2},
 \qquad H_j=U_j^{-1/2}A_j U_j^{-1/2}.
$$
This maintains $U_j\succeq(\delta/2) I$, since
$\operatorname{clip}(h)\ge(h^{-1}+1/T)^{-1}$. In fact by induction
$U_{j+1}^{-1}\preceq A_j^{-1}+U_j^{-1}/T\preceq (1+2/T)I/\delta$.
The factor two does not affect E's margin or ball estimates.

Let $H'_j=U_{j+1}^{-1/2}A_j U_{j+1}^{-1/2}$. Its eigenvalues are
$h/\operatorname{clip}(h)$ for eigenvalues $h$ of $H_j$ by
congruence. Then $\mathbb E_j H_{j+1}\preceq H'_j$.
For $Z_j=1+\operatorname{tr}(H_j)/T$ one has
$$
 \mathbb E_j Z_{j+1}\le1+d/T+\operatorname{tr}(H_j)/T^2
 \le Z_j\exp\{d/T-\tfrac12\mathbf 1_{\operatorname{tr} H_j>T}\}.
$$
For the last step at large trace use
$(1+(d+1)/T)/2\le e^{-1/2}$. Also $\mathbb E Z_0\le1+d/T$.
Therefore, for $\epsilon=1/(128D)$, at most $\epsilon N$
indices fail $H_j\preceq T I$ except on an exponentially small event.
This estimate costs no $\Delta$ factor.

For the other direction use
$$
 \Phi(H)=\log\det(I+H)-\tfrac12\log\det H-d\log 2
  =\sum_h\log\cosh((\log h)/2),\qquad
 F_j=\Phi(H_j)-\Phi(H'_j).
$$
Then $F_j\ge0$ and $R_j\le2 F_j$. Indeed for $1/T\le h\le1$ use
$\log((1+h)/(2\sqrt h))\ge(1-\sqrt h)^2/(1+h)$, and below $1/T$
the scalar loss is at least $\log\cosh((\log T)/2)>1$ by convexity.
The conditional determinant mean inequality yields
$$
 \mathbb E_j\exp\left(\frac{\Phi(H_{j+1})+
       \tfrac12\log(\det A_{j+1}/\det A_j)}d\right)
       \le\exp(\Phi(H'_j)/d).
$$
Indeed the random part after cancellation is
$\det(I+H_{j+1})^{1/d}$ up to a fixed factor, and its conditional
mean is at most $\det(I+H'_j)^{1/d}$ by AM–GM after congruence.
The same inequality holds initially with $H'_{-1}=I$, $A_{-1}=K I$.
Telescope, using $\det A_N\ge\delta^d$, $\Phi(H_N)\ge0$,
to get
$$
 \Pr\{\sum_{j=0}^{N-1}R_j>6d\Delta L N\}
    \le \sqrt{K/\delta}\,e^{-3\Delta L N}=\sqrt K e^{-\Delta L N}.
$$

## Consequences for E

Suppose $d\Delta\log D\le10^{-10}$. As in E the face-distance
exceptions are exponentially small since $40D^2\kappa<\epsilon/2$.
The artificial floor removal uses $A_j\preceq T U_j$ wherever
$H_j\preceq TI$, and $a_N$ in E's proof may be divided by two.
E's remaining source and initial-level exceptions are unchanged.

Give $Y_j$ value zero on inadmissible parents. By E's conditional
energy bound, (1) and the tracker bound,
$$
 \sum_j \mathbb E_jY_j\le ND^{-12}+
       80(12m+6)L^2 d\Delta N\le NL/128
$$
off an exponentially small set, since $d\Delta L\le10^{-7}$.
For each parity separately, $Y_j$ is known by level $j+2$, is
bounded by $2D L$, and has conditional exponential moment at scale
$1/(2D L)$ bounded by
$\exp((e-1)\mathbb E_jY_j/(2D L))$. Thus off exponentially small
sets the sum on each parity exceeds $(e-1)$ times the sum of its
conditional means by at most $NL/256$. Together
$\sum_jY_j\le NL/32$ except with exponentially small probability.

The number of discarded transitions is at most $5\epsilon N$ for
large $N$, by the high trace count, two interiority counts, and
initial and final levels as in E. Every retained transition costs
at most $L/32+Y_j$ over its log volume ratio. A discarded transition
costs at most $DL+d\log T$ over that ratio. On the high probability
event $\max\operatorname{tr}A_j\le dK b^{N/(1000d)}$ the determinant
ratio $\det U_N/\det U_0$ is at most $b^{N/1000} 2^d$ because
$U_{j+1}\preceq A_j+U_j/T$ and hence
$\operatorname{tr}U_N\le2dK b^{N/(1000d)}$.
The total loss in units $NL$ is bounded by
$$
 \frac1{16}+5\epsilon(D+d\log T/L)+\frac1{1000}+o(1)<\frac14.
$$
Thus E's mass bound and remaining proof apply. The ball fit uses
$\Delta<\epsilon/2$ and the floor $\delta/2$ in place of $\delta$.
The absorption in E's intrinsic exponent remains strict for this
smaller $\epsilon$. The conclusion is the unrestricted finite-ratio
estimate on the new dimension-dependent interval, subject to the
same inputs as E. This is a proposed calculation for review.
