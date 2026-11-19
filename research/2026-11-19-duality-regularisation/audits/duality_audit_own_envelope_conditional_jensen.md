# Independent audit: separate own envelopes under a common conditional row

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/mollification_own_envelope_conditional_jensen.md`,
Git blob `f854aa0eebc368dde0f984bf17810268d84a264a`.

Result: **NO_GAP_FOUND in the fixed-annulus actual-law construction and
its stopped source estimate.** This audit does not identify these
envelopes with the original SHF32 hinges, remove their penalty/source
costs, or establish contact-population fidelity.

## 1. Conditional curvature and constants

Include a dead record as the zero curvature observable. Conditional on
the actual forecast coordinate, put `A=E[alive a_I]` and
`C=E[alive |a_I|]`. Averaging the individual widened minima and then
minimizing the conditional average differs by exactly

    (Lambda/4)(C-|A|).

The factor one quarter includes both the central-difference generator
factor one half and the widened interval's radius `Lambda/2`.
The positive-part identity gives `C-|A|<=4 A_Q |w|^2`; the
negative-part identity and nonnegative receiving values give
`C-|A|<=4 E[alive V_I]`. Integrating their minimum on the full stable
mark space yields the exact powers
`A_Q^(sigma/2) H_M^(1-sigma/2)` in (J6). The zero-height and zero-focus
cases have zero defect directly.

This is a real conditional label cost, not an eta approximation error.
Its constant persists when the output mollifier is removed.

## 2. Fixed-annulus law construction and source identity

On the fixed finite annulus, the regularized sign is Lipschitz in the
conditional scalar observable. The observable is bounded, and the
regularization denominator stays away from zero at that fixed annulus.
The weighted conditional-Radon--Nikodym estimate therefore makes the
accepted proposal measure Lipschitz in total variation of the augmented
current marginal. The baseline is an actual additive even Levy law,
with coefficient `ell` on the annulus and `upper` on its complete
complement. The remaining proposals have finite bounded rate.

Thus the positive finite-proposal renewal argument used by SHF32 applies
at this fixed stage. The stopping flags are path records coupled along
identical paths until an actual proposal disagreement; no continuity of
first-hitting times under weak convergence is invoked. After the
self-consistent marginal flow is fixed, its row is a deterministic
function of `(t,Y,w)` shared by all records. The bounded-proposal
construction gives the corresponding conservative Markov family over
the additive baseline. The kinetic lift has `Y=X+(T_*-t)V` and `X'=V`.

The complete complementary core and tail use the upper row. Relative
to the individual minimum, their excess is exactly
`(Lambda/2) integral (a_i)_+ nu`. Semiconcavity controls the core by
`A_Q rho^(2-sigma)` and boundedness controls the tail by `R^(-sigma)`.
This verifies (J8), without requiring the original classical Hessian.
The regularized conditional sign costs (J7). Extending the nonnegative
conditional Jensen defect from the annulus to all marks only increases
the right side of the source inequality.

The conditional expectations are those of this actual constructed law.
Their denominator includes dead mass, while only alive mass contributes
to the source observable. This is the correct identity in (J9); no
old-law estimate has been imported, and the coefficient is unchanged
after an honest source or height stop.

## 3. Stopping, focus, and the final time exponent

Stopped Dynkin retains the literal stopped value `V_I(t wedge tau,
Y_(t wedge tau))` and the original averaged-contact reserves. Since
stopped heights are nonnegative, the live expected height is bounded
by `y(t)`. Concavity of the height power, under the conservative
probability marginal, then gives (J10).

For focus `T_*=T`, the coefficient is
`A_Q(t)^(sigma/2)=C delta^(-sigma/2)(T-t)^sigma`.
The bounded output height makes the spatial-mollification source
integrable with the stated total error `E_eta(T)`. Keeping that error
in the affine budget, the scalar comparison gives

    y_max <= [B0^(sigma/2)
              +C delta^(-sigma/2) T^(1+sigma)]^(2/sigma).

The elementary power inequality yields
`C[B0+delta^(-1)T^(2+2/sigma)]`. The total nonnegative reserve is
bounded by the same comparison right side; adding it to the supremum
changes only the fixed constant. This proves (J12) with the specified
penalty-source dependence still inside `A`.

At the focus the forecast jump amplitude vanishes, so any later
communication estimate must retain its actual time-dependent amplitude
and rate. The source note does not claim a focus-independent overlap
constant. Likewise the native source `s=A0/H` remains in `A T`; the
conditional Jensen improvement has not made that source vanish.

The remaining step is a comparison of the actual selected original
contact populations and receiving fibers at a compatible source
margin. The present estimate supplies the declared own-envelope
height and reserve budget, and no stronger native conclusion.
