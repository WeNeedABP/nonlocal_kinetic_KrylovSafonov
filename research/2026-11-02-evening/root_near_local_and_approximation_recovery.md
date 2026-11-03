# Recovery audit: the inherited near-local theorem and classical realization

Date: 2026-11-02. Author: `/root`.
Status: independent reconstruction of the listed repository interfaces;
no new all-order theorem. The cited local diffusion results remain external
inputs, and this note does not purport to reprove their entire paper.

The current overview initially omitted a stronger inherited proper-order
result. This note corrects that omission and records why the two-sided
classical approximation used by the ongoing martingale reduction is
legitimate. Written audits are not formal verification.

## NRA1. Exact sources and recovered conclusion

The following sources were read at main `3d013830d01f6ebde6a781625e67bdf9b7cb972c`:

| Source | Git blob |
|---|---|
| `near_local_exact_target_corollary_20261026b.md` (NTC) | `bb2b49a6f8421da2b1f8f40affb84e95fa748009` |
| `near_local_weighted_holder_blowup_20261026b.md` (NLB) | `2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879` |
| `local_kinetic_viscosity_pucci_bridge_20261026b.md` (VP) | `04ffb067a9eeee263f6c70ec7e6af0c090d9b868` |
| `local_viscosity_pucci_bridge_independent_audit_20261026b.md` | `b5b2c693f0253a75cc2defeb93b073b84b429ae0` |
| `nonlocal_jensen_uniform_residual_20261026b.md` (JSR) | `9c63ba6f8b53bc2c04584a7c1f2e65d29cfbdc38` |
| `semiconcave_nonlocal_positive_residual_20261026b.md` (SNR) | `594a4db14327feba93ed9ff74de82388c22f8c84` |
| `two_sided_classical_viscosity_approximation_20261027a.md` (TVA) | `4ea38731d3b7478b40173aba2bde5e2674200c79` |
| `two_sided_approximation_receiving_compacts_20261027a.md` (TRC) | `2d24c74775559c122ae5a6a56065a4d7b00a1d0d` |

For each fixed `d,lambda,Lambda`, NTC establishes the EXACT saved estimate
for every `s_bar<s<1`, for a structural but nonexplicit `s_bar<1`.
It imposes no new regularity or symmetry on the original row. This is a
proper partial resolution, distinct from earlier theorems under extra
adjoint-weight or reversibility assumptions.

The source of VP's local diffusion estimates is Hao--Zhang,
<https://arxiv.org/html/2609.15534v1>. Root also inspected that primary
source in this window. Its equation is local and second order. VP supplies
the additional continuous-viscosity and one-sided-time bridge; neither
that source nor VP directly supplies the unrestricted nonlocal result.

## NRA2. The fixed-exponent blowup has its own compactness

NLB fixes `0<alpha<min(1,alpha_0)` BEFORE choosing orders `sigma_n -> 2`.
Each classical solution has a finite weighted alpha seminorm. Choosing
a pair at least half maximizing that seminorm, and dividing by its
actual oscillation, yields the uniform rescaled bound

    |u_n(z)-u_n(z')| <= C d_(sigma_n)(z,z')^alpha

on expanding backward kinetic balls. Thus local compactness comes from
the selected seminorm itself, not from a regularity estimate that the
argument is trying to prove. The argument would not justify replacing
this fixed alpha by an exponent tending to zero.

The normalization keeps a nonzero unit-distance increment. Its source
tends to zero. The exterior amplitude may grow like `A_n^(-1)`, but the
outer tail is bounded by

    C(2-sigma_n) M_n^(-1) R_n^(alpha-sigma_n) -> 0.

This explicit tail calculation is essential. Local second differences
then tend, on test functions, to angular elliptic matrix extremals
contained between the local Pucci extremals with constants
`|S^(d-1)| lambda/(2d)` and `|S^(d-1)| Lambda/(2d)`.
The latest NLB also pays essential-norm representatives and a.e.
equations before making the contact-point passage.

VP's one-sided-time argument is required: a symmetric-cylinder theorem
alone would not imply the ancient capped Liouville premise. Its source
processes only move forward in deterministic time. Moving the earliest
source backward by a fixed structural amount and then shrinking an
arbitrarily small earlier margin leaves the relevant probabilities
unchanged. The oscillation estimate therefore iterates at one anchored
earliest time. Reflection converts that statement to the ancient
forward-parabolic Pucci class. Root found no gap in these stated
additional interfaces, conditional on the explicitly named diffusion
and geometric source results.

