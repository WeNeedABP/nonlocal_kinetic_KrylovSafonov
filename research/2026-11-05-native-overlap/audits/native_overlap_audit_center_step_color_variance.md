# Independent audit: fresh-center conditional color variance

Date: 2026-11-06. Auditor: `/root/native_overlap`.

Source: `../notes/root_native_center_step_color_variance.md` (NCS),
Git blob `629e33c3deda9867b887a5570fcf9b482db9cedf`.

**Verdict: NO_GAP_FOUND in the stated actual-scheme estimate.**
The full note was read and its conditional inequality, exponents, stopping
scope, and native limiting order were reconstructed. The conclusion is a
time-weighted microscopic innovation estimate, not color retention.

## 1. The local inputs are available at the actual postflight fiber

The active prior step has height at most the fixed cutoff H. The original
free-flight inequality, with its favorable terms discarded, bounds the
upward postflight height increment by a structural multiple of the step
length plus its fixed-field Taylor remainder. Mesh refinement is taken
after that classical field and the required enlarged source compact, so
the remainder can be bounded by the step length. Hence the H+1 input to
NCL is justified.

NCL then gives one finite compact containing all nearby-center winners,
their uniform opposite-color separation delta, and a velocity-space
Lipschitz separator. The mollified convex-gradient argument is local:
testing in an arbitrary subregion before taking limits gives the measure
domination

    |D_c I| <= delta^(-1) Delta phi,

not only a bound on total mass. This justifies NCS3. The original Borel
far exterior is not assigned continuity; the fixed-height compact lies
in the classical region for the chosen large native index.

The slice, its pre-increment center, and the selected subgradient are all
fixed before the fresh independent Gaussian increment. Therefore NBG's
conditional heat-potential identity applies literally at this random
fiber, without any density assumption on the old center conditional on
position. Ties occupy a null set of centers and the fresh Gaussian does
not charge them.

## 2. Gaussian/BV estimate

Let `B=B(c,L sqrt(h))` and let a be the Lebesgue average of the binary
label over B. Conditional variance is at most `E(I-a)^2`. On B the
inequality `(I-a)^2<=|I-a|` and the Gaussian maximum density give

    Var I(c+xi) <= C_d h^(-d/2) int_B |I-a|
                     +P(|xi|>L sqrt(h)).

The BV Poincare estimate on a ball, followed by the local measure
domination, bounds its first term by

    C_d delta^(-1) L h^((1-d)/2) mu(cl B).

Using a closed ball is harmless and avoids any ambiguity from a boundary
atom of the Hessian measure. For `xi~N(0,2h I)`, the exponential-moment
bound with exponent `|xi|^2/(8h)` gives the stated tail
`C_d exp(-L^2/8)`.

For `h/2<=s<=h` and `y in cl B`, the heat kernel is bounded below by

    (4pi h)^(-d/2) exp(-L^2/2).

Integrating this over a time interval of length h/2 and against the
positive Hessian measure gives

    E R >= c_d h^(1-d/2) exp(-L^2/2) mu(cl B).

Substitution leaves precisely `h^(-1/2)` in NCS5. Both the exponential
factor and the power of h are correct in every dimension. The argument
uses the actual conditional fresh increment; the possibly singular joint
past law of `(X,C)` is irrelevant to this step.

## 3. Summation, rates, and stopped steps

Multiplication by the predictable alive indicator and h turns the work
coefficient into `sqrt(h)`, which is at most `sqrt(m)`. NUP/NBG retain the
nonnegative work sum, including the last full center increment before
freezing, so their total-mass bound applies to NCS6 with the same stopping
convention.

For `L^2=(4/5)log(1/m)`,

    sqrt(m) exp(L^2/2)=m^(1/10),
    exp(-L^2/8)=m^(1/10).

The remaining L factor contributes the displayed square root of the
logarithm. Also `L sqrt(h)<=L sqrt(m)<=1` for all sufficiently small m.
The fixed-field mesh error is taken in its permitted order. Equivalently
one may choose the diagonal meshes so that the retained work mass is
uniformly bounded, as the source explicitly says.

On a height-exiting center step, NCL's nearby-center competitor bound
still supplies a finite larger height in the controlled enlargement.
On a center step outside that enlargement the arbitrary label extension
is charged only to the Gaussian tail. Thus the estimate does not assert
that an uncontrolled far winner has a controlled native color.

Finally `min(p,1-p)<=2p(1-p)` proves the predictable classifier statement
NCS8 with the same time weights. All quantities are conditional on the
proper pre-increment history.

## 4. Supported conclusion and limitation

The actual uniformly budgeted native scheme cannot have order-one
conditional color uncertainty at every microscopic fresh-center step.
Its time-integrated uncertainty has the quantitative vanishing bound
stated in NCS7. This is a valid additional consequence of the retained
Bregman work and the native finite-height separation.

The predictable binary classifiers may nevertheless oscillate because
of changes in the time/position profile. The factor h in the summed
estimate is essential: no unweighted switch count or time-variation
bound was proved. The estimate does not identify the current color with
its initial value, and does not justify purity after weak time averaging.
These limitations are explicit in NCS and remain unchanged by the audit.
