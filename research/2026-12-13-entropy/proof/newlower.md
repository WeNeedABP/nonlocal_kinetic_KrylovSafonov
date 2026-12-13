# Unequal Gaussian factors and a dimension-free range

13 December 2026. Consider the original problem, including the local
classical convention and all hypotheses of Theorem 1 in [C]. Here [C]
and [P] denote the covariance proof and its pairing addendum,
respectively, in the earlier explicit ranges paper.

* [C] $\,\mathtt{research/2026\text{-}12\text{-}13\text{-}explicit/proof/covariance.tex}$,
  Git blob `ad71c79f6a7d9f51d3033fca6318699820d52a4b`
* [P] the same directory's pairing.tex,
  Git blob `68effa225ebdb986dab1d1876d67c7fbceef3fa4`

**Theorem.** The uniform interior Euclidean Hölder estimate holds for
every $d\ge1$, $0<s<1$ and $R=\Lambda/\lambda$ with
$$
                 (s+1/5)(R-1)\le1.
$$
In particular every order works for $R\le11/6$, and $R=2$ works
through $s=4/5$. Constants may depend on the full fixed tuple.

For $s\le3/10$ use [P], since $(4-s)(s+1/5)-6s$ is decreasing
and positive at $3/10$. For $s\ge3/10$ we replace the scalar
dissipation argument of [C] by an asymmetric convolution split.
This gives the same result on its own, with no pairing improvement,
in this latter interval.

## 1. Asymmetric factors

Use $C,E(C),r_v,N$ and a maximizing contact from [C] §2, for
$0<k<k_0=1/(4+4s)$. We restate the needed facts. With
$r_v^2=(C^{-1})_{22}$ and $U=|\eta|^2/(2r_v^2)$ under probability
$t^{2N}W_C|\widehat\mu_t|^2dt\,d\zeta/E(C)$,
$$
 H(y)=\mathbb E e^{-yU}\le(1+y)^{-k}\quad(y>-1),\qquad
 \mathbb E U=k .
$$
Here $\mu_t$ is the process law from [C] §1, $W_C$ the Fourier
transform of the phase Gaussian $G_C$ with covariance $C\otimes I_d$,
and $d\zeta$ denotes normalized phase frequency Lebesgue measure.
These facts follow by varying $C_{22}$ by $y/r_v^2$,
since the determinant changes by the factor $1+y$.

Set $a=17/20$. Write $E_{22}$ for the matrix unit and put
$$
 C_\pm=(C\pm a E_{22}/r_v^2)/2,\qquad
 m_\pm=t^N G_{C_\pm}*\mu_t/\sqrt{E(C)} .
$$
These covariances are positive definite by the same determinant
identity. Their sum is $C$. Use the smaller covariance $C_-$
on the source carrying the kernel, and $C_+$ on the response.
Thus in the jump pairing of [C] §2,
$$
 \frac{J_C}{2E(C)}
 =\int\langle m_{-,w},\delta_w m_+\rangle J(dw),
 \qquad \lambda m_-\le m_{-,w}\le\Lambda m_- ,
$$
where the subscript $w$ inserts the multiplier in the convolution
at the sender and $\delta_w$ is the averaged second difference
with center subtracted. Both source and response are nonnegative.
The equality follows by moving one symmetric Gaussian in the
pairing and using convolution. Each inner product includes phase
and clock.

For $w=\sqrt y\,g/r_v$ with $g$ a standard Gaussian in dimension
$d$, put $l(y)=1-H(y)$, $D_w=\delta_w m_+$ and
$$
 P_a(y)=\mathbb E_g\int m_- (D_w)_+ .
$$
Plancherel and Gaussian averaging give
$$
 \|m_-\|_2^2=H(-a),\quad
 \mathbb E_g\int m_- D_w=-l(y),\quad
 \mathbb E_g\|D_w\|_2^2
 =\mathbb E\, e^{-aU}\big(3/2-2e^{-yU}+e^{-4yU}/2\big).
