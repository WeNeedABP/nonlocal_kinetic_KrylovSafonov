# Independent review of TBC29 v1

Reviewed on 18 November 2026. The frozen v1 source has Git blob
**297323db57c8c429ce5f9c39cf5e9e54a27c0906**. The full physical
Brier current, censored prior transform, endpoint atom and localized
estimates (1)–(7) pass review. The subsequent interpretation of
unconditional exponential decay of the physical-time rate requires a
qualification. The unrestricted Hölder estimate remains open.
[Frozen v1 source](../notes/native_tilted_brier_and_censored_powers_v1.md)

## Full-mark current

At each original block mark let \(b=e^a y\), \(P=x+b\), \(u=b/P\)
and \(U=u(1-u)\). For \(T=xb/P\) the gradients in \((x,b)\) are
\(u^2,(1-u)^2\). Decompose the two physical marked densities as
\(\bar A x-W,\bar A b+W\), where
\(W=PU(A_1^w-A_0^w)\). Adding or subtracting the same structural
baseline from both rates cancels in their difference. Pair the
covariance contribution on a finite symmetric annulus with the
gradient difference \(1-2u\). Shifting the centered second difference
onto that gradient gives
\(\frac12\int W\Delta_w^2(1-2u)=-\int W\Delta_w^2u\).
All rates here are conditional expectations of the original sender
rates under the same observation. Increment evenness at that sender
suffices.

In a marked unit direction, let \(\kappa=h^{-1/\sigma}\). SKR gives
log-odds derivatives of orders one and two bounded by \(C\kappa\)
and \(C\kappa^2\). On a segment of marked length at most \(1/\kappa\)
the relative bound on \(U\) follows by differentiating \(\log U\).
The logistic derivatives then give the core bound \(C\eta^2 U\),
\(\eta=\kappa|w|\). For a larger shift the odds multiplier \(r\) and
its reciprocal are bounded by \(C(1+\eta)^{2M_0}\). The increment of
the posterior is \(U(r-1)/(1+u(r-1))\). Its absolute value is at most
both one and \(U\max(r,r^{-1})\). On splitting the radial integral at
\(R=U^{-1/(2M_0)}\), the middle and outer costs are bounded respectively
by \(CU R^{2M_0-\sigma}\) and \(C R^{-\sigma}\). Both equal a constant
times \(U^\gamma\), with \(\gamma=\sigma/(2M_0)\). The core costs
\(CU\le CU^\gamma\). Dilation restores \(h^{-1}\). This proves (2)
and permits removing both annular cutoffs in (1).

Since \(T\) is concave and homogeneous of degree one, the shared
nonnegative rate has a nonnegative excess over its constant lower
rate. This follows directly from the supporting tangent at the true
receiver. The physical oblique rows dominate the auxiliary derivative
with their FRA coefficients. Summing over the actual axes gives (3)
because \(|W|\le C T_a\). A correlated input to the tensor observer
still has the one-block relative derivative and translation bounds by
integration in the original measure. The physical consequence requires
the stated axis-supported forward balance and fixed-floor localization.
Any genuine killing adds its actual removed measure. Bounded gradients
give its linear pairing at continuous losses and the Lipschitz bound
for the exact finite secant at an atom.

## Positive prior transform and censored boundary

With \(v=e^ay/x\), the full transform of \(T_a\) equals
\(x^{1-\theta}y^\theta\int_0^\infty v^{-\theta}/(1+v)\,dv\).
The displayed \(c_\theta\) is therefore the required normalization.
Original-coordinate slopes of \(T_a\) are at most \(1,e^a\). Their
integrals plus the upper atom give the two slope bounds quoted in the
source. In particular \(1/(\theta c_\theta)\le1\) and the slope
bound \(Ce^m\) is uniform for \(0<\theta\le1/2\). The axes have
value zero, so \(H_{\theta,m}\le Ce^m\min(x,y)\). At the upper
boundary, differentiating the atom cancels the regular upper-endpoint
term and leaves \(e^{-\theta m}\partial_aT_m/\theta\); the lower
boundary adds \(e^{\theta m}T_{-m}\). Both are nonnegative. Increasing
the cutoff along the decreasing-width characteristic has the stated
favorable sign.

