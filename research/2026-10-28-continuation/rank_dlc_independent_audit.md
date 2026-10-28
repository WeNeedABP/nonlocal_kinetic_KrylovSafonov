# Independent audit of the Dini logarithmic-annulus covariance estimate

Date: 2026-10-28. Auditor: `/root/rank_trace`.
Source: `counter_dini_log_annulus_covariance.md`.
Frozen source Git hash: `5ab1c5d53b92da243bc7cddf32470378bba2d22b`.
Result: **NO_GAP_FOUND within the stated scope.**

I read DLC1--DLC4 in full and reconstructed the following steps.

1. For a Gaussian or isotropic stable convolution channel, larger noise
   scale is obtained from smaller scale by another independent channel.
   The unnormalized Bayes error therefore increases with scale, even
   when physical time is retained as an exact observation. The inequality
   log(1/r)R(r)/2 <= int_r^(sqrt(r))R(u)du/u is correctly oriented.
   Dini integrability makes its right side vanish, yielding the claimed
   full-limit little-o bound and its fixed power-scale variants.

2. For the EXPLICIT kinetic observation in DLC2, subtracting h times the
   observed velocity from its observed position removes hV exactly. The
   remaining noise is -int_0^h r dL_r, independent of the entire prior,
   and its characteristic exponent is C|xi|^sigma h^(1+sigma)/(1+sigma).
   Conditioning on the full phase observation can only reduce expected
   posterior label variance compared with this statistic. Weighting the
   prior by W(V) does not change independence of the newly sampled noise.

3. The conditional covariance square is bounded by K^2 times the binary
   posterior variance. Polar integration of |w|^(-d) on an annulus gives
   exactly |S^(d-1)|log(R_0/ell). This proves the vanishing logarithmic
   annulus bound without coefficient regularity or finite row rank.

4. The improved binary formula is exact:
   Cov(I,A|O)=p(1-p)(E[A|I=1,O]-E[A|I=0,O]). A coefficient range of length
   Delta therefore pays the single inverse variance denominator claimed
   in DLC3.3. The zero-variance convention is harmless because the
   covariance is then zero.

The explicit channel in DLC2 is the usual constant-coefficient kinetic
transition channel. It must not be identified by its name alone with
SE's different literal convolution having triangular time weight. For
SE's channel the required conclusion is separately valid because its
spatial noise marginal has the same h^(1+1/sigma) stable scaling; LDN2
and BDC1 verify this directly. This is a scope clarification, not a gap
in DLC's displayed channel argument.

The source properly excludes posterior displacement at two observations,
spatial derivatives, a second inverse variance denominator, and arbitrary
power losses in h. The audit gives no rank trace, occupation density, or
resolution of the unrestricted mathematical target. It uses LDB/LDN as
inputs and does not replace their separate independent audit.