$$
In the last expression the extra factor comes from $|W_{C_+}|^2
=W_C e^{-aU}$. Hence with $d\nu=y^{-1-s}dy$ and
$I=\int l\,d\nu$, the same Gaussian mixture of $J$ as in [C] gives
$$
 J_C\le c_{d,s}\lambda E(C)r_v^{2s}
           \left[(R-1)\int P_a\,d\nu-I\right],\quad c_{d,s}>0.
$$

## 2. An integrated bound

Write
$$
 B_0=\frac{\Gamma(1-s)\Gamma(k+s)}{s\Gamma(k)},\qquad
 E_0=\frac{\Gamma(1+s)\Gamma(k)}{\Gamma(k+s)},\qquad
 A=2-4^s/2,\qquad F=\frac{2(4^s-1)}{1+s}.
$$
We have $I=\Gamma(1-s)\mathbb E U^s/s\ge B_0$ by the contact
inequality. Put
$$
 J=\frac{\mathbb E U^s e^{-aU}}{\mathbb E U^s},\qquad
 M=\frac{\mathbb E U^{s+1} e^{-aU}}{\mathbb E U^s}.
$$
The scalar $J$ here is distinct from the mark measure $J(dw)$.
For any parameter $t_*>0$ integrate $2P_a+l=\mathbb E_g\int
m_- |D_w|$ using Cauchy–Schwarz with weight $1+t_*/y$
on the squared response. We obtain
$$
 \left(1+\frac{2\int P_a\,d\nu}{I}\right)^2
 \le E_0(1-a)^{-k} t_*^{-s}\left(AJ+t_* F M\right).             \tag{1}
$$
Indeed the integral of the inverse weight is
$t_*^{-s}\pi/\sin(\pi s)=t_*^{-s}B_0 E_0$. The weighted response
integral is $I(AJ+t_*FM)$ by the two moment integrations of
[C] §3. For the $y^{-2-s}$ integral insert $e^{-z}-1+z$ at
$z=yU,4yU$, for which the linear terms cancel, and use
$\int_0^\infty (e^{-z}-1+z)z^{-2-s}dz=\Gamma(1-s)/(s(1+s))$.
All integrals converge by the contact bounds and the second
difference formula.

For $0<h<1/a$ use $1\ge e^{ah}(1-ah+aU)e^{-aU}$ to get
$$
 AJ+t_*FM\le \frac{Ae^{-ah}}{1-ah}
       +\left(t_*F-\frac{aA}{1-ah}\right)_+ M .                 \tag{2}
$$

## 3. The tilted first moment

The elementary bound
$$
 u^2e^{-au}\le\frac{27}{50}\left(u-\frac{1-e^{-5u}}5\right)
 \qquad (u\ge0)                                                \tag{3}
$$
is useful near order two. For $u\ge11/10$ divide by $u$ and
use $1/(ae)<(27/50)(9/11)$, as follows from the degree-seven
lower Taylor sum for $e$. Below $11/10$ write $T_n$ for the
degree-$n$ exponential Taylor polynomial at zero. After multiplication
by $e^{au}$ the difference between the right and left sides is at least
$$
 p(u)=\frac{27}{250}\big(5u-1+T_{21}(-5u)\big)T_8(au)-u^2,
$$
by the Taylor remainder signs and $5u-1+e^{-5u}\ge0$. The
polynomial $(1+x)^{50}p(11x/(10+10x))$ has zero coefficients
of degrees zero and one and 49 strictly positive others, by
the exact binomial expansion in the accompanying code. This proves
(3) also at $11/10$ by the leading coefficient.

Under probability tilted by $U/k$ write $\mathbb E_*$ for expectation
and $D=\mathbb E_* U e^{-aU}$. By (3) and the contact bound at 5,
$$
 0<D\le\bar D=\frac{27}{50}\left(1-\frac{1-6^{-k}}{5k}\right).
$$
Take $j=3/5$, $w=e^{-aj}$. The tangent inequality used in (2)
gives $\mathbb E_*e^{-aU}\le(w-aD)/(1-aj)$. Hölder gives
$$
 \mathbb E_* U^s e^{-aU}
 \le D^s\left(\frac{w-aD}{1-aj}\right)^{1-s}.
