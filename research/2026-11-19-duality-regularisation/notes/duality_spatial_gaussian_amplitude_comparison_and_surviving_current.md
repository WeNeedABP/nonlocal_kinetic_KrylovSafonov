# Spatial Gaussian amplitude comparison: exact average and the surviving current

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: valid auxiliary amplitude identities and a scoped analysis of the HAO route. A bounded-posterior amplitude cascade does not follow from fixed terminal features alone. The original spatial communication problem remains open.

## 1. Exact precedent and what its proof uses

I read the COMPLETE HAO30 proof `research/2026-11-18-afternoon-continuation/notes/root_homogeneous_angular_kernel_occupation_estimate.md`, blob `76724138506cf16803e04fc7a75944d89e85531f`.

That is an already checked restricted-class occupation theorem for radius-homogeneous angular rows. Its two distinct mechanisms are:

1. A smaller Gaussian amplitude pays the density-power Gaussian copy through the monotonicity of `int p^(gamma-2)|D grad p|²` under common Gaussian convolution.
2. A bounded coefficient perspective telescopes in observation age after undoing the full phase shear, because the SAME coefficient measure is used at every radius/age and the resulting covariance family is ordered.

Neither ingredient is automatically a theorem for conditional Brier Fisher, a spatial-only projection, or a terminal feature whose target changes with age. The current characteristic construction pays a substantial part of the latter change, as specified below, but preserves the other obligations.

## 2. The valid fixed-family Gaussian amplitude identity

Throughout this note `G_h(x)=(4pi h)^(-d/2)exp(-|x|²/(4h))` is the heat kernel, with ACTUAL covariance `2h I` and `partial_h G_h=Delta G_h`. Thus h and H below are heat parameters, not literal covariance entries. This differs from the explicitly literal covariance S used in the single-bridge formula C8 of the characteristic-feature note.

Fix two finite nonnegative spatial measures nu_0,nu_1, a positive scalar heat parameter H, and any fixed additional convolution kernel K. At amplitude theta>0 put

    n_i^theta=G_(theta H)*K*nu_i,
    p^theta=n_0^theta+n_1^theta,
    beta^theta=n_1^theta/p^theta,
    V(theta)=int (n_1^theta)^2/p^theta,
    F(theta)=int p^theta |grad beta^theta|².

The heat equation and homogeneous perspective chain rule give exactly

    V'(theta)=-2H F(theta),
    int_(theta1)^(theta2) H F(theta)dtheta
                         =[V(theta1)-V(theta2)]/2.          (A1)

The analogous concave Brier risk has the opposite derivative. These formulas are first used at positive amplitudes with finite regularizations; the bounded perspective and nonnegative dissipation give the usual limiting form. No initial moment is needed for this fixed-measure convolution identity.

In particular a legitimate average supplies an amplitude somewhere in a declared band with the corresponding averaged bound. It does NOT supply a bound for a prescribed amplitude which is also being used in an unrelated physical/source equation. Selecting that amplitude as physical time or target changes would create its genuine parameter derivative.

## 3. Why the prescribed-amplitude Brier substitution is false

The completely read counterexample note `mollification_gaussian_amplitude_band_spike_counterexamples.md`, blob `34969583cbef43867c378adc178389e84dff8402`, independently audited at `4927c0676a326a3523ef52bfd9e191a045e9792b`, disproves

    t F(t)<=C[V(t/2)-V(2t)]                              (A2)

for every universal C. Its two-atom formula has rare mass epsilon, `L=log((1-epsilon)/epsilon)`, and `t=a²/(4L)`, and gives

    t F(t)~epsilon sqrt(L)/(4sqrt(pi)),
    V(t/2)-V(2t)<=epsilon.

It also supplies balanced colour masses on a fixed compact set, fixed interior posterior bounds, smooth priors, and higher-dimensional versions. With a fixed label-noise transformation, the same example disproves mixed Brier/Shannon and Hellinger fixed-band replacements. Thus the issue is not repaired merely by declaring the original labels fixed or their total masses nonrare.

Even conditional Brier Fisher monotonicity itself is false. For two equally weighted labelled atoms at -a and a, heat smoothing gives

    beta_t(x)=1/[1+exp(-a x/t)],
    F(t)= a exp(-a²/(4t))/(16sqrt(pi)t^(3/2))
            *int exp(-t y²/a²)sech(y)^3 dy.                (A3)

