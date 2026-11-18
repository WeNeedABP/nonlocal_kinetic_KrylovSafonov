# Rare-posterior suppression for the full-mark Brier current and censored powers

**TBC29 v2.** 18 November 2026. This auxiliary theorem treats the
two-oblique stable observation, the original marked row, and every
fixed prior tilt. Its final error is a localized posterior term. Its
integral on the entire decreasing-width history is open.

For the positive observed color subdensities $x=p_0$, $y=p_1$, fix
$a\in\mathbb R$ and write
$$
 P_a=x+e^a y,\quad u_a=e^a y/P_a,\quad U_a=u_a(1-u_a),\quad
 T_a=P_aU_a=xu_a.
$$
The actual conditional row coefficients $A_i^w$ do not change under
this tilt. Use the relative derivative and translation hypotheses of
SKR28 for each physical block direction. They hold for convolutions
of any finite positive input on the full block product with $K_h^{\otimes k}$,
including correlated inputs. Fix a positive observation floor for the
time differentiation and use BRC28's physical/auxiliary equations and
localization. We use $D=\partial_t-\partial_h$ after phase integration.
Take $M_0=2(d+\sigma)$ as in SKR28 and put $\gamma=\sigma/(2M_0)$.

## A strengthened all-mark Brier current

For the actual observed whole mark in any one block, the coefficient
covariance numerator is $W^w=P_a U_a(A_1^w-A_0^w)$. The gradient of
$T(x,b)=xb/(x+b)$ in its two density arguments is $(u^2,(1-u)^2)$
with $u=b/(x+b)$. Its gradient difference is $1-2u$. Thus, by
evenness and the source-shift identity of BRC28/NPR29, the physical
covariance contribution to the derivative of the integrated entropy
is exactly
$$
 J_{\rm cov}=-\int W^w(z)\Delta_w^2 u_a(z)\,\nu(dw)\,dz .       \tag{1}
$$
Here and below a repeated integral over mark and phase is understood in
(1); $\Delta_w^2$ uses both shifts in the same one block. This follows
also by writing tilted color fluxes as $A^w x-W^w$ and
$A^w e^a y+W^w$, assigning the gradient difference to the second
source term, and applying the centered forward generator. The integral
is first taken on symmetric finite annuli.

Put $\eta=h^{-1/\sigma}|w|$. For $\eta\le1$,
$|\Delta_w^2 u_a|\le C\eta^2 U_a$. Indeed the first two derivative
bounds on the individual densities give
$|D_e^j\log(y/x)|\le C h^{-j/\sigma}$ for $j=1,2$ in a unit marked
direction. The first and second derivatives of the logistic function
have absolute value at most its derivative $u(1-u)$. This derivative
is within a fixed factor of $U_a$ along the relevant small segment.
For $\eta>1$, the odds factor between either receiver and the center
lies in $[D_\eta^{-1},D_\eta]$ with
$D_\eta=C(1+\eta)^{2M_0}$. Multiplication of the odds by $r$ changes
$u$ by $U(r-1)/(1+u(r-1))$, in absolute value at most
$U\max(r,r^{-1})$, and also at most one. Consequently
$$
 |\Delta_w^2 u_a|\le 2\min(1,D_\eta U_a),\qquad \eta>1 .
$$
Splitting the radial integral at $\eta=U_a^{-1/(2M_0)}$ proves
$$
 \int|\Delta_w^2 u_a(z)|\,\nu(dw)\le C h^{-1}U_a(z)^\gamma .
\tag{2}
$$
Here $0<\gamma<1$ and $2M_0>\sigma$. Both the small annulus and the
full radial tail are integrable, uniformly in $a$. Since $T$ is
concave and homogeneous of degree one, the shared observed flux
contributes at least its uniform lower rate times the unit constant
row entropy production. BRC28's remaining nonnegative oblique
productions dominate $\partial_h\int T_a$. On summing (1) over the
$k$ physical block axes and using $|A_1^w-A_0^w|\le C$ we obtain
$$
 D\int T_a \ge -C k h^{-1}\int T_a U_a^\gamma .                \tag{3}
$$
A fixed true receiving sink in the forward equations contributes its
own gradient debit in addition. At a mass atom take the finite secant
along its actual removed submeasure. The gradients in the original
$(x,y)$ coordinates satisfy $0\le\partial_x T_a\le1$,
$0\le\partial_y T_a\le e^a$, so these differentiated and atom terms
are finite for each fixed $a$ and floor. This conclusion does not
assume independence after genuine thinnings. Positive common or
oblique productions can still be retained separately.

## A bounded-slope entropy with a single displaced remainder

Fix $0<\theta\le1/2$, $m\ge0$ and
$c_\theta=\int_0^\infty v^{-\theta}(1+v)^{-1}\,dv
=\pi/\sin(\pi\theta)$. Define a positive censored mixture
$$
 H_{\theta,m}(x,y)=c_\theta^{-1}
 \left(\int_{-m}^{m}e^{-\theta a}T_a(x,y)\,da
       +\theta^{-1}e^{-\theta m}T_m(x,y)\right).
