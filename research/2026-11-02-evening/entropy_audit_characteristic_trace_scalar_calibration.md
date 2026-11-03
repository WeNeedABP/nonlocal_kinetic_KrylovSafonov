# Independent audit: scalar characteristic-trace calibration

Date: 2 November 2026. Auditor: `/root/entropy_gate`.
Candidate: `root_characteristic_trace_scalar_calibration.md`, blob
`dd8db270f1fa407556c1c40ede9288379b4cdd35`.
Outcome: **NO_GAP_FOUND** in CTC1--5 as a scalar calibration.
No realization by an actual kinetic law or stable observation posterior
is asserted or established by this receipt.

## Algebra and scalar bounds

At fixed a, `partial_h S=-1/h` and `partial_h c=-kappa c/h`.
Consequently

`partial_h R=r b_S q/h+kappa r b c q'/h`,
`A h^sigma partial_a R
 =kappa L r'(1-bq)/h-kappa r b q'/h`.

Their sum is exactly CTC3.1 with the displayed signs. At c=1 the
entire `(c-1)q'` term disappears. Differentiating the natural-curve
risk itself gives exactly CTC5.1, so the signed trace statement has
the correct orientation.

The amplitude decrement formula is exact. The logarithmic increment
`ell(a/2)-ell(a)` is bounded above and below by positive constants on
the stated interval, proving the r-decrement comparison. The rational
identity

`q(c/2)-q(c)=3c^2/[(4+c^2)(1+c^2)]`

proves the uniform c comparison. The derivative bound
`a partial_a R<=C e` follows term by term. For the response estimate,
`|c(c-1)|/(1+c^2)^2<=C/(1+c^2)`, and
`sqrt(x+y)>=(sqrt(x)+sqrt(y))/sqrt(2)` gives exactly the lower bound
for `c^(-1)sqrt(R e)` used in CTC3. No small structural coefficient
or favorable sign is assumed.

On the logarithmically inflated surface, `ell(U)` is comparable to S
and c is `S^k`. The two positive-debit integrals converge when
`eta<beta` and `2k>1+eta-beta`. The stated LIW condition
`k>1+eta-beta` is stronger because `1+eta-beta>0`. The critical
square-root product converges because `beta+1/2>1` and
`beta+k>1`. The response estimate on that surface has the displayed
two integrable powers. The macroscopic upper surface replaces the
second decrement contribution by an exponential in S.

At the natural surface the nonoscillatory r' term is absolutely
integrable, while the leading term is a positive constant times
`S^(-beta)cos S` after changing variables. Its absolute integral
diverges for `beta<1`, with truncation growth of order
`[log(1/alpha)]^(1-beta)` at `h0=alpha^p`. The signed integral
converges by the exact derivative identity and the vanishing risk
endpoint. This verifies the intended distinction between signed
rectangular control and an absolute trace budget.

## Compatibility with the finite-ratio same-band bound

The calibration also satisfies the same-band response-difference type
used in ISR7, if that is included among the scalar tests. Indeed direct
differentiation of CTC3.1 gives

`|a partial_a T|
 <= C r(a)/h [1/(1+c^2)+1/(c ell(a))]`.

For amplitudes theta a with `theta in [c0,1]`, the r values, logarithms
and rational c terms are comparable with constants depending only on
fixed c0. The fixed-band decrement `R(a)-R(c0 a)` is likewise
comparable to `r(a)[ell(a)^(-1)+c^2/(1+c^2)^2]`, with a positive
c0-dependent constant. Integrating the derivative from theta a to a
therefore gives

`|T(theta a)-T(a)|
 <= C_(c0)(1-theta) h^sigma/a
                    sqrt(R(a)[R(a)-R(c0 a)])`.

This is at least as strong as the same expression with
`sqrt(1-theta)`. The corresponding linear decrement regularity follows
from the explicit derivative of R on this finite-ratio interval.
Thus that additional scalar estimate does not remove this calibration.

The calibration proves only that these scalar inequalities do not
force the missing absolute natural-surface trace. An actual-row or
posterior-representation argument may still exclude its oscillation.
