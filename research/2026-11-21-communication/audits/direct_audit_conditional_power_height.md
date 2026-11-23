# Independent audit of CPH36 v2 — conditional power height with a full stable forecast

21 November 2026. Reviewer: `/root/direct_proof`.

**CANDIDATE_VERSION:**
`notes/current_conditional_power_height_forecast_bound.md`, Git blob
`f000adfbd3344cefdd5206f777c8e76c522dc803`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** A separate research worker read the
complete candidate, reconstructed its product-generator calculation and
normalization, and read the complete BSR35 note, the HSP35 v2 assumptions
and optional-height section, and its complete root audit. This is a written
mathematical audit, not formal verification. No result is accepted merely
because a previous audit assigned it a label.

**VERDICT: NO_GAP_FOUND in the stated conditional auxiliary scope.**
The realized HSP augmented-law and closed-control assumptions are retained.
This audit does not construct that law from the unrestricted target, prove
original-position overlap, or prove a Hölder exponent.

## 1. Version correction and exact scope

The first frozen version `11e96bd0c1209acc22f4db46bf073679306e2c34`
omitted `U^p` from the last term of displayed CPH9. That display was
incorrect as written: a constant height already shows that the whole
physical kernel term must scale by `U^p`. The proof leading to CPH11 used
the required factor. Version 2 restores

    (1-p) U^p K^(1-q) L_k(K^q).

The author preserved the first version. This audit covers the corrected
second version, not the old display. The correction changes neither the
parameter restrictions nor the conditional normalization argument.

The theorem concerns the actual finite auxiliary HSP height. A statement
for another height transformation, a finite-stage receiver before passage,
or a different realized law requires its own comparison. Singular vertical
activity may have a separate state argument; the proof does not identify
that argument with the current particle.

## 2. Full-tail Student estimate

Write `W_b(z)=(1+|z|^2)^(-b/2)` with `d<b<=d+sigma`.
For `|z|=R>2`, the paired small-mark contribution on `|w|<R/2` is bounded
by

    C R^(-b-2) integral_(|w|<R/2) |w|^2 nu(dw)
      <= C R^(-b-sigma).

On the complement, the sending loss has the same upper bound in absolute
value. For receivers with `|z+w|<=R/2`, the stable density is at most
`C R^(-d-sigma)` and `integral W_b` is finite; their contribution is
`C R^(-d-sigma)<=C R^(-b)`. On the remaining receivers the value is
`O(R^(-b))` and the mark mass is `O(R^(-sigma))`. The bounded central
region is paid by bounded second derivatives and finite outer mark mass.
This proves the absolute relative estimate CPH6 for every source-frozen
even row with upper bound Lambda. No receiving symmetry is used.

The forecast derivative `partial_a+v.grad_x` vanishes exactly. Scaling the
physical marks by `(t-a)/e` therefore proves CPH7. The restriction

    q=1/(1-p),    d<m<=(1-p)(d+sigma)

puts BOTH tail exponents `m` and `mq` in the proved interval `(d,d+sigma]`.
Such an `m` exists exactly when `p<sigma/(d+sigma)`. The endpoint `b=d+sigma`
is legal; its receiving-center contribution has the same order as the
kernel tail. An exponent larger than `d+sigma` would invalidate the
relative estimate at distant source outputs. Thus the complete tail and
the power restriction have not been bypassed.

## 3. The fragile mixed physical-height calculation

At a source put `U=1+H_R`, and for a joint physical/height jump set
`a=K'/K`, `y=U'/U`. Maximizing `a y^p-p y` over `y>=0` gives
`y=a^(1/(1-p))=a^q`; hence

    a y^p - 1 - p(y-1) <= (1-p)(a^q-1).

Subtract `p K U^(p-1) A_u H_R` from the full joint generator of `K U^p`.
The remaining jump integrand is exactly

    K U^p [a y^p-1-p(y-1)] - U^p chi_0(w)w.grad_v K.

All height linear-compensation terms cancel at this step, even though
`H_R` itself is nonlinear in the compact height coordinate. Multiplying
the scalar inequality by `K U^p` leaves the paired expression

    (1-p) U^p K^(1-q) L_k(K^q),

because `(1-p)q=1` makes its physical linear compensator exactly
`U^p chi_0(w)w.grad_v K`. Pure vertical jumps have `a=1` and a nonpositive
concavity remainder. The vertical continuous diffusion contributes
`p(p-1) K U^(p-2)` times a nonnegative quadratic coefficient and is also
nonpositive. HSP excludes a physical or mixed continuous diffusion.
Consequently CPH9 v2 and CPH11 follow with every physical receiver present.

