# Independent audit: same-family reset communication and the signed receiving reserve

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed sources:

- `../notes/mollification_relative_contact_cost_and_forecast_coupling.md`,
  blob `8ebc03104910a8c68a63de8f35724282b884df74`.
- `../notes/mollification_signed_receiving_reserve.md`, blob
  `774e33e3670ecbee2902ff20880690c24b0da0e0`.

Result: **NO_GAP_FOUND in the stated auxiliary and conditional scopes.**
The review checks the reset against the given actual forecast family,
the full-mark signed defect, the widened selector constants, the exact
mollification debit, and the receiver-event interpretation. No original
contact-fiber closure or target Hölder theorem follows from this audit.

## 1. The relative-contact certificates

With `sigma<p<2`, the two generic penalty contributions are

    C T b^(sigma/p)/h,
    C T b^(sigma/p-1)/rho^p.

Their maximum is minimized by balancing them, namely
`b=h rho^(-p)`, and equals
`C T h^(sigma/p-1) rho^(-sigma)`. The fractional-envelope source permits
any positive `b`, so this unconstrained optimization is legitimate.
It is a statement about the size of the available upper bounds, not a
lower bound on actual failure probabilities. The source retains that
distinction and the true stopped-output qualification.

## 2. The reset preserves the selected law

The revised source assumes an actual conservative consistent strong
Markov transition family for `Y` itself. A full-phase Markov selection
with a forecast-dependent row would not, by itself, suffice under
nonuniqueness. That earlier possible ambiguity has been removed.

For a gate `|y|<=R` and a compactly supported reset density `r`, the
support of `r(y+eta)+r(y-eta)` is contained in a fixed bounded mark set.
Its maximum is at most `2||r||_infinity`. Thus a sufficiently small
constant `kappa` places the symmetric reset channel below half the
stable lower density. Its total rate inside the gate is `2kappa`.

The proof does not replace the given process by a residual-process
selection. It independently marks jumps of the actual process with
positive-reset intensity

    kappa 1_(gate)(Y_(s-)) r(u) du ds.

The probability of a previous positive mark is at most `kappa s`.
The original upper-row maximal estimate bounds the probability of
leaving the fixed gate by `C s`, uniformly over the specified compact
starting set. Therefore the predictable first-mark coefficient
`a_i(s)` is at least one half for small structural time.

At a marked jump the receiving law is exactly `r(u)du`. The strong
Markov continuation is the same specified kernel `P_(s,t)(u,dy)` for
every initial point. Independent marking of past jumps does not alter
that continuation. Applying the first-mark compensator to this kernel
proves (R8). No future gate event is included in the predictable
integrand, and no reinterlacing uniqueness assertion is needed.

The common terminal mass is consequently
`(kappa/2)(T/2)=kappa T/4`. Conservativity gives its exact mass, and
integration over a physical time interval of length `T/2` gives
`kappa T^2/8`. This is a common measure in the forecast coordinate,
not a Lebesgue minorization or an original-position comparison. It
does not apply when the two post-reset transition families differ.

## 3. The full-mark signed defect

At an active contact, the simultaneous receiver shifts
`(a*,v*) -> (a*+cw,v*+w)` preserve the original contact position. The
quadratic output penalty is unchanged. Adding the two receiver
competitor identities gives exactly

    a_w=d_w+b delta_w^2|v*-v_i|^p-G_w,       G_w>=0.

The fractional central-difference inequality bounds the positive
defect by `2b|w|^p`. Boundedness `0<=U,g_i<=1`, together with the
nonnegative contact penalty, gives the separate upper bound `2`.
Thus `e_w<=2 min(b|w|^p,1)` as stated.

The raw receiving gaps and raw penalty increments cannot be integrated
separately on the large tail. The source correctly retains only the
bounded signed difference and its two parts `e_w,r_w`. At Alexandrov
points the small-mark absolute integrals exist. For convolution, the
semiconcavity/Hessian-measure estimate controls the local output `L1`
second differences; the selected classical contacts lie in a fixed
compact valid region, giving the corresponding local bounds for the
original classical field. Therefore the nonnegative reserves can be
averaged without discarding the stable tail.

## 4. Selector and mollification constants

For `q_*(a)=m-(Lambda/2) sign(a)`, the widened interval is exactly
`[lambda/2,Lambda+lambda/2]`. Since `d=a+r-e`,

    q_*(a)a-kd <= -(lambda/2)|a|-lambda r+Lambda e.

The inequality `|d|<=|a|+r+e` yields (D5) with coefficients
`lambda/4`, `3lambda/4`, and `Lambda+lambda/4`. The paired-generator
factor one half then gives precisely the reserves in (D6).

After averaging, the extremal operator exceeds the averaged extremal
operator by

    (Lambda/4) integral (average|a_w|-|average a_w|) nu(dw).

This checks the sign and the exact coefficient of (D8). The reviewed
SCM32 source and matching audit apply to the same normalized output
mollifier, whose support satisfies `|xi|/sqrt(2delta)<=eta`, with
`A_Q=c(t)^2/(2delta)`. Its full-tail bound therefore gives (D10).
The smooth-sign replacement contributes at most
`(Lambda epsilon/4) integral min(|w|^kappa,1) nu(dw)`, finite for
`sigma<kappa<2`, as in (D11).

The source inequality extends to every buffered output point at almost
every physical time after convolution. The fixed-stage local time
Lipschitz premise is retained. Thus use along the specified actual law
does not require an unproved phase density. Dynkin's formula is stopped
at the honest source-valid stop and retains the literal exit height.

## 5. What the paid receiver event means

For one sampled output shift and its actual selected original contact,

    F_w+F_(-w)=d_w-a_w,
    F_(-w)>=-U(y-cw).

Consequently `F_w<=r_w+|a_w|+2U(y)`. If the two unsmoothed envelope
heights at that shift are at most `h` and the literal old-contact
receiver is at least `gamma`, then
`F_w>=gamma-h`, proving

    |a_w|+r_w>=gamma-3h.

The reserve coefficient in (D12) is at least `lambda/8` on both
`|a_w|` and `r_w`, whereas the selected row is at most
`Lambda+lambda/2`. This gives the exact factor in (D16).

At positive smoothing, the event concerns the unsmoothed output at
the sampled mollifier shift and its selected contact. Low height of
the averaged `U_eta` alone would not imply that every sampled height
is low; any such later replacement requires its own probability bound.
The source does not make that replacement. It also does not identify
the sampled contact velocity with the physical process's hidden
velocity.

The remaining low-old-receiver/low-opposite-contact case is accurately
left open. A common forecast value does not make those two original
phase points close. The native phase modulus, contact-fiber geometry,
and original-law source accounting are still needed before the reset
comparison can force oscillation decay.
