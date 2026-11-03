# Independent audit of the hybrid spatial-copy entropy balance

Date: 2026-11-03. Auditor: /root/communication.
Audited HCE: pairing_hybrid_copy_entropy_balance_and_sign_calibration.md,
blob a3f36f9438273c1a64a6e7f60f67283ddb030117.
Verdict: NO_GAP_FOUND in the stated auxiliary scope. Its sign calibration
deliberately omits the sharp original-profile fidelity premise and does
not refute a theorem using that premise.

## HCA1. Scope and dependencies checked

HCE was read completely, after full reads of HGT, NIB, FBP, MC and the
original EWR identity. The HGT audit is recorded separately in
communication_audit_rare_gap_hybrid_chart_transfer.md,
blob 056a728cce033d654bdb58edd994006a5202bb63.

The inherited positive-horizon spatial-copy continuity and the signed
spatial-cutoff limit are those of LVM/EWR. The following reconstruction
does not replace locally paid copied velocity moments by nonexistent
global first moments when sigma<=1.

## HCA2. Nonconservative perspective chain and true source atoms

For copied color densities p0,p1, put p=p0+p1, q=p1 and b=q/p.
The perspective F=p1^2/(p0+p1) has derivatives

    F_0=-b^2,       F_1=2b-b^2,

both bounded in absolute value by one. The colorwise balance is
D p_i+partial_y N_i=s_i, with D=partial_t-partial_h. Direct differentiation
at positive p gives

    D(b^2 p)+partial_y(2b N1-b^2 N)
             =2(partial_y b)(N1-bN)+2b s1-b^2(s0+s1).

The coefficient of the flux correction has the stated positive sign.
For each strictly positive copied horizon, the spatial smoothing and
LVM transport bounds permit the local BV-time chain rule. Positive
denominator regularization supplies the continuous perspective extension
at zero mass. For the singular-continuous source part one uses the precise
continuous BV representative, as HCE specifies.

At a time atom, evaluating a posterior on only one arbitrarily chosen
side would give an incorrect source entropy. Integrating the gradient
along the actual nonnegative segment joining the two copied color
traces gives exactly the finite difference of F. The bound on its
gradient pays that difference by the sum of the two actual color-source
variations. This verifies HCE3--5 with the true atom faces retained.

The added Q_N channel moves only velocity and preserves the immutable
color. Its arrival and departure have identical physical position, so
its colorwise spatial source is exactly zero before copying. The same
holds for the original physical velocity row. The rare trim/return
and genuine-death measures remain genuine spatial sources.

## HCA3. Four faces, uniform source correction, and transfer

Because D exp[-a0(t+h)]=0, integration of the exact balance gives

    W_bar=B_w(E_bar)-integral w dS_E.

The sign of the source correction is negative. All four physical/copied
faces are retained. Integrating w in h costs at most 1/a0, so source
variation gives a bound with no inverse lower-copy-horizon factor.

The hybrid's spatial source differs from the full alive law only by
the missing population's source. HGT's positive decomposition has
variation at most 2N epsilon_N. The full alive law's colorwise spatial
source is its genuine negative death measure. Thus

    |q0|+|q1|<=C/K+2N epsilon_N.

No m_N term is needed in this particular bound because the excess
velocity-source spatial cancellation is exact.

The same perspective derivatives prove the static variation-Lipschitz
estimate for two unnormalized color laws, including after one common
positive copy. Path-law conditioning, genuine death and the rare missing
population give a uniform information discrepancy
O(delta_N+1/K+epsilon_N). Applying the actual four faces and the paid
source correction proves HCE11. This comparison concerns whole signed
currents after their prescribed spatial-cutoff limits. It does not bound
a local absolute covariance integrand.

Consequently an original EWR necessary positive lower bound survives the
hybrid approximation in the stated order of parameters. A small source
clock by itself cannot turn that necessary current into a favorable
nonpositive quantity.

## HCA4. The actual stable sign calibration reconstructs

For the constant symmetric stable velocity law with characteristic
exponent A0|xi|^sigma, its integrated velocity has exponent
A0 t^(1+sigma)|xi|^sigma/(1+sigma). Adding the independent reflected
copy spatial coordinate gives

    theta(t,h)=[A0 t^(1+sigma)+A h^(1+sigma)]/(1+sigma).

The spatial sign of the reflected copy does not alter this symmetric
stable law. Balanced anchors at -d and d therefore give
E_X(t,h)=F_d(theta(t,h)).

Strict decrease of F_d is justified by conditional variance under an
additional stable convolution: for any strictly positive added time,
the transition density is positive, so equality would force the
nonconstant smaller-noise posterior to be constant on every conditional
support. The zero-noise value is 1/2 and the two-color mean-square lower
bound is 1/4. Continuity at zero uses the two distinct anchors and noise
convergence to zero; at positive times it follows from the convolution
densities.

On a square of physical and copied horizons, the exact four faces group
as

    integral_0^T exp(-a0 u)[E(u,0)-E(0,u)]du
      +exp(-a0 T) integral_0^T exp(-a0 u)
                                      [E(T,u)-E(u,T)]du.

For A>A0, both theta comparisons make the brackets nonnegative and
strictly positive away from the relevant endpoints. The complete current
is therefore positive. Reversing the amplitude inequality reverses the
sign; equal amplitudes give zero by exchange symmetry. Boundedness and
continuity justify passage from strictly positive h0 to the h0=0 face,
and preserve each nonzero sign for sufficiently small positive h0.

This is an actual full stable row with the original positive lower floor.
It is an appropriate countertest to a claimed sign deduced solely from
small source variation or from placing most current mass after frequent
sources. It is not a sharp-failure calibration: its profile-fidelity
energy does not tend to zero.

## HCA5. Remaining interface is correctly retained

HGT compares original-threshold/RHF chart currents; HCE compares copied
posterior currents. Their own complete limits can each be controlled,
but this is not an equality of the two local integrands. A successful
favorable estimate still must insert the original sharp-profile
fidelity at a concrete point and account for the physical-to-copy
posterior and threshold-gauge terms. HCE makes no unproved identification
of those objects.

Frozen primary dependencies used here: EWR
eef042befe06f2fde5a5e206bba7b154bb39a08b; LVM
40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878; NIB
04b48a7b0b0181166032b649127b8db50910bbad; HGT
038f85d9f5412a958d99e8f9310c53f8ec7eed3c.
