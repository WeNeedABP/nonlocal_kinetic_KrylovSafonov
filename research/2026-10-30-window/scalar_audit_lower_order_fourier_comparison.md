# Independent reconstruction of the lower-order Fourier comparison

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

CANDIDATE_VERSION: LFC, `current_lower_order_fourier_comparison.md`,
git blob `3636fc9cb6fa1fcdc1b0598c334e32c7531ee0f7`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent separate-agent analytic
reconstruction. The complete LFC, BCS, CFU, RCG and RSH sources were read.
No formal proof checker was used. The proof below independently checks
the contraction/forcing calculation, and also verifies the proposed
normalized reciprocal plane-wave substitution. It does not independently
reprove BCS's spatial L2 theorem or the original classical-law interface.

SCOPE_CHECKED_AND_NOT_CHECKED: existing-law Fourier comparison, all-frequency
uniformity, lower-order and expected rare-event terms, conditional use,
fixed-test distributional density transfer, and the reciprocal symbol
scaling. No actual-law existence, arbitrary conditional restart/pasting,
uniform total variation, or fixed-error occupation density is inferred.

VERDICT: NO_GAP_FOUND in this scope. The moving-frequency exceptional-time
issue is explicitly resolved in the frozen version by requiring one
full-time-measure set on which the expected estimate holds at ALL
frequencies, or an appropriate continuous-symbol dense-core extension.

## ALF1. The exact frequency identity and its sign

Fix terminal (t,xi,eta), write eta_h=eta+h xi, and

    P(h)=exp[-a0 c_sigma int_0^h |eta_r|^sigma dr].

The backward plane wave P(t-s) exp(i[xi.X_s+eta_(t-s).V_s])
has explicit-time derivative cancelling v.grad_x. Its scalar stable
part cancels the remaining damping derivative. Multiplication by the
coefficient Fourier mode exp(i q.z) shifts the characteristic argument
to (xi+q_x,eta_(t-s)+q_v), while its centered collision symbol is
cos(eta_(t-s).w)-1 BEFORE that shift.

Thus the operator B and its sign in LFC2.1--3 are correct. In BCS's
alternative convention the factor 1-cos is positive and the equation
has a minus sign; the two formulations agree. No Fourier coefficient
of the physical law, or of the perturbation, is presumed positive.

The identity H_s=X_s+(t-s)V_s, dH_s=(t-s)dV_s, is a direct way to
apply the bounded exponential formula without assuming a first
velocity moment. The displayed symbol and drift hypotheses make the
remaining drift integrable. The initial terms cancel because the
two laws have exactly the same initial phase probability.

## ALF2. Reconstructing the uniform contraction and source payment

Total variation of the per-mark Fourier measure gives

    |B_s F(xi,eta)|<=b0 c_sigma |eta|^sigma ||F||_infinity.

Since P'(h)=-a0 c_sigma |eta_h|^sigma P(h),

    int_0^t P(h)|eta_h|^sigma dh
                  =(1-P(t))/(a0 c_sigma).

Consequently ||T_a||<=b0/a0<1 on bounded measurable functions of
ALL time and phase-frequency variables. Arbitrary measurable time/mark
dependence of the Fourier measure does not change this calculation.

For 0<tau<sigma, Holder with measure P(h)dh yields

    int_0^t P(h)|eta_h|^tau dh
       <=[int_0^t P(h)|eta_h|^sigma dh]^(tau/sigma)
                         [int_0^t P(h)dh]^(1-tau/sigma)
       <=(a0 c_sigma)^(-tau/sigma)t^(1-tau/sigma).

This is uniform even when xi and eta are arbitrarily large or the
affine frequency crosses zero. The constant forcing costs epsilon T;
the top-order expected term costs vartheta/(a0 c_sigma). Tau=0 gives
the stated 2 epsilon T convention.

Subtracting the two ACTUAL characteristic identities gives
D=T_a D+E_r. The boundedness |D|<=2 permits direct rearrangement and
proves the exact numerator and denominator of LFC1.7. No abstract
Fourier equation is being mistaken for a probability law.

