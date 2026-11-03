# Independent audit: Kato interpolation and kinetic budget scaling

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND in the exact proper-class scope below.**
Both target notes were read completely, and their new estimates were
rederived independently. This receipt does not infer a quadratic-reference
Kato condition from the unrestricted target's evenness and ellipticity.

## 1. Frozen audit targets and previously checked dependencies

- KIB, `communication_kato_contrast_interpolation_bootstrap.md`,
  `5c5841ffb8d09a35df417b691290083c14a2ed7b`.
- SBC, `root_kinetic_scaling_of_reference_budgets.md`,
  `7d56cb7dd5b56a0d5c4edcc6b714bc1c08577c72`.

The exact-law, local stopped-formula and analytic inputs were already
independently reconstructed in this window in
`alternative_audit_reference_kato_holder.md`
(`1e94da29200c19acc5a2df31545ef23ae7d57dbb`) and
`alternative_audit_variance_holder_bootstraps.md`
(`f679772197879c07844f8ae4380916be5fc2cc18`). In particular this audit
retains one deterministic additive reference, its uniform-in-start
restart Kato potential, original exterior values, true stopped exits,
and the stated classical/essential-data convention. No selected future
or changed-history reference enters either new argument.

## 2. KIB: the original generator interpolation is valid

Let `sigma/2 < beta < sigma`, `q=1-beta/sigma`, and suppose the
original solution has the local second-difference bound
`|delta_w^2 f| <= A |w|^beta` for `|w|<=r0`, with `A>=M`.
For `beta>1` this is the second difference of the actual
`C^{1,beta-1}` original profile; its linear terms cancel.

Writing `e=k-a` and `b=int e^2 nu`, the three mark ranges give

    int_(|w|<=r) |e delta_w^2 f| nu
          <= C A sqrt(b) r^(beta-sigma/2),
    int_(r<|w|<=r0) |e delta_w^2 f| nu
          <= C A r^(beta-sigma),
    int_(|w|>r0) |e delta_w^2 f| nu <= C M.

The first uses the actual local quadratic discrepancy, the second
bounded coefficient contrast, and the third the original bounded
exterior. If `b>=r0^(-sigma)`, setting `r=b^(-1/sigma)` makes each
term at most `C A b^q`. If `0<b<r0^(-sigma)`, global
Cauchy--Schwarz against the square of the second difference gives
`C A sqrt(b) <= C A b^q` on that bounded range; `b=0` gives zero.
Thus KIB9 is the literal, absolutely convergent original coefficient
error, not an asserted boundedness of every rough singular integral
on an endpoint Sobolev space.

Under the exact additive reference, normalized-time Jensen gives

    E_R int_0^u b^q <= u^(1-q) (E_R int_0^u b)^q
                     <= B^q u^[1-q(1-theta)].

The same upper bound pays its nonnegative stopped restriction.
The original equation and the additive stopped formula therefore
give KIB11, with no smallness restriction on `B u^theta` at this
stage. All large-mark receiver values remain original values.

With `beta=delta sigma`, this improves the approximation exponent
to `delta + theta(1-delta)`. The finite recurrence KIB15 stays
strictly below that exponent, avoids the single integer velocity
exponent, and tends to one. Its deficit sum is bounded by
`3(1-delta0)/theta < 3/(2 theta)`, so the displayed coarse polynomial
power in KIB4 covers the accumulated budget factors. The number of
buffers needed depends on the requested exponent, not on the budget
or classical derivative norms. The last above-one velocity step
uses a genuine Taylor gradient and the finite zero mean of the
reference velocity when `sigma>1`; it does not use a nonexistent
first moment for low orders.

Consequently every `alpha < sigma/(1+sigma)` is justified for every
positive reference-Kato power `theta`, under the stated additional
Kato hypothesis. Neither an endpoint nor unrestricted-row theorem
is asserted by this audit of KIB.

## 3. SBC: the budget and forcing powers are exact

For the Galilean map SBC4, direct differentiation gives
`D_kinetic' f' = r^sigma D_kinetic f`. Substitution `w=r w'`
gives the same structural coefficient range and the exact identity
`b'=r^sigma b`. The transformed additive reference is the image of
the original reference over elapsed time `r^sigma u`, including
every restart. Thus its Kato budget is

    B' = B r^(sigma theta).

Setting the transformed discrepancy to zero outside its local
equation region only decreases this nonnegative occupation
integral. It does not change the original solution values used by
the local equation. The radius in SBC7 makes `B'<=1`; the forcing
rescales to `r^sigma H`.

For two inner points of Euclidean distance `q<=c r^(1+sigma)`,
choose the later one as the upper center of this local cylinder.
The earlier point has transformed separations bounded by
`q/r^sigma`, `q/r`, and `(1+|v_e|)q/r^(1+sigma)` respectively.
Hence one common unit-budget cylinder controls both points. The
upper transformed time face is legitimate by continuity from
inside the cylinder; its physical time is still below the original
upper boundary. For larger separations boundedness gives the same
required original-profile factor without a covering-number loss.

The exact resulting seminorm bound is

    C [M r^(-alpha(1+sigma))
                       + H r^(sigma-alpha(1+sigma))].

For the stated strict subendpoint, the second exponent is positive,
so the forcing term requires no budget factor. Substituting the
chosen radius gives precisely

    C [(1+B^[alpha(1+sigma)/(sigma theta)]) M + H].

If the reference-Kato premise is originally supplied only up to a
fixed structural horizon, the same conclusion follows by retaining
that horizon in the unit-budget theorem and choosing the structural
radius accordingly. No change of budget exponent results.

## 4. Scope and one explicit optional extension

SBC as frozen assumes the strict subendpoint, which is sufficient
for KIB. Its abstract scaling calculation also remains valid at
`alpha=sigma/(1+sigma)` **if a unit-budget theorem at that endpoint
is separately proved**: the forcing exponent is then exactly zero.
This observation does not prove the required endpoint input.

The useful combined new conclusion is a sharp explicit dependence
on the Kato budget for every additive subendpoint exponent. The
uniform-in-start reference Kato assumption remains an extra
hypothesis. The unrestricted measurable-row target, and the
separate own-chart versus copied-information current identification,
are unchanged.
