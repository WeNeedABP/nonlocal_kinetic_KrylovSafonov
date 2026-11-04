# Independent audit of the upper-core diffusive scale ledger

Date: 2026-11-04. Auditor: /root/core_response.
Source: regularization_upper_core_diffusive_scale_ledger.md (ODS).
Frozen source: 5f3181810a6b43f859860d95a1d8a2bb438e4f04.
Verdict: **NO_GAP_FOUND** in the normalization and displayed
parameter obligations. OEG and UDR were independently audited earlier;
MOC's stated observed-risk-floor input is used here in its declared scope.

## A1. Scaling and starting phases

With kappa=2-sigma, the choices
T=R^(-kappa/3), S=R^(kappa/3) give TS=1.
Consequently y=X-at, v=(V-a)/S, tau=t/T satisfy y'=v.
Conditioning on the common initial velocity a makes both normalized
initial velocities zero while retaining the structural spatial
separation. Averaging the conditional uniform risk floor is legitimate.

I independently checked
N=T/R^sigma=R^(-2(1+sigma)/3), epsilon=N^(-1/2), and
A_N=T S^(-sigma)=epsilon^(-kappa).
The anisotropic physical penalty is the exact pullback of the
normalized Galilean penalty. Its core error is
alpha b A_N(beta epsilon)^kappa=alpha b beta^kappa.
There is no lost shear factor.

## A2. Range and tail signs

The physical AHB gauge grows as T^(1/sigma) times a normalized
moment gauge, giving the displayed L_(N,alpha). One harmless wording
clarification is useful: a normalized shift of size q changes the
kinetic gauge by C(q+q^(1/(1+sigma))), rather than Cq for q<1.
The proof's split at q=R_N>=2 already absorbs the smaller-q term,
so its envelope overshoot estimate and constants are unchanged.

For the actual tail row, replacing its total rate by the upper rate
q_N reverses an inequality if the raw deficit Y is negative.
The added q_N o_F(z) in ODS10 exactly repairs this sign. The receiver
overshoot integral costs alpha N L_(N,alpha), and the time integral
of e^(-q_N tau) cancels N. The initial mark is averaged where
necessary; a pointwise-in-a O(alpha) initialization is not assumed.

The weighted own-law stopping ledger ODS12 therefore has the stated
orders. Removing the exponential weight costs e^(CN); both the true
endpoint and the full curvature clock are accounted for. This is a
new-law derivation, not an unproved decoder likelihood transfer.

## A3. Parameter implications

The normalized bounded-jump law has uniform second moments, so the
receiver-ball tail is R_rec^(-2). OEG's ordered-gap calculation then
gives ODS14, with the larger raw near-bit error dominating the
additional A_N improvement of the curvature term.

For the unobserved route, the same fixed beta must satisfy both
N>=N_*(beta) and the exponential-over-logarithmic error inequality.
Pointwise fixed-beta convergence does not supply that diagonal.

For the observed route, spatial noise at epsilon^3 has variance
epsilon^6, so the one-sided envelope observation price is
b/(N^3D_b). Its smallness restricts log b to order log N, while the
tail estimate would require log b to dominate e^(CN)(1+log N).
These sufficient estimates cannot close at large N. ODS correctly
does not promote that parameter test to an impossibility theorem
for other tail mechanisms or sharper observation estimates.
