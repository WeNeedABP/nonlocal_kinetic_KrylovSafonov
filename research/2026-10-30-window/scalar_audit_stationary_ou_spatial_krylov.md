# Audit of the quantitative stationary spatial Krylov theorem

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

Reviewed source: `cutoff_stationary_ou_spatial_krylov.md`, Git blob
`016d604d7cc1aef8288c425f35e3f171df9f37d9` (QSP).
The exact PTC source was fetched, read in full, and materialized at
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
Git blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.

Verdict: **NO_GAP_FOUND**, conditional on the already checked PTC actual-law
terminal theorem and its stated original-law inputs. The new OU transform,
positive-current argument and power-density conclusion were reconstructed
independently. This is a genuine uniform stationary result at every stable
order, not an estimate for a general nonstationary tagged law.

## QSA1. Exact applicability of the terminal input

PTC1 allows an arbitrary random initial scalar value and arbitrary
predictable dependence of the increment-even row on the retained past.
Its concentration recursion uses only a uniform conditional escape
probability and a conditional maximal increment tail, so a prescribed
deterministic stochastic-integral multiplier is within its scope once
the transformed characteristics are checked. This audit does not insert
an endpoint density theorem; PTC supplies only a power small-ball bound.

Solving the two linear OU equations gives the displayed impulse response
`g(h)=exp(-beta h)-kappa a_h` exactly, including beta=kappa. Since
`0<=a_h<=h`, one has

    1-(beta+kappa)h <= g(h) <= 1.

The selected tau0 therefore gives 1/2<=g<=1 throughout the terminal
window. The auxiliary process has the stated arbitrary initial value,
zero continuous covariance, and actual mark multiplier
`g^sigma k(z/g)`. Its bounds are exactly `2^(-sigma)lambda` and Lambda.
The only truncation correction is an odd integral over a finite annulus
and vanishes by increment evenness. There is no unresolved OU drift
inside the auxiliary process.

Its terminal value is exactly V-kappa X. Applying PTC at the fixed
positive duration tau0 and using one-time phase stationarity gives the
uniform small-relative-velocity bound claimed in QSP3.3. No independence
of the initial value and future coefficient is needed.

## QSA2. The positive stationary current

For `f_R=chi_R(x)(v-kappa x)/(1+v^2)`, both f_R and its first two
velocity derivatives are bounded globally. The potentially unbounded
transport term has the explicit cancellation

    (v-kappa x) partial_x f_R
       =chi_R'(x)(v-kappa x)^2/(1+v^2)
           -kappa chi_R(x)(v-kappa x)/(1+v^2),

which is bounded because x lies in a compact set. Similarly
`v partial_v f_R` is bounded. The stable upper bound pays the jump
operator on f_R and on its product with any compact smooth spatial test.
Their martingales are true martingales after routine localization,
with bounded generator and squared-jump payments. No velocity moment
is hidden in taking expectations.

The spatial current of f_R is the nonnegative E_R in QSP4.1. Applying
stationarity to `f_R psi` over [0,1] gives exactly
`integral psi' E_R+integral psi B_R=0`, hence
`partial_x E_R=B_R` with the stated sign. B_R is the literal time
average of the actual generator source. One-time phase stationarity
is sufficient; the row itself need not be stationary or Markovian.

Both E_R and B_R have uniformly bounded total mass/variation. The
mollified density is compactly supported, and its derivative has L1
norm at most ||B_R||. The fundamental theorem of calculus from a
point outside its support bounds its supremum by this same variation.
Passing the resulting uniform L-infinity bound through the approximate
identity proves the asserted density for E_R. Positivity and the
uniform constants survive this limit.

## QSA3. The fast/slow split and the exact exponent

Writing y=v-kappa x, on |x|<=R the denominator is bounded by
`1+2y^2+2kappa^2 R^2`. The ratio of y^2 to this bound is increasing
in y^2. For |y|>r and r<=1 it is therefore at least c_R r^2, without
any upper cutoff on v. The positive-current density pays the fast
region by `C_R r^(-2)|E|`, and PTC pays the remaining region by
`C r^vartheta`.

Choosing `r=|E|^(1/(vartheta+2))` gives the stated set estimate. Null
sets follow by r down to zero. Applying this estimate to density
superlevel sets gives the weak exponent

    q_*=(vartheta+2)/2=1+vartheta/2,

not its conjugate. Layer cake on the bounded spatial interval gives
every strong Lp norm below q_*, and ordinary Holder duality then gives
the displayed time-retaining stationary Krylov estimate for
`p'>q_*'=1+2/vartheta`. All constants are uniform over the permitted
actual rows and laws.

## QSA4. Scope and remaining interface

The theorem improves qualitative stationary spatial AC to a uniform
positive density exponent and avoids the matrix-measure rank input.
It preserves the physical-time coordinate because the phase law is
constant in that coordinate. For a nonstationary law the positive
current has an additional temporal measure derivative; the proof does
not control it by a finite signed spatial source.

No stationary reduction of the ancient sharp family, retention of its
decoder after time averaging, or general scalar forward defect follows
from this audit. Those obligations remain exactly as stated in QSP6.
