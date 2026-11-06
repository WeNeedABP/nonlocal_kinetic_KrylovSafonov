# Reconstruction of the standard unrevealed future-copy balance

Date: 2026-10-27. Reviewer: `/root/actual_evolution`.
Candidate: `standard_unrevealed_future_copy_balance_20261027a.md`, frozen
`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.

The recorded version updates the near-constant theorem reference and its NCA
labels; its mathematical content is unchanged from the first reviewed version.

Verdict: **NO_GAP_FOUND in SFC1--SFC4 within the stated auxiliary scope.**
This is a separate written reconstruction with shared LCB development: the
reviewer supplied the general live-color identity before SFC. It is not formal
verification or a full-target audit.

## SFCA1. Check both singular boundary terms

For the reflected slope integral
`N_h=A int_0^h (w ->(-r w,w))_#nu dw`, differentiation in h gives
`S_h=A(D_-h)_#nu`. Distributional transport acts by minus the test derivative.
On the support, `v.grad_x Phi(-r w,w)=-partial_r Phi(-r w,w)`. Therefore
transport of N_h gives the r=h endpoint minus the r=0 endpoint. Adding the
auxiliary derivative gives exactly `2 S_h-A(D_0)_#nu`.

The Fourier check agrees. If
`Psi_h=A c int_0^h |eta-r xi|^sigma dr`, then

    xi.grad_eta Psi_h=A c (|eta|^sigma-|eta-h xi|^sigma).

Consequently `v.grad_x k_h=(L_(S_h)-A L_0)k_h` and
`partial_h k_h=L_(S_h)k_h`. These prove both equations SFC1.2 and the reflected
free-kinetic kernel equation with its correct transport sign. The calculation
works distributionally also below order one, without differentiability of the
symbol at its zero set or a first noise moment.

## SFCA2. Verify the posterior cancellation

For the fixed-prior perspective, `E_h=-D_S`. For the actual live color the
compatible plus-h equation is

    E_t+E_h=T_K-2 D_S+A D_v+2C_K+2S_g.

The old-posterior current of an additive vertical coefficient A is
`T_A=-A D_v`, hence `T_K+A D_v=T_(K-A)`. Subtracting twice E_h gives precisely

    E_t-E_h=T_(K-A)+2C_K+2S_g.

The cross term uses FULL K, since it is the actual product-rule energy term.
No extra insertion or reference term is omitted. Integrating this operator
over a rectangle gives the two physical-time edges and the two horizon edges
with the signs in SFC3.2.

The same score estimates used in the independently reviewed NCA statement pay
the cross/source terms by `C sqrt(H T A_F)+2 H G`. A continuous color has the
h=0 trace `E F^2`; positive-horizon cutoff removal and actual-law hypotheses
are those already retained in NCA/LCB.

## SFCA3. Copy and endpoint scope

The full copy is the additive kinetic stable kernel, spatially reflected. Its
dyadic band is exactly a positive slope interval, so ISS's verified additive
source application and shear/dilation argument supply its relative derivatives,
polynomial shift ratio, and bounded band score. The full passive positive
estimate therefore transfers with `gamma=sigma/(2d+3sigma+2)`. The preceding
actual near-constant absolute-current argument transfers as well.

An equivalent interpretation clarifies the physical meaning: apply the
invertible output shear `(o_x,o_v)->(o_x+h o_v,o_v)` to this observation. Its
noise then has the same joint law as a free FORWARD kinetic stable increment
over h, by reversing the deterministic jump-time parameter inside the slope
integral. Thus SFC uses the complete unrevealed reference transition law; it
is not a Gaussian-covariance observation or an assertion about a state-dependent
heat kernel.

The exact balance does not itself bound the mixed residual. Near-constant
branches remain different from their order-one-variance mixture, and a local
exit remains a genuine boundary contribution. SFC states these limitations.