For \(V_a=x[1-(1-u_a)^\gamma]\), the scalar concavity inequality
\((1-u)^\gamma\ge1-u\) gives \(0\le V_a\le T_a\).
Moreover \(V'_a=\gamma T_a(1-u_a)^\gamma\ge\gamma T_a U_a^\gamma\).
Integrating this derivative by parts gives an upper term
\(e^{-\theta m}V_m\), a negative lower term
\(-e^{\theta m}V_{-m}\), and the bulk
\(\theta\int e^{-\theta a}V_a\,da\). Bounding \(V\) by \(T\) gives
exactly \(\theta c_\theta H_{\theta,m}\), hence (5). This use of the
atom as a positive boundary allowance leaves its own original current
\(e^{-\theta m}T_mU_m^\gamma/(\theta c_\theta)\) in (6).
The physical inequality is integrated against a finite positive prior
measure on each fixed positive-floor test. Its constants are uniform
in the tilt, with structural dependence on \(\gamma\).

## Localization and the scale qualification

Writing \(\ell=\log(x/y)\), direct logistic evaluation gives
\(U_m\le e^{-|\ell-m|}\) and \(T_m\le x\).
Integration in \(m\) gives (7). Put \(A=e^{m_2}\int\min(x,y)\le1\).
At \(\ell\le m_2+r\) the \(x\)-mass is at most \(Ae^r\); on the
complement the weighted mass in (7) is at most \(e^{-\gamma r}\).
Setting \(r=\log(1/A)/(1+\gamma)\) gives the stated
\(2A^{\gamma/(1+\gamma)}\). Limits cover a vanishing color. The
explicit assumptions at this step are the overlap bound and
\(\int x\le1\). A special exponential survivor overlap is an
additional native premise.

The earliest qualification concerns the first sentence of v1's last
paragraph. With the postulated overlap bound, \(h=e^{-\sigma z}\),
\(m_2\le ckz/2\) and \(\eta=\gamma/(1+\gamma)\), direct substitution
in (7) yields an upper bound proportional to
\[
  \frac{k}{m_2-m_1}
      \exp\!\left(\sigma z-\eta c k z/2+\eta k\log C\right).
\]
The bound in physical units therefore needs control of the interval
factor and sufficient \(k\) relative to its constants for exponential
decay. Along the decreasing-width characteristic \(dt=-dh=\sigma h\,dz\),
so the normalized logarithmic-width debit has the decaying posterior
factor. For arbitrary averaging intervals the
integral of \(e^{-\gamma|\ell-m|}\) is bounded by
\(\min(m_2-m_1,2/\gamma)e^{-\gamma\,{\rm dist}(\ell,[m_1,m_2])}\);
the true averaged estimate can thus be uniform even at small interval
length. In the homogeneous Grönwall term, \(Ck\theta<1\) makes
\(h^{-Ck\theta}\) integrable against \(dh\) on a time face. The
coefficient \(Ck\theta/h\) has a divergent primitive at zero.

The scale qualification leaves every displayed formula intact. For
native use, the integrated original sink debits and the intermediate
widths must still be compared with the actual coarse and time faces.

| Input | Source blob | Matching review blob |
| --- | --- | --- |
| BRC28 v1 | ea7e5c9007b96aa5216c747a94e20e286222abe1 | 91800df81c7a70cc0e01a22c98bc671728cacfcf |
| SKR28 v2 | d6d1362764f835a282ded962c6af64925e17fe31 | 56258fd69c709bc7d1b853f78785479807c8a7a4 |
| FRA3 and fixed-floor localization | 2f510031b18ab0f23d485fe1b806a6c45185c454 | Use points reconstructed above |
