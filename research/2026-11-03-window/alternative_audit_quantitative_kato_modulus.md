# Independent audit of the quantitative power-Kato modulus

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND.** The complete frozen target is
`communication_quantitative_kato_endpoint_modulus.md`,
`591ebd35b6b8b61cfb16a30721a64ccbddfa0bab` (QKM).
The proof was checked as a quantitative iteration, including its
integer velocity exponent, shrinking buffers and final time
comparison. It was not inferred from unquantified subendpoint
estimates. The KIB, EHT and SKE inputs were separately reconstructed
in the audit receipts listed by the target note and in
`alternative_audit_superlog_endpoint_counterfamily.md`,
`ede28f764edf4c68094a8403a1cd8e838c065a98`.

## 1. Uniform second increments remove the integer singularity

For local approximation order `delta`, each dyadic difference has
size `C A u^delta` and second velocity derivative size
`C A u^(delta-2/sigma)`. Its second increment is therefore bounded
by `C A min(u^delta,|w|^2 u^(delta-2/sigma))`.
Splitting at `u=|w|^sigma` gives a second-increment exponent
`delta sigma`. Both geometric denominators remain bounded when
`delta0<=delta<=1`: the fine exponent is at least `delta0>0`,
and the coarse exponent gap is at least `2/sigma-1>0`.
There is consequently no pole when `delta sigma=1`.

For position, the coarse derivative exponent gap is at least
`1/sigma`, and the fine sum again has exponent at least `delta0`.
Thus the spatial exponent `delta sigma/(1+sigma)` has uniform
constants over the same interval. EHT's derivative weak tail
contributes `O(u)` outside the larger buffer, which is bounded
by `O(u^delta)` uniformly for `u<=1`. No critical moment or
first-derivative representation at the integer exponent is used.

## 2. Every localization loss is polynomial in the current margin

The cylinders QKM5 shrink to a cylinder still separated from the
target by a fixed positive margin. Their consecutive gaps are
comparable to `m_j=c 2^(-j)`. A fixed finite subdivision of each
gap suffices for the coefficient estimate, stopped comparison,
and local dyadic split.

The selected coarse time `u_j=c m_j^(2+sigma)` is smaller than
the time margin, the bounded-velocity ballistic position margin,
and the scale `m_j^sigma` required to make the normalized
off-diagonal radius at least one. The actual reference exit
probability has a bound `C u m_j^(-sigma)` after reducing the
coarse-time constant. Fixed cutoff tails and original exterior
values therefore cost powers of `m_j^(-1)`.

The complement of the larger buffer has normalized displacement
at least `c m_j u^(-1/sigma)`. EHT6 gives derivative tail
`C m_j^(-sigma)u` there. Restoring the fixed first/second physical
derivative orders adds only powers of `u^(-1)`, and the coarse
term has the corresponding powers of `u_j^(-1)`. All of these
are bounded by one fixed power of `m_j^(-1)`. Large spatial or
velocity increments relative to the margin are paid by the
bounded original profile at another such power.

No iteration-dependent derivative order or coefficient derivative
is introduced. Thus the fixed finite exponent `P` in QKM6 and
QKM10 is justified uniformly in `j` and in the changing exponent.

## 3. The generator interpolation and recurrence retain their exact costs

The small-mark Cauchy denominator is controlled by
`2delta0 sigma-sigma>0`. The changing middle-mark denominator
is exactly `1/(sigma q_j)`, where `q_j=1-delta_j`.
The all-mark Cauchy estimate below the threshold
`b=m_j^(-sigma)` costs at most a fixed polynomial in the margin:
its exterior second-difference square is bounded by
`C M^2 m_j^(-sigma)`, and converting `sqrt(b)` to `b^q_j`
adds no more than another fixed margin power. Above the threshold,
the optimized mark radius lies in the valid original receiving
neighborhood. Hence QKM8 is a bound for the literal original
generator difference with exactly the displayed `q_j^(-1)` loss.

Reference Jensen gives approximation exponent
`1-(1-theta)q_j`. The chosen next deficit
`q_(j+1)=(1-theta/2)q_j` is larger than `(1-theta)q_j`, so the
next approximation exponent is strictly smaller and weakening
the power on `u<=1` costs no inverse gap. Combining the local
analytic estimate gives QKM10.

The logarithms of both the margin factor and `q_j^(-1)` grow
at most linearly in `j`. Their products therefore cost
`exp(C(1+j)^2)`. The budget powers accumulate as
`sum q_j=2q0/theta<1/theta`. Together with the independently
checked initial KVB bound, this is covered by the coarse
polynomial exponent stated in QKM1. Constants do not hide
classical derivative norms.

## 4. The time comparison is uniform at large iteration indices

One fixed noninteger `beta<sigma`, greater than both
`alpha_*` and `sigma alpha_*`, exists. After a fixed index,
the known second-increment order exceeds `beta` by a fixed
gap. Elementary dyadic embedding then gives ordinary `C^beta`
velocity regularity with constants independent of subsequent
indices. When `beta>1`, this supplies an actual gradient and
its Holder remainder; when `beta<1`, ordinary differences
suffice. The argument does not differentiate a Zygmund endpoint.

Because the limiting cylinder retains a fixed margin around the
target, the final cutoff can be fixed independently of `j`.
The retained stage approximation is available for `u<=u_j`;
changing its extension to this cutoff costs only `O(Mu)` by
the additive tail bound. Integrated spatial noise has finite
moment of order `alpha_j` uniformly over these indices, since
`alpha_j<=alpha_*<sigma`, and costs `C A_j u^delta_j`.
The fixed velocity moment of order `beta<sigma` costs
`C A_j u^(beta/sigma)`. Above one the finite zero mean of the
exact reference velocity cancels the linear Taylor term.
Spatial and velocity noises need not be independent: first
remove the spatial displacement and then compare velocities
at one fixed spatial point.

The ballistic shift costs `C A_j u^alpha_j`, while the other
exponents are strictly larger. For `u>u_j`, boundedness adds
at most `u_j^(-alpha_j)=exp(O(j))`, absorbed by the squared-index
exponential. This proves the full Euclidean estimate QKM12
with the claimed quantitative dependence.

## 5. Finite optimization and scope

For a requested separation `varrho`, put `L=log(e/varrho)` and
choose a finite index with `q_j L<=1`. Geometric decay of `q_j`
allows `j<=C_theta(1+log L)`, while the fixed loss in the power
of `varrho` is at most `exp(alpha_* q_j L)`. Inserting the
quantified norm bound gives precisely

    C (1+B)^N (M+H) varrho^alpha_*
             exp(C_theta [log log(e^e/varrho)]^2).

Only finitely many steps are used at each separation. The fixed
nested domains do not collapse onto the target boundary.
The independent SKE family requires the same squared-log-log
exponential growth type up to its positive coefficient and
lower-order factors; it rules out every fixed logarithmic-power
replacement. No optimal coefficient in that exponential is
identified.

This is a quantitative theorem for the stated additional
uniform-in-start positive-power reference-Kato class. It does
not infer that hypothesis for arbitrary increment-even rows
and does not resolve the unrestricted authoritative target.
