# Independent audit of the inverse-pressure rank-trace criterion

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Source: `inverse_pressure_rank_trace_criterion.md`, frozen Git blob
`1bef2bc4c52807268a3714e3459bfad669186ad8`.
Status: **NO_GAP_FOUND in the explicitly conditional criterion.**

The source's moment equations are those of the actual bounded-jump
velocity martingale. The convolved quadratic production satisfies
`c p <= a <= C p`; no phase density is used before Gaussian convolution.
Directly differentiating `theta=P/p-(j/p)^2` yields
`D theta=a/p-2 theta u_x-(C3)_x/p`. For `H=p^3/theta`, the conservative
compression coefficient is `3+2(-1)-1=0`. Its source and flux have
exactly the signs stated in IPR2--3. Integrating the identity and dropping
the nonnegative terminal H gives the claimed inverse-pressure integral
only under the stated initial, positive-flux and boundary assumptions.

The pair identity has its correct factor one half:
`int (p_s P_s-j_s^2) = (1/2) E phi_(sqrt(2)s)(X-X')(V-V')^2`.
The independently verified convex pair-potential budget therefore pays
the factor A_s. It does not pay the inverse-pressure factor D_s.

The essential actual-path step is sound. Adding an independent centered
Gaussian G_s makes Y=X+G_s have density p_s and gives the exact
conditional identity
`q_(sqrt(2)s)(X,V)=E_G[p_s(Y)V-j_s(Y)|X,V]`.
Under the joint law of (Y,V), the conditional mean and variance of V
are j_s/p_s and theta_s. Conditional Jensen, followed by the variance
bound for moments of order at most two, yields IPR7 with the power
`p_s^(ell+1) theta_s^(ell/2)`. No replacement of actual X by a blurred
law is assumed; the extra Gaussian is explicitly integrated out.

For ell=8/7 the factorization has exponents
`2*(6/7)+3*(1/7)=15/7` and `6/7-2/7=4/7`.
Thus Holder genuinely gives L^(8/7) on first-path probability times
physical time. This is stronger than a bound on averaged Rice density
and is precisely sufficient for CPT's weak-L1 derivative passage and
RTB's rank-current argument. The general compression-free exponent
`ell=(2-6a)/(3-4a)` is correct, exceeds one exactly when a<-1/2, and
approaches 3/2 from below. At a=-1/2 only L1 is obtained, as stated.

The conclusion remains conditional on IPR4 and the global boundary
passage (or an adequate local replacement). Positive stable quadratic
production, conditional covariance renewal, and spatial fractional
regularity have not been shown to control that inverse pressure or its
third-centered-moment flux. Neither a new unconditional rank trace nor
the unrestricted Holder estimate is established by this audit.
