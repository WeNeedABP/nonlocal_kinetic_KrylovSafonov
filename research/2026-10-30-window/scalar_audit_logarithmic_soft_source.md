# Independent audit of logarithmic soft-source growth

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
Reviewed source: `current_logarithmic_soft_source_countertest.md` (LSG),
git-blob hash `4f4b949630f9f5d0cbb5dd80f61f242306109d10`.
Verdict: NO_GAP_FOUND for the explicitly stated one-branch finite-horizon
diagnostic. This does not check an ancient two-anchor counterexample;
LSG explicitly does not supply one.

## ALS1. Positive bump and sharp upper modulus

The disjoint periodized supports give the exact amplitude bound A_r and
global Lipschitz bound A_r C_phi/r, including points in different periods.
For 0<alpha=r<1, `min(1,u)<=u^alpha` gives the displayed global alpha
seminorm, since A_r(C_phi/r)^alpha=1. Convolution with the probability
stable semigroup preserves it. Independence of x gives the same bound
in the normalized same-time kinetic metric, whose velocity component
dominates the velocity distance. The near-unit amplitude A_r tends to
one; it is not silently replaced by an O(alpha) amplitude as in RSG.

Starting the real velocity uniformly on one period makes its projection
on the torus Haar under the original additive law. The mean of the
positive bump is between fixed multiples of r. Its backward caloric
representation is a true bounded martingale on this finite horizon.
Its terminal second moment and hence original jump energy are O(r).
Initial phase moments are fixed. None of these facts yields a second
initial spatial anchor or an ancient extension.

## ALS2. Logarithmic generator budget

Because the real even bump has strictly positive integral, its real-line
Fourier transform is real and positive on a fixed neighborhood of zero.
Thus ghat_r(n)>=c A_r r for |n|r<=zeta. There are order log(1/r) geometric
frequencies B^(J+j) in this range, and B^sigma>2 makes their chosen
heat-time intervals disjoint. Each interval has length
1/(b c_sigma n_j^sigma), cancelling its generator Fourier multiplier.
Since every Fourier coefficient is bounded by the Haar L1 norm, the sum
gives c r log(1/r) with a fixed positive constant.

The smooth compact bump has arbitrary Fourier decay. Summation at mesh
r gives the uniform Wiener estimates

    sum |ghat_r(n)|<=C A_r,
    sum |n|^sigma |ghat_r(n)|<=C A_r r^(-sigma).

The n=0 term and both frequency tails are included; no uniform velocity
frequency cutoff has been imposed. The second derivative contraction
of the stable semigroup also gives the displayed bound
|D_w U|<=C A_r r^(-2) min(1,w^2).

## ALS3. Quantitative actual soft-law transfer

Here alpha L=r*r^(-8)=r^(-7), so the soft argument is bounded by
C A_r r^5. It is strictly unsaturated for every state, time and nonzero
mark once r is small. Therefore the EXACT soft row is

    q_r=m-a r^7 D_w U/m0(w),
    ||q_r-m||_infinity<=theta_r=C A_r r^5.

It lies in [lambda,Lambda] for small r because m is strictly inside that
fixed interval. Its continuous-state compact-test generator is obtained
by the stated finite-annulus construction. Uniform small-mark errors and
stable tightness identify the intended q_r in any actual limit.

For a scalar reference m, the symbol discrepancy is at most
theta_r c_sigma |eta|^sigma. The elementary scalar special case of LFC
integrates this against exp(-m c_sigma t|eta|^sigma), giving exactly
theta_r/m as a uniform characteristic difference. No small Fourier
contraction parameter beyond the scalar baseline is needed. Both laws
have the same initial probability. Absolute Fourier summability then
pays every periodic test with its Wiener norm.

For F_(j,s)=exp(-i n_j v)L0 P_s^b g_r, multiplying by the exponential
only shifts Fourier indices. Its Wiener norm is therefore at most
C A_r r^(-sigma). The inequality

    E_q |L0P_s^b g_r|
       >= |E_q F_(j,s)|
       >= |int F_(j,s)dHaar|-C theta_r A_r r^(-sigma)

is exact. Evaluating the actual law at physical time T-s and summing the
disjoint intervals pays the total error by their total length, at most T,
not by the number of intervals. Hence the error is O(r^(5-sigma))=o(r).
This validates the explicit choice L=r^(-8); it does not rely on an
unquantified limit with fixed terminal data.

## ALS4. Source variation and energy are both paid on the actual law

The backward heat equation gives partial_t U=-b L0 U. Paired integration
of the exact soft row gives

    (partial_t+L_q)U
       =(m-b)L0 U-(a r^7/2)int (D_w U)^2/m0(w)nu(dw).

The second term has magnitude at most C r^7 A_r^2 r^(-4)=C r^3.
The integrable majorant is a constant times m0 nu, so the coefficient
integral is finite and continuous for each r. The reverse triangle
inequality and the preceding actual-law generator lower bound give
source variation at least c r log(1/r). Since log L=8log(1/r), the
claimed c alpha log L follows. Clipping is inactive. The pointwise
inequality int|D_w U|nu>=2|L0 U| also gives the same curvature lower bound.

For the jump energy, the identity
Gamma_1 U=L0(U^2)-2U L0 U and the convolution inequality for weighted
Fourier coefficients give Wiener norm at most C A_r^2 r^(-sigma).
The exact Haar identity is

    int_0^T int Gamma_1 U dHaar dt
       =b^(-1)(||g_r||_2^2-||P_T^b g_r||_2^2)<=C r.

Applying the quantitative Fourier transfer and q_r<=Lambda proves the
actual q_r energy is O(r). The same comparison for U proves only the
stated deterministic-time mean bound. It does not upgrade it to an
arbitrary stopping-time bound. TSC gives a separate actual hard-sign law
whose O(r) curvature follows from its nonnegative supermartingale deficit
and initial mean O(r); that budget is not assigned to the soft law.

## ALS5. Exact consequence

LSG rules out a universal alpha B(L), B(L)=o(log L), bound for source
TOTAL VARIATION or absolute curvature from the listed one-branch inputs.
It closes the particular quantitative possibility left by RSG's
square-root lacunary growth. It does not rule out signed cancellation,
an optional-deficit estimate, or an estimate using the full ancient and
two-spatial-anchor hypotheses. Those distinctions are correctly retained
in the source and must remain in any summary.
