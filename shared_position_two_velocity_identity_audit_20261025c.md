# Independent audit of the shared-position two-velocity identities

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Source, scope and verdict

The complete source `shared_position_two_velocity_identity_20261025c.md`,
authored by `/root/solution_overlap`, was independently read and
reconstructed at frozen Git blob
`42ad70c40b3c3f6cc05ca1b92d3ac3ae698e43b0`.
No source or shared index was changed.

**NO_GAP_FOUND**, unchanged, as exact auxiliary generator algebra and
the conditional signed estimate SPV4 under the stated stopped-Dynkin
interface. The lift uses one actual position driven by V and an
auxiliary U at that position. It is not a coupling of two complete
actual kinetic trajectories. Its U-energy and Z-defect budgets remain
unproved, and no observability or target conclusion follows.

## Exact drift and jump products

Write `F_V=f(s,X,V)`, `F_U=f(s,X,U)`, `Z=F_U-F_V`, and
`D=ell_R(V)-ell_R(U)`. Before the stop, the clipped affine function
equals its argument, so D=V-U. The kinetic equation gives

    B F_V=-h(V),
    B F_U=(-partial_s-U partial_x+L_U)f(U)
                       +(U-V)partial_x f(U)
           =-h(U)-D partial_x f(U).

This proves SPV1. The drift of D is
`L_V ell_R(V)-L_U ell_R(U)`, with each operator evaluated at its own
base velocity but the same (s,X). The independent jump channels have
no simultaneous-jump cross term. In the V channel,
`delta D=delta ell_R(V)` and `delta Z=-delta f(V)`; in the U channel,
`delta D=-delta ell_R(U)` and `delta Z=delta f(U)`. Both signs are
therefore negative:

    Gamma_B(D,Z)
       =-Gamma_V(ell_R,f)-Gamma_U(ell_R,f).

The product rule `B(DZ)=D BZ+Z BD+Gamma_B(D,Z)` gives SPV2 exactly.
Similarly `Gamma_B(Z)=Gamma_V(f)+Gamma_U(f)`, so
`B(Z^2)=2Z BZ+Gamma_B(Z)` gives SPV3. Every displayed Lf term cancels
through the original equation; neither transpose balance nor a sector
bound enters the calculation.

## Full-tail clipping bounds and SPV4

Take a fixed smooth bounded clip ell equal to the identity on [-1,1]
and scale `ell_R(v)=R ell(v/R)`. Its symmetric second increment is
bounded by `C min(|w|^2/R,R)`, and its first increment is bounded by
`C min(|w|,R)`. Increment evenness and the full stable upper bound give

    |L ell_R| <= C Lambda R^(1-sigma),
    Gamma(ell_R) <= C Lambda R^(2-sigma).

Both estimates integrate the entire jump tail. They hold for every
0<sigma<2 and do not discard velocity-exit overshoots.

Rearrange SPV2 and integrate stopped Dynkin. Bounded clipping gives
`|D_tau|+|D_0|<=C R`, hence the endpoint contribution is at most
`C R(E|Z_tau|+E|Z_0|)`. Before the stop `|D|<=2R` and
`|h(V)-h(U)|<=2 eta`, so the forcing contribution is at most
`4R eta T`. The BD term costs
`C Lambda R^(1-sigma) E integral |Z|`.

For either channel, pointwise Cauchy--Schwarz gives

    |Gamma(ell_R,f)|
      <= C sqrt(Lambda) R^(1-sigma/2) Gamma(f)^(1/2).

Time/path Cauchy--Schwarz over a measure of mass at most T then gives
the final term in SPV4,

    C sqrt(Lambda) R^(1-sigma/2) sqrt(T)
                                     (sqrt(E_V)+sqrt(E_U)).

These are bounds for the absolute value of the expected signed
transport integral. Taking the absolute value inside its time
integral would be a different, unproved claim. A smooth test psi(s,X)
has no velocity jump increment, so multiplication introduces only
`DZ(-partial_s psi-V partial_x psi)` as stated.

## Unclosed interface and pointwise quadratic test

The V path drives X and keeps its original jump mechanism. Its
solution energy is therefore an actual-law outgoing energy, even
when stopped in the enlarged filtration. In contrast, U does not
drive X. Its solution equation acquires exactly the drift defect
`-D partial_x f(U)` displayed above. Existing near-extremal arguments
for actual kinetic paths do not control E_U, the terminal Z, or the
integrated Z defect. A fresh receiving mark at one time cannot by
itself justify continuing this shared-position U trajectory. The
source correctly retains that missing interface.

For a quadratic `Phi=alpha Z^2+beta DZ+gamma D^2`, the only
uncontrolled spatial jet term is

    -(2 alpha D Z+beta D^2) partial_x f(U).

Its coefficient vanishes identically in D,Z only if alpha=beta=0.
For a smooth general Phi the corresponding coefficient is
`-D Phi_Z`. This is a pointwise algebraic restriction, not a theorem
excluding integrated cancellation, augmented actual-position states,
or a pressure-weighted argument. The source's limitation is precise.
