# Scoped audit of GCC35 v2

20 November 2026. Auditor: `/root/envelope`.

Candidate: `notes/original_gauge_invariant_colour_current_and_interface_flux.md`, exact Git blob `180b94743104e3efdf95db3925e538e8b6c79ee4`.
The first circulated blob `653d4b2e97273547bc2f6b2894b74f37e2911945` is preserved at `provenance/original_versions/original_gauge_invariant_colour_current_653d4b2e.md`.

**Outcome: NO_GAP_FOUND in v2's declared local/finite-carrier scope.** This audit identified the need to separate a local unweighted cofactor density from the finite source measure used to define a full nonlocal adjoint. V2 makes that distinction explicitly. The theorem remains an auxiliary current/commutator result, not a closure of the target.

## 1. Local cofactor current and its gauge

Under the paid finite-stage LSS full-phase regularization, the envelope is locally C1,1 in phase and locally Lipschitz in time. The Hessian determinant/current identity follows by smooth approximation, the divergence-free cofactor identity, and strong local convergence of the bounded phase Hessians. The determinant density is zero a.e. on a noncontact face. Consequently the actual plateau label has zero material derivative on the determinant carrier.

Multiplying the uncoloured current by that smooth actual label gives

    Y(ell m)=divdiv(ell M)-2div(M grad ell)+M:D^2 ell.

The two extension terms are real; ordinary derivative vanishing on m does not remove a matrix on a face. Adding `C_1(t,eta) cof D^2 Gamma` changes the displayed three terms by

    divdiv(ell A)-2div(A grad ell)+A:D^2 ell
      =ell divdiv A=0.

Thus the claimed gauge cancellation is exact, including its sign. It does not separately annul any individual entropy or diffusion term.

## 2. Same-original-row defect commutator

Section 3 is now correctly formulated for an actual finite compact-normal source prior or an explicit compact physical source restriction. All its cutoff and normal-boundary currents are included in D. The full adjoint is paired against the original generator on this finite source measure; no unknown outside source is added, and every receiver mark remains.

For the local smooth tests under discussion, multiplication by the actual plateau is legitimate on the classical neighborhood. Equivalently the finite-source pairing is defined directly from the material derivative near the source support and the bounded full receiving values; this does not require smoothing Borel-only exterior values.

Direct expansion gives

    <D_ell-ell D,phi>
      =integral m[phi L_k ell+Gamma_k(ell,phi)],

because the material product term is `m Yell=0`. The sign is positive in this convention. Cauchy--Schwarz on the ORIGINAL complete mark measure gives the square-root term in (G9); the `phi L ell` term is O(alpha). Both use the same birth budget and actual source mass.

For an entropy with zero binary endpoint values, `H_0(ell)m=0` and its material derivative on the source carrier is zero. The remaining adjoint pairing consists only of the receiver `H_0(ell_receiver)phi_receiver`. Its absolute value is bounded by a constant times the plateau increment and is therefore O(alpha). This proves (G10). None of these estimates bounds the uncoloured defect itself as a measure or transfers the result to PMC's different canonical carrier.

## 3. Pure-branch interface and its signed source

The branch calculation is conditional on the explicitly stated common legal pure branches and their source identities. With

    Phi=max(Phi_0,Phi_1-delta eta),
    a=(Phi_1-Phi_0)/delta,
    R_i=C-D Phi_i,

the exact identities are

    grad_p a=(Z_1-Z_0)/delta,
    D a=(R_0-R_1)/delta.

Thus the switch motion uses the DIFFERENCE of reserves. The parameter-integrated weights satisfy the displayed source and gradient formulas. Applying the normal integration by parts with the actual variable weight `rho w_i` gives

    Y mu_i=divdiv M_i-div b_i+s_i,

with `s_1=Z_1#(rho chi(a)(R_0-R_1)/delta)` and the opposite signed source at `Z_0`. The signs were checked directly by differentiating `phi(t,Z_i)` along the dual transport and integrating `grad_p R_i` by parts. The weight-gradient drift is present.

On a switch patch whose parameter switch lies a fixed distance from both interval endpoints, each branch wins a parameter interval of that length. Integrating its actual reserve on the winning interval gives (G16). This pays the signed transfer in total variation with the stated margin and `1/delta` factor. It gives an O(1) budget, not an O(alpha) estimate.

## Retained obligation

The true original plateau current is invariant under the arbitrary constant cofactor gauge and has a small same-row commutator. Its real signed interface source and its uncoloured kinetic defect remain. Neither the mean-label face extension nor a different smoothed carrier can be substituted into these identities without a new proof.