The expected rare-event version is also correct: absolute value of
the expectation of an event-supported symbol is at most its pointwise
symbol bound times the event probability. It requires a uniform
probability bound at the relevant deterministic times, under the
conditional law actually used in the application.

## ALF3. Conditional laws and the Lq limit

The bound is uniform over initial probability laws and over all
reference Fourier data satisfying a0,b0. Hence conditioning on a
past event of arbitrarily small positive probability causes no loss
WHEN its own actual characteristics satisfy the same remainder bound
and a matching reference law is supplied. It is not permission to
condition on future survival without rechecking characteristics.

For a fixed smooth compact spatial-time test, Fourier inversion uses
only eta=0 and its finite spatial Fourier L1 norm. Therefore if the
symbol errors vanish, its actual and reference occupation expectations
differ by o(1). Uniform reference Lq control gives

    |int f dmu_actual,n|<=C||f||_(Lq')+o(1).

After the actual distributional limit, Lq duality identifies its
density and preserves the same norm bound. Smooth compact tests are
sufficient for this identification. Neither a pointwise coefficient
limit nor convergence in total variation is required.

The order is essential: the test is fixed, and the small symbol error
vanishes in the INNER physical-scale limit. For a nonzero fixed error,
the all-frequency characteristic bound alone does not give occupation
L2 or total variation.

## ALF4. Independent reciprocal-symbol scaling check

In RCG4, a bounded Lipschitz reciprocal test g obeys the exact full
generator comparison

    |(L_rec-L_lin)g|
         <=C_K[A+A^(1-sigma/2)B^(sigma/2)],
    A=||g||_infinity, B=Lip(g),

on the live compact positive reciprocal cone. This includes the full
receiving tail and the reciprocal pole. It compares receiving values
before the nonlinear mark substitution and so requires no derivative
or Sobolev regularity of the mark profile. Its PV convention and
truncation drift are part of L_rec; they are not removed for this check.

Normalize by physical kinetic scale ell: reciprocal clock time has
factor ell^sigma and reciprocal velocity has factor ell. A normalized
velocity plane wave exp(i eta z) is g(r)=exp(i eta(r-r0)/ell).
Hence A=1 and B=|eta|/ell, and

    |R_ell exp(i eta z)|
       <=C_K[ell^sigma+ell^(sigma/2)|eta|^(sigma/2)].

The spatial phase exp(i xi y) is unchanged by a reciprocal velocity
jump and has modulus one. Therefore the same bound holds for the full
phase plane wave and contains NO xi term. For ell<=1 it is exactly
LFC with tau=sigma/2, epsilon=C_K ell^(sigma/2), vartheta=0.

If the reciprocal prefix is actually pasted with the supplied target
law after cone exit, its remainder is zero there. The pre-exit estimate
then applies globally to that pasted law. Existence and measurability
of this paste remain an application interface, not a consequence of
the analytic inequality.

## ALF5. The moving planar test does not spoil fixed-test convergence

RSH's exact normalized planar map is

    u'=v0 u+ell y,       y'=-y/v0,
    |Jacobian|=1.

For a fixed smooth compact original spatial-time test phi(u,y), its
image is

    phi_ell'(u',y')=phi(u'/v0+ell y',-v0 y').

With v0 in a fixed compact positive cone, these functions have common
compact support and uniformly bounded first two derivatives in y':

    partial_(y')=ell partial_u-v0 partial_y.

Their time-integrated spatial Fourier L1 norms are therefore uniformly
bounded. For example, integrate by parts twice for |xi|>=1 and use
the L1 norm for |xi|<=1. LFC's O(ell^(sigma/2)) error consequently
still tends to zero for this ell-dependent transformed test.

On the original prefix, du=R du' with R<=1/v_-. A nonnegative test's
stopped occupation is bounded by the full pasted reciprocal occupation
times this fixed factor. The unit planar Jacobian preserves its L2 norm.
The original cone-exit probability is a separate stable-maximal estimate;
adding that already justified error does not require a TV comparison.

These checks support the proposed reciprocal INNER-limit local L2
transfer for arbitrary bounded Borel principal mark profiles. The full
classical theorem still requires its explicit supplied Fourier class,
original-test realization, past-conditioned estimates and both limits.
