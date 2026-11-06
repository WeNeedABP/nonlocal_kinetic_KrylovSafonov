# What terminal concentration and temporal Fourier decay still leave unpaid

Date: 2026-11-05. Author: /root/kjn_audit.
Status: exact auxiliary calibration and exponent bookkeeping;
independent review requested.

This note tests the remaining premise of
[KCR](krylov_jump_coarse_fractional_smoothing_criterion.md), frozen blob
6e00719a9c40c373e326cdeb74fe7d4c7ca93376. It is not an actual
stable-comparable counterexample. Its purpose is to identify which
information is missing from a proposed use of the inherited terminal
projection concentration and temporal Fourier bounds.

## 1. A kinetic curve retains both kinds of estimates

Let \(A\) have a fixed smooth probability density \(\psi\), compactly
supported in \((1,2)\) and positive on a smaller interval. On
\(0\le t\le1\), set
\[
                     V_t=A^2,\qquad X_t=A+tA^2.
 \tag{PG1}
\]
This is a conservative continuous kinetic process with \(X'=V\) and
zero velocity characteristic. It has compact phase support. It has
no positive jump lower bound.

For normalized \((a,b)\in\mathbb R^2\), the linear phase projection is
\[
                    aX_t+bV_t=aA+(at+b)A^2 .
 \tag{PG2}
\]
The coefficient pair \((a,at+b)\) has norm bounded above and below
uniformly in \(t\in[0,1]\). Every quadratic polynomial in PG2 therefore
has the uniform sublevel bound
\[
       \sup_z P(|aX_t+bV_t-z|\le r)\le C r^{1/2},
                       \qquad 0<r\le1.
 \tag{PG3}
\]
To verify it, if the quadratic coefficient has fixed positive magnitude,
complete the square and bound the length of the preimage interval by
\(C\sqrt r\). If that coefficient is small, the linear coefficient
and the derivative on \([1,2]\) are bounded away from zero, giving
the stronger \(Cr\) bound. The bounded density of \(A\) completes the
estimate. Thus all ordinary terminal linear projections satisfy a
positive Frostman bound, not just the separate marginals.

The spatial characteristic satisfies, for every integer \(M\ge1\),
\[
 \sup_{0\le t\le1}|E e^{ikX_t}|\le C_M(1+|k|)^{-M}.
 \tag{PG4}
\]
Indeed \(d(A+tA^2)/dA=1+2tA\ge1\), so repeated integration by parts
in \(A\) is uniform. The velocity law itself has a smooth bounded
density.

The full amplitude conclusion of the inherited
[RTA](../../2026-11-01-window/root_temporal_resolvent_fourier_averaging.md),
blob f8ff3ef9ad218c8ff2d7fa97e1bc8eaef03d4bf8, is also compatible with
PG1. RTA uses the positive lower activity only to obtain its velocity
Frostman trace premise. Here that premise follows directly from the
bounded velocity density. The transport identity is exact and the
collision term is zero. RTA's resolvent calculation with damping
parameter one therefore gives its temporal \(L^2\) Fourier decay
for every stated smooth amplitude \(F\), with bounds controlled by
\(F\), its transport derivative, and the stated velocity derivatives.
This is a reuse of that explicit argument, not an application of an
unrestricted stable-row theorem to a zero row.

Consequently the exact kinetic identity, the ordinary terminal
projection estimates, and RTA's Fourier conclusions do not by
themselves exclude PG1. The stronger conditional-after-history PTC
statement and the stable lower row are absent: once the history is
known, \(A\) and every future phase point are deterministic.

## 2. Its fractional smoothing sum diverges

Let \(\mu_t=\operatorname{Law}(X_t,V_t)\), take the fine Gaussian from
KCR, and set \(\rho=T^{1/\sigma}\). Uniformly for \(t\in[0,1]\) and
sufficiently small observation age \(T\),
\[
       \|\mu_t*g_{c\Sigma_T}\|_p^p
                     \asymp \rho^{-(p-1)},\qquad p>1 .
 \tag{PG5}
\]

For the upper bound, the map \(A\mapsto X_t\) has derivative at least
one, so the spatial marginal density is uniformly bounded.
The joint Gaussian has spatial width comparable to \(T\rho\);
its conditional velocity variance given the spatial component is
comparable to \(\rho^2\). Its conditional velocity density is therefore
at most \(C/\rho\). Integrating first in the spatial marginal gives
\[
                        \|\mu_t*g_{c\Sigma_T}\|_\infty\le C/\rho.
\]
The smoothed law has mass one, proving the upper bound in PG5.

For a matching lower bound, restrict \(A\) to an interval on which
\(\psi\ge c_0>0\). Around its curve in phase space take a tube with
velocity thickness \(c_1\rho\) and a fixed shorter spatial interval.
For each point in this tube, integrate over an \(A\)-interval of
length \(c_2T\rho\). Both Gaussian coordinates remain inside a fixed
multiple of their natural widths, where the Gaussian density is at
least \(c/(T\rho^2)\). The convolution is therefore at least
\(c'/\rho\) throughout a tube of Lebesgue area at least \(c''\rho\).
This proves the lower bound in PG5. All constants are uniform in
the physical time because the curve derivatives stay uniformly bounded
and its spatial derivative stays bounded below.

The summands in KCR4 are consequently bounded below by
\[
 \rho^{1-1/p}\rho^{-(p-1)}
                      =\rho^{-(p-1)^2/p}.
 \tag{PG6}
\]
They do not even tend to zero. The sum diverges for every \(p>1\),
also after integration over any positive physical-time interval.

Thus a proof of KCR's general premise must use more of the actual
positive collision/source structure than the concentration and
Fourier estimates retained in PG1–PG4. This calibration does not
disprove a deduction using that additional structure.

## 3. The exact size of the missing gain

For comparison, suppose on a fixed physical-time strip one can prove
\[
 \int\|\mu_t*g_{c\Sigma_T}\|_p^pdt
                    \le C \rho^{-a(p-1)},\qquad
                          \rho=T^{1/\sigma}.
 \tag{PG7}
\]
The sufficient KCR sum converges whenever
\[
                              a<1/p .
 \tag{PG8}
\]
The curve calibration has \(a=1\). Any strict power improvement
\(a=1-\delta\), \(\delta>0\), would permit a sufficiently small
\(p-1>0\): choose \(1<p<(1-\delta)^{-1}\).
This is a smoothing-power statement; Hausdorff dimension alone is
not being identified with PG7.

The direct Gaussian-height consequence of a scalar projection
Frostman bound with exponent \(0<\beta<1\) is much weaker. The
smallest Gaussian width is \(T\rho=\rho^{1+\sigma}\). Applying
the projection bound along its narrow eigenvector gives
\[
 \|\mu_t*g_{c\Sigma_T}\|_\infty
           \le C\rho^{-(2+\sigma)+(1+\sigma)\beta}.
 \tag{PG9}
\]
The directions depend on \(T\), which is allowed by the uniform
projection estimate. Since mass is one, PG9 yields PG7 only with
\[
       a_{\rm proj}=2+\sigma-(1+\sigma)\beta
                   =1+(1+\sigma)(1-\beta)>1 .
 \tag{PG10}
\]
It cannot meet PG8 for any \(p>1\).

One may also keep a velocity Fourier phase in the RTA proof.
For amplitude \(e^{i\eta v}\), its collision bound replaces
\((k/\mu)^\sigma\) by \(C(k/\mu+|\eta|)^\sigma\).
At the balanced damping \(\mu=k^{\sigma/(1+\sigma)}\), the same
decay therefore holds uniformly for
\[
                         |\eta|\le C k^{1/(1+\sigma)}.
\]
Its squared gain at natural kinetic frequencies is only
\(\rho^{2\gamma}\), with \(2\gamma<\beta\), over the full frequency
volume \(\rho^{-(2+\sigma)}\). Even this controlled part of frequency
space does not produce the gain required by PG8; the remaining
velocity-dominant part cannot be discarded. The exact curve calibration
above is a stronger reason that merely combining the already stated
estimates cannot establish the criterion.

## 4. Remaining executable obligation

For the actual native JSE/OEG or original full-tail law, establish
PG7 with \(a<1/p\), or a non-power estimate whose dyadic KCR sum is
finite, while retaining physical time, the native profile, and the
paid receiver/source/exit ledger. A plausible source of additional
information is native near-purity together with original receiving
curvature. No estimate from that structure to PG7 is proved here.

A bound for the time-erased occupation or its conditional velocity
law is insufficient: it does not upper-bound the left side of PG7.
The required positive-time fractional norm is stronger than the
ordinary marginal concentration inputs and weaker than full phase
\(L^p\) regularity.