For a singular control the physical variables are fixed. The same
concavity calculation gives `B_u(K U^p)<=p K U^(p-1)B_u H_R<=0` at
EVERY admissible source state. Integrating this sign against the singular
random measure is legitimate even when its state argument differs from
the particle state. The proof does not replace that singular integral by
an ordinary-time expectation.

At each fixed `R`, all height derivatives are bounded on the admitted
compact height state. Transported physical cutoffs commute with material
transport before estimates. Their physical generator and jump square
tend to zero, and Cauchy--Schwarz against HSP/HAT's finite activity pays
the mixed cutoff term. This validates use of the noncompact forecast
test on the actual martingale problem before sending `R` to infinity.

## 4. Conditional propagation and actual posterior denominator

The physical forecast test has two-sided generator bounds. Conditional
Dynkin and Gronwall give

    exp(-C L) K_s <= m_a <= exp(C L) K_s,

with strictly positive `K_s=K_e(y-X_s-Delta V_s)`, since

    integral_s^t ((t-a)/e)^sigma da
       = Delta^(1+sigma)/((1+sigma)e^sigma) <= L/(1+sigma).

The conditional product drift is at most `p A m_a+c(a)n_(a,R)`;
the singular contribution is nonpositive. Its integrating-factor bound
therefore gives

    n_(t,R) <= C K_s [(1+H_R(s))^p+A Delta].

The dependence on the realized past is kept in `H_R(s)` and `K_s`.
No Markov property is needed. Monotone conditional convergence as
`R` increases yields the actual-height numerator. Division is by
`m_t`, the SAME conditional density of `X_t+e Z_m`, and its lower bound
proves CPH5. A small posterior density is not replaced by an unconditioned
mass or a different reference law.

For fixed buffered `s,t`, simultaneous output versions follow from a
countable dense output set and local relative derivative bounds on `K_e`.
On each compact output neighborhood the weighted height numerator is
dominated by a fixed-output numerator already proved integrable. This
justifies its conditional continuity even though the height is unbounded.
The statement does not claim a simultaneous family for all stopping-time
pairs.

## 5. BSR extension and bounded-height directional spread

I reconstructed BSR35's bounded probe argument for the changed tail exponent.
For `phi_epsilon=epsilon^2 g(l.(v-z)/epsilon)^2`,
`g(a)=a/sqrt(1+a^2)`, its product with the forecast kernel has

    D_aa^2(K phi_epsilon) >= -C epsilon^(-2) K phi_epsilon

along each unit velocity line, using `tau/e<=1/epsilon` and the Student
relative first/second derivative bounds. The even line comparison then
pays small marks by `-C epsilon^(-sigma)K phi_epsilon`. On the retained
annulus `epsilon<|w|<2epsilon`, the receiving/source kernel ratio has a
structural positive lower bound for every output. Integrating the bounded
quadratic probe on that annulus gives a positive `c epsilon^(2-sigma)K`.
All other receiving values are nonnegative, and all sending losses are
included. None of these steps requires the special exponent `m=d+sigma`;
they hold for the present fixed `d<m<=d+sigma`.

Using `Delta=epsilon^sigma` and `e=Delta epsilon`, the conditional ODE
comparison and the same forecast denominator yield CPH14. Countable
parameter sets and bounded conditional continuity justify substituting a
direction or center chosen from the past and the frozen output. This is
distinct from revealing future physical path data.

Finally CPH5 bounds the conditional probability of `1+H_t>M_s` by
`p_0/2` with the displayed `M_s`. Subtracting that BAD EVENT from the
directional event under the SAME conditional probability gives CPH15.
It is a legitimate positive subevent argument, not subtraction of signed
receiving-rate measures. Bounded past height and bounded `A Delta` make
`M_s` structural within the declared HSP construction.

## 6. Retained limitations and next use

The velocity scale is `epsilon=e^(1/(1+sigma))` and vanishes with the
spatial observation width. The result supplies no fixed-scale conditional
covariance at exact position and no singular-crossing normal trace.
It also supplies no overlap of two native color occupations. A useful
next test is a complete same-observer transport/receiver identity that
uses this bounded-height dispersed subevent while retaining its actual
scale and both cohorts' source budgets.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked CPH1--15 under the stated actual
augmented-law hypotheses, including normalization, full tails, product
compensation, singular signs, fixed-parameter versions and the BSR
adaptation. HSP's conditional finite-stage construction and native
epigraph hypotheses remain inherited inputs and were not re-proved here.
No numerical experiment or external theorem is needed for the new
Young/Student calculation itself.
