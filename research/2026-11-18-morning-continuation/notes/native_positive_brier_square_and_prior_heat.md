# The exact positive Brier square, quadratic contrast and prior heat

**PBS29 v1.** 18 November 2026. This full-mark estimate uses the
physical paired receiving production. The arbitrary-contrast target
remains open. The lemma applies to a wider class of observers than
the polynomial-tailed kernel in TBC29.

## Spatial hypotheses and exact paired current

Let $p_0,p_1$ be the observed original subdensities on the full
phase for any finite positive colors. As before use $x=p_0$, $b=e^a p_1$,
$P=x+b$, $u=b/P$, $U=u(1-u)$, $T_a=PU=xu$ and
$W^w=PU(A_1^w-A_0^w)$. The actual coefficient is uniformly positive
after subtraction of any deterministic mark common to both colors:
$\ell\le A_i^w$, and the contrast of the physical coefficient at each
fixed $w$ over latent senders is at most $R$. Keep all physical block
axes, and $k$ blocks in the sum.

On the relevant physical mark direction $D$ assume only that the
observation kernel has both-sided small translation comparison
$$
 e^{-L\eta}\le K(z+Dw)/K(z)\le e^{L\eta},\quad
 \eta=h^{-1/\sigma}|w|\le1.                                      \tag{1}
$$
The constants $L,\ell,R$ are independent of the tilt. No outer
translation-ratio bound is used. A convolution with any finite
positive measure retains (1). Binary Brier's original tilted-coordinate
gradients are $(u^2,(1-u)^2)$, and its gradient difference is $1-2u$.
The one-way common Bregman gap is exactly $P(u'-u)^2$. On a symmetric
mark annulus, writing primes for the shifted phases and
$A=(1-u)A_0+uA_1$, the complete integrated physical contribution is
$$
 J=\iint\left\{\tfrac12(AP+A'P')(\delta u)^2
                        +(\delta W^w)\delta u\right\}\,d\nu\,dz .
\tag{2}
$$
Indeed the directed outgoing formula is $AP(\delta u)^2-2W^w\delta u$
after applying the two different color gradients. Translating and
reversing the mark uses only evenness at the original sender.
Completing the actual paired square retains half its common production:
$$
 J\ge \tfrac14\iint(AP+A'P')(\delta u)^2\,d\nu\,dz
        -\iint {|\delta W^w|^2\over AP+A'P'}\,d\nu\,dz .             \tag{3}
$$
This also records the exact spatial coefficient energy that need
be paid if the estimates below are replaced by native information.

## A second full Brier factor

For $\eta\le1$ the changes of $\log P$, $\log u$, and $\log(1-u)$
are $O_L(\eta)$ by (1). Subtract the infimum of the actual label over
senders at this *fixed* mark before taking the observed conditional
expectation for either color. Its tilted and untilted coefficient
ratios, numerator and denominator satisfy the same (1), so each
centered $A_i$ is between 0 and $R$ and changes by at most $C_L R\eta$.
Any deterministic offset already subtracted from the physical
coefficient cancels in $A_1-A_0$. It follows that
$$
 |\delta W^w|\le C_L R\eta PU,\qquad
 {|\delta W^w|^2\over AP+A'P'}\le C_L R^2\ell^{-1}\eta^2 P U^2 .
$$
For $\eta>1$, $|W^w|\le R PU$ and weighted Cauchy gives
$$
 {|\delta W^w|^2\over AP+A'P'}
 \le {R^2\over\ell}(PU^2+P'(U')^2).
$$
Integrate first in phase, translating the primed outer term. The
radial integral of $\min(1,\eta^2)$ is $C_{d,\sigma}/h$. For zero
contrast the spatial energy vanishes. These bounds justify the
full-annulus limit, since the common terms are finite at positive
floors by the small relative translation bound. Thus, writing
$\mathcal B(a)=\int T_a$, the original BRC stable flow obeys
$$
 (\partial_t-\partial_h)\mathcal B(a)
 \ge {\ell\over2}\sum_{j=1}^k D_{D_0^j,T}
       -{C_L k R^2\over\ell h}\int T_aU .                           \tag{4}
$$
Here $D_{D_0^j,T}=\iint P(\delta_j u)^2$ and the two FRA oblique
productions still dominate the complete $\partial_h$ contribution.
For a different physical-horizon smoother whose derivative subtracts
only a deterministic physical mark translation, the same right side
bounds its full derivative along that horizon. A true receiving sink
is retained as the exact physical gradient debit, including secants
at atoms; (2)–(3) address the physical jump current, not that sink.

## Exact comparison in the immutable prior variable

At every positive density pair,
$$
 (\partial_a-\partial_{aa})T_a=2T_aU,\qquad
       T_aU\le\partial_a T_a=xU.                                    \tag{5}
$$
In particular the complete common-versus-covariance comparison gives
a bounded-slope prior heat inequality, uniformly on compact prior
intervals and distributionally in $(t,h,a)$:
$$
 (\partial_t-\partial_h)\mathcal B(a)
    \ge {C_L kR^2\over2\ell h}(\partial_{aa}-\partial_a)\mathcal B(a).
\tag{6}
$$
In the future-horizon case replace the left by its actual time
derivative. There are no restrictions on the odds at the full large
receivers.

The uncensored positive Mellin integral
$\int_{\mathbb R}e^{-\theta a}T_a\,da=c_\theta x^{1-\theta}p_1^\theta$
has $c_\theta=\pi/\sin(\pi\theta)$. Integrating (5) by parts yields
$\int e^{-\theta a}T_a U=\frac12\theta(1-\theta)c_\theta
x^{1-\theta}p_1^\theta$. Thus the affinity has homogeneous exponent
$C_LkR^2\theta(1-\theta)/(2\ell)$ at a decreasing-width time face,
also for this broader observer class. For untruncated affinities any
true sink must be paid using its original-coordinate Euler gradients,
which need not be bounded.

Alternatively keep TBC29's bounded-slope censored mixture $H_{\theta,m}$.
For its regular interval term, $T_a U\le\partial_a T_a$ and integration
by parts bound the loss by $\theta H_{\theta,m}$. The isolated upper
atom contributes at most
$c_\theta^{-1}e^{-\theta m}\partial_a T_m/\theta
\le\partial_m H_{\theta,m}$ by the exact monotonic cutoff derivative.
Consequently its full integrated derivative obeys
$$
 (\partial_t-\partial_h)\mathcal H_{\theta,m}
   \ge -{C_L kR^2\over\ell h}
             (\theta\mathcal H_{\theta,m}+\partial_m\mathcal H_{\theta,m}),
\tag{7}
$$
with the actual sink added when present. This removes the localized
term by prior transport at a structural logarithmic speed. Comparison
still has to price the resulting moving endpoint slope and the true
physical receipts.

Sources: BRC28 v1 ea7e5c9007b96aa5216c747a94e20e286222abe1 and its
audit 91800df81c7a70cc0e01a22c98bc671728cacfcf; SKR28 v2
d6d1362764f835a282ded962c6af64925e17fe31 for (1) on the original
FRA kernel; TBC29 v2 5c0f2fe296957d756381e9d19f37266c2c11f01a for the
censor normalization and original-coordinate slopes.
