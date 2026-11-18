# Prior curvature and all-mark Rényi comparison on the original kinetic law

**NPR29 v1, 18 November 2026.** Written auxiliary theorem. The comparison
below includes the full rough row and the two-oblique stable observer. The
fixed-tuple Hölder problem remains open.

## Law and observable

Use the original conservative conditional path laws given each of the two
immutable initial bits in BRC28 sections 1, 5. Use the same fixed physical
strip, localization, moment and whole-phase cutoff hypotheses there. At
time $t$ let $p_i(t,y;h)=K_h*\mu_i(t)$ be the conditional probability
densities under the genuine two-oblique stable observation, $0<h\le1$.
Fix a positive floor before any limiting passage. The one-block observed
conditional coefficient
$A_i^w=(K_h*(q(\cdot,w)\mu_i))/p_i$ uses the same rough physical mark.
All $p_i$ are positive. For $0<\theta<1$, write
$$
 g_\theta=p_0^{1-\theta}p_1^\theta,\qquad
 F_\theta=\int g_\theta,\qquad L=\log(p_1/p_0).
$$
Throughout, attenuation of the initial masses by fixed deterministic
factors changes neither conditional path law nor its row. This is
different from selecting a terminal event or assigning a new live bit.

## Shannon curvature in the initial log odds

Let $a\in\mathbb R$. Apply BRC to the two unnormalized measures
$\mu_0,e^a\mu_1$. Equivalently use normalized priors
$(1,e^a)/(1+e^a)$ and multiply by the total mass. Write $E(a)$ for
the integrated Shannon entropy of this pair, and $B(a)=\int PU$
for its Brier overlap in BRC's notation. At a fixed $y$, put
$x=p_0, b=e^a p_1$, and
$$
 H(x,b)=(x+b)\log(x+b)-x\log x-b\log b.
$$
Then $H_b=\log(1+x/b)$, and
$$
 (\partial_a-\partial_{aa})H(x,b)=-b^2 H_{bb}
   =xb/(x+b).
\tag{1}
$$
Thus $B=E_a-E_{aa}$, exactly. On compact prior intervals one may
differentiate under the integral since $0\le bH_b\le x$ and
$0\le xb/(x+b)\le x$. BRC's structural loss constant is independent
of $a$, as is seen directly from its kernel derivative bounds.
Localization of the physical identity is used separately at each
fixed $a$. Consequently its Shannon inequality implies
$$
 (\partial_t-\partial_h)E(a)\ge
              (C/h)(E_{aa}(a)-E_a(a)).
\tag{2}
$$
In particular the initial-prior diffusion in (2) has a drift of equal
magnitude. Dropping that drift would change the experiment.

## Positive transform and signed physical residual

Let
$$
 c_\theta=\int_0^\infty H(1,v)v^{-1-\theta}\,dv\in(0,\infty).
$$
At zero the integrand is $O(v^{-\theta}(1+|\log v|))$, and at
infinity it is $O(v^{-1-\theta}(1+\log v))$. Substitution
$v=e^a p_1/p_0$, homogeneity and Tonelli give exactly
$$
 \int_{\mathbb R}e^{-\theta a} E(a)\,da=c_\theta F_\theta,
 \qquad
 \int_{\mathbb R}e^{-\theta a} B(a)\,da
          =\theta(1-\theta)c_\theta F_\theta.             \tag{3}
$$
The second identity follows by two integrations by parts in (1) for
each fixed positive pair, with vanishing endpoints by the bounds above.
It also holds pointwise for the respective density integrands. In
particular there is no loss depending inversely on a rare prior.

For fixed $w$, denote $\Delta_w^2L(y)=L(y+D_0w)+L(y-D_0w)-2L(y)$.
Evenness is with respect to the increment at the original sender.
The paired covariance term BRC7 can be written
$$
 J_{\rm cov}(a)=-\tfrac12\iint PU(y)(A_1^w(y)-A_0^w(y))
                         \Delta_w^2 L(y)\,\nu(dw)\,dy .                 \tag{4}
$$
Indeed expand the paired first differences, translate $y$, and use
$A_i^{-w}=A_i^w$. The constant shift $a$ in the log odds cancels.
This operation may first be made on symmetric finite annuli. For
$\eta=h^{-1/\sigma}|w|\le1$, SKR's relative derivatives through order
two imply $|\Delta_w^2 L|\le C\eta^2$ by differentiating log $p_i$
twice. For $\eta>1$, SKR's two-sided translation comparison implies
$|\Delta_w^2 L|\le C\log(e+\eta)$. The combined mask
$m(\eta)=\eta^2$ for $\eta\le1$ and $m(\eta)=\log(e+\eta)$ otherwise
has $\int m(h^{-1/\sigma}|w|)\nu(dw)=C/h$. Thus (4) is absolutely
integrable, also after the prior transform by (3). This step keeps
small marks, full receiving tails and any unbounded physical log ratios.