$$
The expression on the right increases up to $D=sw/a$ and decreases
thereafter, so with $D_*=\min(\bar D,sw/a)$ the contact moment
bound in §2 yields
$$
 M\le C_*=\frac{k E_0}{\Gamma(1+s)}D_*^s
       \left(\frac{w-aD_*}{1-aj}\right)^{1-s}.                  \tag{4}
$$

## 4. Certification and conclusion

Set $k=k_0$ in the scalar majorants, and take
$$
 h=\min(3/5,1/5+11s/20),\qquad
 t_*=\max(29/20,13/5-2s).
$$
The following upper bounds suffice:
$$
 E_0\le E_*=\frac{1+s/k}{1+sk/6}
       \prod_{n=1}^4\left(1-\frac{sk}{(n+s)(n+k)}\right),\qquad
 \frac1{\Gamma(1+s)}
 \le g_*=\exp\big(0.423(1-s)-0.3(1-s)^2\big).
$$
The first follows from the Euler product as in [P] §3. For the
second, expanding the same product at $2$ with $u=1-s$ gives
$$
 \log\Gamma(2-u)=-(1-\gamma_E)u+
    \sum_{n\ge2}\frac{u^n}n\sum_{m\ge2}m^{-n}.
$$
Here $\gamma_E\ge \sum_{i=1}^{20}1/i-\log20-1/40>0.577$,
using the trapezoid upper bound on the integral of $1/t$ from
20 to an integer tending to infinity. Also
$\sum_{m\ge2}m^{-2}\ge 1/4+1/9+1/16+1/25+1/6>0.6$.

Let $C_{**}$ replace $E_0$ and $1/\Gamma(1+s)$ in (4) by
$E_*$ and $g_*$. The finite check in `newlower.py` proves on
$3/10\le s\le1$ that
$$
 E_*(1-a)^{-k}t_*^{-s}
 \left[\frac{Ae^{-ah}}{1-ah}
 +\left(t_* F-\frac{aA}{1-ah}\right)_+ C_{**}\right]
 <(1+2(s+1/5))^2.                                              \tag{5}
$$
Only the scalar expressions are evaluated at the artificial endpoint 1.
The script subdivides into the 1400 closed intervals of length
$1/2000$ and uses outward-rounded integer intervals in units
$10^{-14}$. The lower bound for the difference of the right and
left sides of (5) is $20244987356276/10^{14}$ over this partition.
For the exponential, divide the argument by eight, apply the Taylor
sum through degree 16 on $[-1/2,1/2]$, add the error interval
$\pm 10^{-14}$ and square three times. The tail is bounded by
$2\cdot 2^{-17}/17!$. For $\log x$, use $t=(x-1)/(x+1)$ and
the first $n$ terms of $2\sum_{i\ge0} t^{2i+1}/(2i+1)$, adding
$\pm10^{-14}$. The tail is bounded by $2r^{2n+1}/(1-r^2)$ for
$|t|\le r$, with $(n,r)=(30,1/2)$ or $(85,4/5)$. All argument
ranges are checked. This checks whole intervals and (3), without
floating point evaluations.

For fixed $s<1$, continuity of these scalar expressions now gives
a $k<k_0$ sufficiently close to $k_0$ with the strict inequality
still valid. By (1)–(5) there is $\varepsilon_s>0$ such that
$\int P_a\,d\nu\le(s+1/5-\varepsilon_s)I$. Under the claimed
ratio hypothesis this gives $J_C\le-c E(C)r_v^{2s}$,
$c>0$ depending only on the fixed tuple, since $I\ge B_0>0$.
This includes equality in the hypothesis. At $R=1$ the normalized
dissipation is just $-I$.

This is exactly the input of [C] §4. All estimates away from
maxima there keep the original symmetric split for the absolute
jump bound. The shear derivative still vanishes at a maximizing
covariance because the objective never changed. Section 4 therefore
gives the same phase bound with $\gamma=2k(2+2s)<1$. Section 5
then gives strong compactness of the time-position observation
densities and positivity of all limits. The common-rule criterion
of [C] §1 yields the original estimate with the full receiving
tails, measurable increment-even multiplier and Euclidean norm.
No new hypothesis is required. This argument gives sufficiency
only.

