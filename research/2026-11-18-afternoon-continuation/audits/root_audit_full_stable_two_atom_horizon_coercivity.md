# Root audit of FHK30: all-mark two-atom horizon coercivity

Date: 2026-11-18.
Source reviewed: ee233e57159a010da309ca588757cce51fe0bd01,
notes/forecast_full_stable_two_atom_horizon_coercivity.md.
Verdict: NO_GAP_FOUND in the stated un-killed two-atom pure-Gaussian
auxiliary theorem. This is mathematical review, not formal verification.

## Checks that carry the conclusion

1. For the Gaussian overlap, the tilted output mean is the weighted
   mean of the two centers and its covariance is still Omega_r. Thus
   the integrated receiving ratio is exactly exp(c_i d_r.w), with
   c_0=p and c_1=-(1-p). Pairing the original even row cancels the
   linear c_i d_r.w term. The actual receiving increments remain in
   psi(u_i(w)+c_i d_r.w), and the full paired jump/tangent current is
   nonnegative. The extra decreasing-height clock is favorable.

2. The horizon minimization is after fixing the same mark, sender,
   and true height increment. For S=c_i d_r.w it gives
   log E exp(S)-E S. Adding the two orientations gives
   log[(E exp S)(E exp(-S))]. The independent-copy cosh identity
   bounds this below by log(1+Var S). No height field is fitted or
   changed. The stable integral of log(1+w^T Cw) is homogeneous of
   order sigma/2 in C and controls (tr C)^(sigma/2). The integrability
   requirements at zero and infinity are exactly sigma<2 and sigma>0.

3. Direct matrix algebra gives
   d_r=(a+1)/(2theta) r^(-a)[(a+2)x/r+2v].
   The covariance Gramian and free-flight derivative give the stated
   positive Q_r. GMA's matrix comparison makes the total copy debit
   at most C_sigma E_R, including arbitrary spatial separation.

4. On a layer of width delta R at the top of a moderate band, the
   exponent changes by O(A_R delta). Choosing delta comparable to
   (1+X)^(-1) gives an output-overlap weight comparable to uniform.
   The centered linear/quadratic Taylor coefficients of
   A u^(-a-1)+B u^(-a) have an invertible coefficient matrix. Their
   centered L2 Gram matrix yields delta^4(|A|^2+|B|^2); the cubic
   remainder has norm O(delta^3)(|A|+|B|) and is absorbed uniformly.
   The corresponding value/first-derivative argument gives the
   uncentered delta^3 integral used for the copy lower bound.

5. Substituting A_R into the stable covariance bound cancels the
   age scale exactly because a sigma=2. The resulting moderate-band
   gain is lambda theta^(-sigma/2) Xi_(p,sigma)
   (1+X)^(-(2+3sigma/2)). The last moderate band's copy controls a
   lower partial band or the full later non-moderate tail with the
   additional factor (1+X)^3. Therefore the sufficient covariance
   power 10/sigma+3 in the source is correct.

6. The first band is present under r_0<=R/2. The zero-separation
   case has zero copy and is treated separately. The full-age passage
   uses a nonnegative native integrand, while the copy is finite.
   If the largest scale is already non-moderate, its entire copy
   is at most C E_* exp(-c X); increasing that constant pays the
   two occurrences of copy in the final inequality.

## Limitations that remain essential

The theorem has gamma=0 and no hidden negative E/r term. Its constants
are independent of the exponential height multiplier. These are genuine
features of this exact two-atom calculation.

The pure-Gaussian un-killed native current can be positive infinite.
For the sublinear barrier heights relevant to the original law, this
can already occur because a dual receiving Gaussian ratio has exponential
linear growth along a velocity mark. The source defines the current
through the complete nonnegative paired reserve and does not subtract
infinite death receipts. Accordingly it cannot be inserted into a
stopped Gaussian calculation by separately subtracting such receipts.

A finite heavy-tailed observation, a direct killed-current argument,
or another proved common limiting passage is still required for the
actual stopped law. The source explicitly does not assert any of those
extensions. Its two-atom Gaussian receiving-ratio identity also does
not hold for arbitrary mixtures with horizon-dependent posterior
weights. No general native gate or unrestricted target theorem follows
from this audit.