\tag{4}
$$
The fully uncensored integral divided by $c_\theta$ is exactly
$x^{1-\theta}y^\theta$. Replacing all positive-tail tilt values
$a>m$ by the value at $m$ gives the last atom in (4). The negative
tail below $-m$ is discarded. The result is concave, homogeneous of
degree one, coordinatewise nondecreasing, and zero at either color axis.
Its original-density partial derivatives are bounded above by $Ce^m$
uniformly for $0<\theta\le1/2$. Indeed integrate the respective
bounds $1,e^a$ from (3) explicitly. For example the first is at most
$e^{\theta m}/(\theta c_\theta)$, and the second at most
$e^{(1-\theta)m}[(1-\theta)^{-1}+\theta^{-1}]/c_\theta$.
Also $H_{\theta,m}$ increases with $m$: differentiating (4) cancels
the regular upper-endpoint value, leaving the positive lower-endpoint
value and $e^{-\theta m}\partial_aT_m/\theta$. In particular, an
increasing cutoff as the width decreases has favorable characteristic
jumps or derivative. The same is true under nested increasing surviving
submeasures, by coordinatewise monotonicity.

At a fixed observation point write
$V_a=x[1-(1-u_a)^\gamma]$. Then $0\le V_a\le T_a$ and
$$
 \partial_a V_a=\gamma x u_a(1-u_a)^\gamma
                 \ge\gamma T_a U_a^\gamma .
$$
Integration by parts, dropping its nonpositive lower-endpoint
contribution and using $V_m\le T_m$, yields
$$
 c_\theta^{-1}\int_{-m}^m e^{-\theta a}T_aU_a^\gamma\,da
                    \le \theta H_{\theta,m}/\gamma .
\tag{5}
$$
Apply (3) to the positive measure (4) and use (5). With
$\mathcal H_{\theta,m}=\int H_{\theta,m}$ and fixed $m$,
$$
 D\mathcal H_{\theta,m}\ge
 -{Ck\theta\over h}\mathcal H_{\theta,m}
 -{Ck e^{-\theta m}\over h\theta c_\theta}\int T_m U_m^\gamma .
\tag{6}
$$
Every true receiving debit must still be included when the population
is killed. The uniform slope estimate bounds any such debit by
$Ce^m$ times its actual total mass, also at atoms via finite secants.

Let $\ell=\log(x/y)$. Directly from the logistic formulas,
$T_mU_m^\gamma\le x e^{-\gamma|\ell-m|}$. If the cutoffs in (4)
are averaged uniformly over $[m_1,m_2]$, $0\le m_1<m_2$, their
localized term in (6) is at most
$$
 {Ck e^{-\theta m_1}\over h(m_2-m_1)}
 \int x\,e^{-\gamma\,\mathrm{dist}(\ell,[m_1,m_2])}.
\tag{7}
$$
Indeed the integral of $e^{-\gamma|\ell-m|}$ in $m$ over this interval
is at most $(2/\gamma)e^{-\gamma\,\mathrm{dist}(\ell,[m_1,m_2])}$.
At any fixed time and width set $b=\int\min(x,y)$, $\int x\le1$.
For $A=e^{m_2}b\le1$, splitting the integral in (7) at
$\ell=m_2+(\log(1/A))/(1+\gamma)$ gives the upper bound
$2 A^{\gamma/(1+\gamma)}$ for that integral. In fact the probability
under $x$ below the split is at most $A^{\gamma/(1+\gamma)}$ since
$x\le e^{m_2+r}\min(x,y)$ whenever $\ell\le m_2+r$. Above the split,
the exponential gives the same upper bound. No overlap hypothesis
is needed for (3) or (6).

For a separated survivor regime with $b\le C^k e^{-c k z}$ and
$h=e^{-\sigma z}$, the localized debit per unit logarithmic width is exponentially small
in $kz$ for sufficiently large $z$ if $m_2\le ckz/2$. For narrow
averaging intervals the factor $(m_2-m_1)^{-1}$ can be replaced by
$C\min(1,(m_2-m_1)^{-1})$, combining the averaged and individual
bounds. The physical-time density retains $1/h=e^{\sigma z}$, so its
own exponential decay needs a sufficiently large fixed $k$ relative
to the displayed constants. The bounded slope also yields
$\mathcal H_{\theta,m}\le C e^m b$. Choosing $\theta$ of size a small
constant divided by $k$ makes the characteristic integrating factor
$h^{-Ck\theta}$ integrable against ordinary $dh$ on a time face
when $Ck\theta<1$. The coefficient $Ck\theta/h$ itself has divergent
integral down to zero. This trades the unlimited endpoint
slope of the untruncated fractional power for the explicit remainder
(7). Its cumulative size, and that of the true receivers, relative
to a positive coarse face through the initial intermediate-width range
are not determined by (3)–(7). For example, crude averaging over a
log-scale history of length $L$ costs order $kL/(m_2-m_1)$ before
the exponential posterior estimate is effective. This is the remaining
quantitative issue for this entropy in the native history comparison.

**Inputs.** BRC28 v1, blob
`ea7e5c9007b96aa5216c747a94e20e286222abe1`, its audit
`91800df81c7a70cc0e01a22c98bc671728cacfcf`; SKR28 v2
`d6d1362764f835a282ded962c6af64925e17fe31`, especially its first
two relative derivatives and its two-sided same-observer translations;
FRA `2f510031b18ab0f23d485fe1b806a6c45185c454`.
