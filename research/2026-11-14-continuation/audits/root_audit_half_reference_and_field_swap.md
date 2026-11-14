# Root audit of half-reference absorption and the same-field velocity swap

Date: 2026-11-14 UTC. Reviewer: /root.

Exact sources read in full:

- RHP v1, `../notes/half_reference_subsolution_pays_compensated_field_current.md`,
  Git blob `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`.
- RFS v1, `../notes/reference_field_swap_is_paid_by_native_square_work.md`,
  Git blob `1750efea8807ec9b854825811418703fdaf4d52e`.

Result: **PASS at the displayed auxiliary scopes.** Neither source pays
the remaining terminal reaction or the receiver's spatial transport.
This is a written audit, not formal verification.

## Half-reference potential and compensated field work

The RHP2 lower bound is obtained from the ORIGINAL even row on g psi,
then subtracting the bounded ground potential. For reference radius
R=a^(1/sigma)+|y| small, an inner ball of radius cR has relative Hessian
bound C/R^2, and the complementary full outgoing rate is C R^(-sigma).
Discarding the incoming contribution is legitimate for this lower bound.
For R bounded below the same proof uses a fixed inner radius. This also
checks the low-order regime sigma<1: one must not separate out the natural
drift and estimate it as C/R; the original paired proof avoids that loss.

The ratio p_a/(a K_a) is comparable to R^(-sigma), using both exact
stable kernel bounds. For H_half=tau^(-d/2)sqrt(K_(A tau)(W-v)), its
time and transport derivative is exactly
(sigma+1)p_a/(2 tau K_a). A larger FIXED structural A therefore makes
the half potential bounded below. Since H_half^2=tau^(-d)K_a, the exact
jump product rule gives

    ell_0-c_g=2 ell_half+Gamma_g(sqrt(K_a))/K_a.

Thus V_ref=ell_0+C is nonnegative and pointwise pays the full reference
square-root energy. It contains the COMPLETE physical potential and
lower face; replacing it by the lower face alone is not justified.

For the full-K commutator, multiplying by the actual IRA density cancels
its denominator. The numerator factors as Delta(sqrt K) times
(sqrt K'+sqrt K) Delta B. Young's inequality puts the centered test
square into the first factor and retains BOTH reference convolutions
in the second. Their normalized masses are bounded at V and V+w, so
the remainder is the original full native Gamma_g B. Every large mark
is present. This proves RHP7 without a posterior derivative bound.

For the critical weight, the T-to-t change of variables bounds the
native work by d_j times int_0^H z(tau)exp(-C tau)d tau, which is finite.
It does not introduce the fine logarithm. The separate absolute estimate
has Fisher factor at most C(1+z_f), so its stated square-root error is
also correct. A signed fraction of V_ref must be retained in RHP9;
there is no absolute floor-uniform O(d_j) assertion for the commutator.

The two-copy generator of (B_1-B_0)^2 has the two full jump brackets
with positive forward signs. Integrating the other copy produces the
test r_i E[D|copy_i,F], of magnitude at most r_i, exactly as required
by the centered absorption. The conditional-variance identity RHP14
also checks directly: conditional centering removes the derivative of
b(F), while the fixed-output generator acts only in the hidden phase.
Its potential multiplies (B-b)^2, and its literal birth term uses that
same predictor. The terminal-k term remains with its original sign.

## Full-tail field swap and signed-reaction replacement

For RFS1 divide by g(w)|w-v|^(-d-sigma) and use K_a(y)<=C|y|^(-d).
If |v|>=2|w|+2, the residual v power is |v|^(j-d), bounded for j=0,1
and every d>=1. Otherwise |y|<=C<w> and the fast terminal weight pays
the entire polynomial in w. This establishes both the ordinary and
absolute-reaction kernel dominations uniformly in a, without a velocity
moment hypothesis. The lower original row then converts the resulting
receiver square into the SAME native full Gamma.

The independent Gaussian is only positively averaged. The posterior
does not change under the comparison. At a fixed logarithmic scale,
integrating T first pays the original physical-time work; integration
dz/z gives exactly d_j log(M/z_0). No time-slice Gamma bound is assumed.

Inside the reaction, the I-to-B_V replacement uses the original value
fidelity and the uniform absolute reaction mass. The B_V-to-B_W linear
cross uses Cauchy--Schwarz with that reaction measure, the just-proved
square bound, and its total mass. At each tau the horizon integral is
C sqrt(d_j); the remaining integral d tau/tau gives the displayed
L sqrt(d_j), not a uniform O(sqrt(d_j)). These replacements are therefore
valid at fixed prefixes, and on the stated restricted growing prefixes.

No derivative has been moved by this value swap. In particular
(partial_t+V.grad_x)B(t,X,W) still differs from T_W B by
(V-W).grad_x B. Nor does the full joint linear covariance bound from
KLP-C give a conditional velocity covariance at an exact hidden position.
Those unproved inferences are not needed for either audited result.
