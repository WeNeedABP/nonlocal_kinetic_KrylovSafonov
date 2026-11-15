# Fixed supports and local time controls sharpen the exact source remainder

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **STR**, version 1.
Status: exact refinement of the SCM/PCT certificate, with separate code.
This is a finite-profile source bound, not a target theorem or counterfamily.

The frozen SCM implementation uses a support-independent bound for all
order-(p+1) derivatives. That bound deliberately replaces the actual
operator by its full upper row Lambda. On the first piecewise f8 profile,
its worst order-3 leaf has a remainder 23.5341. The exact refinement below
lowers the two signed remainders on that SAME box to 6.2891 and 5.7821,
without changing the profile, fixed support, box, Taylor polynomial, or
domain. This numerical illustration is reproduced in the saved probe;
the proposition and certifier do not rely on a floating-point estimate.

## 1. One fixed full-mark support on one complete physical-time box

Use SCM's d=sigma=1 notation. The position coordinate is u=x/L and
velocity has period 2R. At one box fix the exact full-mark support
s(theta) in {-1,0,1}. Its nonnegative-upper-discrimination minorant has
Fourier multiplier ell_m, so

    ell_s[f] = sum ell_m f_hat_(k,m)(t)
                     exp(i2pi k u+i pi m v/R),
    A[f]>=ell_s[f].

The actual support is fixed throughout this box even though it was
chosen from the center. All unresolved mark cells have s=0; no tail
is removed. Put c=(lambda_0+Lambda_0)/2 and d=(Lambda_0-lambda_0)/2
in the normalized Cauchy convention already used by SCM/FRC. The two
smooth majorizing branches are

    G_e=e(f_t+v f_x+c|D_v|f)-d ell_s[f],   e in {+1,-1}. (STR1)

The physical source satisfies H_*<=max(0,G_+,G_-). The symbols are

    omega_u=2pi k,    omega_v=pi m/R,
    omega_x=2pi k/L,  |D_v|_m=pi|m|/R.

## 2. A branch-specific derivative bound

Let alpha=(a,b,c_v), and let v_0 be the center of the velocity box
with radius r_v. Differentiating the PHYSICAL v prefactor once gives

    D^alpha G_e = C_(alpha,e)(t,u,v)
                   +e(v-v_0)D^alpha f_x,             (STR2)

where the Fourier coefficient of C is exactly

    [ e d_t^(a+1)f_hat
      +(e c pi|m|/R-d ell_m+e v_0 i omega_x)
                                      d_t^a f_hat ]
                              (i omega_u)^b(i omega_v)^c_v
      +e c_v i omega_x d_t^a f_hat
                              (i omega_u)^b(i omega_v)^(c_v-1).
                                                            (STR3)

The last term is omitted if c_v=0. There is no second derivative of
the prefactor v, no derivative of the frozen support, and no factor
1/L missing from f_x. Formula (STR3) retains actual collision/time
cancellation before taking an absolute value.

Each d_t^a f_hat is already a finite Bernstein polynomial in the
local parameter of its physical time piece. Its coefficients already
contain the factor h^(-a), where h is that piece's length. First
RESTRICT this derivative polynomial to the physical time interval of
the box by exact de Casteljau splitting. Then elevate the derivative
degrees to a common Bernstein degree. This changes neither polynomial
and does not take a derivative in the new local parameter.

Let C_(j,k,m) be the resulting common Bernstein coefficients of (STR3)
and X_(j,k,m) those of D^alpha f_x. Nonnegativity and partition of
unity of the Bernstein basis, followed by the Fourier triangle
inequality, give the entirely explicit bound

    sup_box |D^alpha G_e|
       <= max_j sum_(k,m)|C_(j,k,m)|
                    +r_v max_j sum_(k,m)|X_(j,k,m)|
       =: K_(alpha,e)^support.                        (STR4)

The two maxima may be attained at different j; taking their separate
maxima is an upper bound. No phase sampling is used in (STR4). The
complex moduli are bounded by exact outward integer square roots.

SCM's existing support-independent bound K_alpha^uniform is also
valid on the box. Therefore

    K_(alpha,e)=min(K_(alpha,e)^support,K_alpha^uniform) (STR5)

is valid and never weakens a derivative remainder on the same box.
It can be used in the same total-order Taylor formula:

    remainder_e <=sum_(|alpha|=p+1)
                        K_(alpha,e)r^alpha/alpha!.    (STR6)

The finite Taylor polynomial itself, its signed even-monomial ranges,
and the full leaf-cover accounting remain exactly those of the frozen
audited SCM/PCT implementation. Different adaptive partitions need
not produce monotonically comparable final bounds; only the same-box
comparison in (STR5) is claimed.

## 3. Separate implementation and verification scope

The code is
`../code/lag_cauchy_support_specific_remainder_certificate.py`.
It subclasses the frozen physical-time engine without modifying either
audited backend. Its only production change is to calculate (STR4)--(STR5)
separately for the two branches before calling the existing Taylor bound.
For each leaf it records every chosen, new, and original derivative bound.
The frozen wrapper continues to verify exact C1 knots and the complete
[0,1] physical time cover, certify the solution norm, and evaluate the
same target points. The engine factory is temporarily substituted within
one sequential call and restored in a finally block; the wrapper files
are unchanged and their hashes are included in every output.

The focused self-test checks exact restricted derivatives of t^3 at
unequal physical-time pieces, including all h^(-a) factors; independently
samples full mixed derivatives against the proposed remainder bounds;
checks that every same-box remainder is no worse than the original;
and recomputes the mixed transport/velocity calibration under the complete
wrapper. Sampling checks implementation consistency; the mathematical
enclosure is (STR2)--(STR6), not the sampled values.

Exact code/test/calibration hashes are recorded in the accompanying
independent audit once frozen. The running order-5 calibration that uses
the earlier uniform-Lambda backend remains a separate result and is not
retroactively attributed to this refinement.

## Dependencies and scope

- SCM proof, `full_cauchy_support_minorants_and_adaptive_global_source_certificates.md`,
  blob `0adbb77f8c0710be778bb1c5fb348eadb143bc0d`, and its independent audit.
- Frozen local engine, `../code/lag_cauchy_local_support_certificate.py`,
  blob `38fe10c51cab7cbf7d18bd3e65a5aa83157622b6`, audit
  `d1649847394fc8a45fbf513b0f0e9f4d8e236e17`.
- PCT complete C1 wrapper,
  `../code/lag_cauchy_piecewise_time_support_certificate.py`,
  blob `f73572c65751adf52bcf097202ca2db44beba5b1`, and its audit
  `d16d49c10502e982a446cfa9c7c99ffe1fbe5df1`.
- The original four-leaf numerical refinement probe is
  `../results/lag_fixed_support_remainder_probe.json`. The complete
  original order-3 payload remains compressed separately under results/raw.

All finite-mark-library/Hilbert-factor and temporal/velocity-complexity
limitations remain in force. Sharpening a certificate does not remove
any of those mathematical gates.