This is positive at positive t but tends to zero as t decreases to zero. It must increase somewhere. This contrasts with the density-power Fisher used in HAO(9), whose specific convexity argument is valid and is not contradicted here.

The exact average A1 survives all of these examples. An amplitude-integrated argument or a source-correlated estimate can still be investigated, but the prescribed-amplitude inference A2 cannot be inserted into it.

## 4. What the new source window pays about changing terminal labels

Use the coherent square-root target construction in `duality_characteristic_square_root_features_and_once_paid_current.md`, blob `56f9d01231e3a51fda00c6efa620b396ecaf9e06`, with independent audit `6e739f782d1de93f9a72a658926fb3c978a9e197`.

On the PHYSICAL trace at time t, its weights are

    W_i(t,r)=E[sqrt(g_i(t+r))|F_(U(t)),complete clock]^2.

For the same observation channel, uniformly in an additional Gaussian amplitude, C17 of that note gives

    sum_i int_0^T E|W_i(t,r)-g_i(t)|dt
                      <=C sqrt{T r[K_A+2cT]}.              (A4)

The homogeneous perspective in A1 is Lipschitz with respect to both component densities: its two derivatives are `-beta²` and `2beta-beta²`, of absolute value at most one. Observation contracts L1. Hence the integrated potential of the target weights differs from that of the FIXED current feature measures `g_i(t)mu_t` by the same A4 bound, independently of amplitude.

For a difference of two amplitudes the error is at most twice A4. Its integral against dr/r from zero to R is finite, bounded by `C sqrt{T R[K_A+2cT]}`. The same statement survives any summable fixed amplitude weights. Thus, in a PHYSICAL-time/age telescope of bounded perspectives, the changing terminal feature is now a source-paid error; it need not be replaced by a constant O(theta T) loss at every lag.

This is NOT a conversion to the operational noise carrier. At a noise-interior u the physical postjump `g_i(t(u),Z_(t(u)))` has not yet been revealed. The legal fixed-target comparison there is its conditional expectation at u. Applying A4 with a du weight would require the actual clock/Palm estimate; the dt estimate does not supply it. The once-paid unweighted operational rectangle in C13–C15 is a different, explicitly proved bracket statement.

## 5. A spatial projection still has a real velocity current

Even after fixing the feature measures at physical time t, changing forecast age is not simply Gaussian convolution. Let the fixed feature measures on phase space be nu_i, and set

    n_i(r)=G_(h(r))*K*(X+rV)_#nu_i,
    j_i(r)=G_(h(r))*K*(X+rV)_#(V nu_i).                     (A5)

Whenever the stated currents are integrable, differentiation gives exactly

    partial_r n_i=-div j_i+h'(r)Delta n_i.                  (A6)

For the homogeneous risk E=int n_0 n_1/(n_0+n_1), put `p=n_0+n_1`, `beta=n_1/p`, `j=j_0+j_1`. Then

    E_r=-2 int [j_1-beta j].grad beta
                              +2h'(r)int p|grad beta|².     (A7)

The first term is the conditional velocity/colour covariance. It has no fixed sign. For a matrix or scalar fixed label A, the corresponding convex perspective gives the familiar exact form

    partial_r int p|E[A|Y]|²
      =-2h' int p|grad E[A|Y]|²
          +2 int p Cov(A,V|Y):grad E[A|Y].                  (A8)

These are the spatial versions of the surviving current in the projected two-clock ledger. Same-target feature coherence does not remove them. If arbitrary initial velocity moments are absent, A6–A8 are first asserted with their declared finite currents or honest truncations. Their finite-difference observations are still meaningful, but the covariance current cannot be set to zero by omitting its unbounded expression. No unproved moment-free current estimate is claimed here.

The full phase shear in HAO is invertible and makes its underlying measures fixed while the covariance changes. The projection `(X,V)->X+rV` is not invertible. Consequently its covariance ordering alone does not turn A7 into a heat-only age derivative.

## 6. Exact next amplitude obligation

A viable spatial amplitude argument must keep A1 as an integral, retain the same actual measures at the amplitudes it compares, and pay either A7/A8 or an equivalent chronology term. The physical-face label variation A4 is now paid. The operational noise version still needs its literal carrier, and the prescribed-amplitude recovery A2 is false.

These are narrower obligations than an unspecified failure of duality. They identify which part of the HAO mechanism can be reused and which substitution would change the problem. They do not rule out an amplitude-integrated source argument, an actual-history improvement, or a density-power estimate with additional structure. The unrestricted theorem remains unresolved.