The shared flux and the two positive oblique terms in BRC dominate
the auxiliary derivative $\partial_h E(a)$ for *each* $a$. Apply
(3) first on compactly supported nonnegative weak tests in $(t,h)$
and then use Fubini, $0<F_\theta\le1$ and the above absolute bound.
One obtains the signed inequality
$$
 (\partial_t-\partial_h)F_\theta\ge
 -\tfrac12\theta(1-\theta) \int g_\theta(y)
       \int(A_1^w(y)-A_0^w(y))\Delta_w^2L(y)\,\nu(dw)\,dy ,
\tag{5}
$$
and hence the structural comparison
$$
 (\partial_t-\partial_h)F_\theta
       \ge-C\theta(1-\theta)F_\theta/h.                              \tag{6}
$$
The covariance residual in (5) has its true sign. Positive parts can
be taken to get weaker upper bounds on its adverse contribution. All
constant shifts of the immutable prior were integrated using a positive
weight. No Jensen inequality reverses the current.

For $k$ independent complete paths conditional on one immutable bit,
the affinity is exactly $F_\theta^k$, the tilted output probability
$g_\theta/F_\theta$ tensorizes, and $L^{(k)}=\sum_j L(y_j)$.
The coefficient and centered log-odds difference for a mark in block
$j$ both depend on that block alone. Thus the logarithmic form of the
signed right side of (5) for $k$ blocks is exactly $k$ times its
one-block value. Taking the $k$th root returns (6) with the original
one-block coefficient.

## Characteristics and the open native estimate

For $t_1-t_0=H-h_0>0$ with $0<h_0<H\le1$ in the same strip,
(6) yields
$$
 F_\theta(t_1,h_0)\ge F_\theta(t_0,H)
                 (h_0/H)^{C\theta(1-\theta)} .                        \tag{7}
$$
Integrate on parallel characteristics first if using distributional
derivatives. At positive $h$ the kernels depend continuously in
$L^1$ on $h$, and stochastic continuity of the actual paths gives
weakly continuous marginals. Convolution converts such convergence
to $L^1$ on tight families: uniformly approximate $K_h$ in $L^1$
by a continuous compactly supported function, then use dominated
convergence on compacts and tightness for the tails. The affinity is
continuous in both smoothed marginals by Hölder and
$|x^b-y^b|\le |x-y|^b$. This extends (7) to individual interior
endpoints. This proof does not use the KPF rectangle on arbitrary
graphs.

Taking minus the logarithm in (7), dividing by $\theta$ and sending $\theta\downarrow0$
gives
$$
 D(p_0(t_1,h_0)\Vert p_1(t_1,h_0))
 \le D(p_0(t_0,H)\Vert p_1(t_0,H))+C\log(H/h_0).                    \tag{8}
$$
Interchanging colors gives the other direction. To justify the limit,
the negative part of $r\log r$ is integrable against the denominator
density; truncation or convexity of the log moment generating function
gives the usual one-sided derivative, possibly $+\infty$. At the
declared positive floors finiteness also follows from a positive compact
mass for each color, the polynomial stable kernel lower bound in SKR,
and the actual positive moment. The coefficient and constants in (7)
do not depend on $\theta$.

A proof via (5) would follow from a scale-uniform upper bound on the
time integral of its signed normalized curvature residual along the
actual decreasing-width path for a fixed $0<\theta<1$ and an initial
coarse affinity bounded below. For use at an individual characteristic,
the appropriate trace of that residual must also be justified, or
positive time-strip averages used. KPF supplies small fine affinity:
a classifier with both conditional errors at most $e$ gives
$F_\theta\le e^\theta+e^{1-\theta}$, by splitting its two outcome
regions and applying Hölder. The available $e=O(1/\log(1/h_0))$ is
compatible with the power lower bound (7). The mere BRC9 clock in (6)
therefore does not discharge the needed signed integral.

**Inputs.** BRC28 v1, blob `ea7e5c9007b96aa5216c747a94e20e286222abe1`,
its audit `91800df81c7a70cc0e01a22c98bc671728cacfcf`; SKR28 v2,
`d6d1362764f835a282ded962c6af64925e17fe31`; FRA3.1--3.4,
`2f510031b18ab0f23d485fe1b806a6c45185c454`. For the last fine-face
application only, KPF28 `ce168742b3c4957b4f800b1abd6619c019708412`.