NTC's final rescaling uses `rho=1/16` and
`a=(2-sigma)rho^sigma`, with space scale `a rho`, time scale `a`, and
velocity scale `rho`. This places the entire required equation box
inside the original domain, retains all exterior velocities, and gives
exactly the normalized coefficient `(2-sigma)`. Kinetic alpha regularity
converts to Euclidean exponent `alpha/(1+sigma)`, or the smaller uniform
exponent `alpha/3`. Constants may depend on the fixed original order.

## NRA3. Why the one-sided smoothing error really is uniform

For a semiconcave lower supersolution of `TW+M^-W<=H`, write
`F(a)=Lambda a-(Lambda-lambda)a_+`. Under ordinary positive convolution,
the Jensen defect is EXACTLY

    F(E a)-E F(a)
       =(Lambda-lambda)[E a_+-(E a)_+] >= 0.

Semiconcavity bounds this positive defect by `C|w|^2` at small jumps,
even if negative second differences have large cusps. On bounded
increment annuli local Lipschitz continuity bounds it by `C_R delta`;
boundedness pays the large-jump tail. Splitting successively at small
`r`, large `R`, and then letting the mollifier radius `delta` decrease
proves compact-uniform vanishing. The transport commutator is `O(delta)`.
SNR's locally integrable Hessian-measure estimate justifies the prior
convolution and Fubini. Thus JSR correctly replaces SNR6's obsolete
negative claim about uniform residual convergence.

The left-invariant whole-velocity envelope is important. Its shift
`(a,b,c) o (t,x,v)=(a+t,b+x+tc,c+v)` preserves both transport and
velocity increments, while its admissible time/space shifts do not grow
with the absolute receiving velocity. Restricting the envelope to a
bounded velocity set would not give the required exterior comparison.

## NRA4. TVA constructs one new equation, with the exact original bounds

The two separate JSR approximations are ordered smooth barriers after
constant shifts and a common compact phase patch. The receiver tail
payment is `C M R^(-sigma)`; an affine-time correction absorbs it and
the finite-jump extremal approximation error.

TVA keeps a full isotropic stable baseline and regularizes only its
finite-intensity nonlinear remainder. With `p_eta(r)=r beta(r/eta)`,
the two smooth remainder operators are increasing in each receiving
second difference. Mixing them by a smooth value-dependent weight
`theta(z,w)` equal to one at the lower barrier and zero at the upper
barrier makes those barriers sub- and supersolutions of ONE equation.
The realized row is

    lambda+(Lambda-lambda)1_(|j|>epsilon)
      [theta beta(delta_j w/eta)+(1-theta)beta(-delta_j w/eta)].

The two beta terms cannot be simultaneously nonzero. Therefore the
row itself stays in `[lambda,Lambda]` and is increment even, although
derivatives of the smooth nonlinearity may have larger bounds.

In free-transport coordinates the stable baseline is an explicit
translation-invariant convolution evolution commuting with phase
derivatives. The capped finite-intensity remainder is globally
Lipschitz. Picard iteration, comparison, and induction on derivatives
give a global smooth solution between the barriers; the scalar cap is
then inactive. The prescribed source remains bounded by H on the good
equation neighborhood. This does not assume classical regularity for
a generic kinetic Isaacs equation.

TRC independently prescribes the receiving compact where approximation
is requested. Choosing the common cutoff to contain it does not enlarge
the good equation region. Exhaustion and the common global bound then
give the weighted receiver-tail convergence needed later by MRP.
Root found no gap in these fixed-order interfaces.

## NRA5. Exact limit of the recovered result

TVA transfers a fixed-order classical estimate to the continuous
viscosity class, and with the saved fixed-order blowup it makes the
set of good orders open. Openness, even together with the proper
near-two interval, does NOT show that this set reaches every positive
order. At a lower endpoint the available exponent or constants could
degenerate. No quantitative exclusion of that possibility was found.

The target for arbitrary fixed orders below the inherited near-local
band remains unresolved. The active current/pressure research is
therefore still necessary; the near-local result is retained as a
strong established partial conclusion, not claimed as new progress.
