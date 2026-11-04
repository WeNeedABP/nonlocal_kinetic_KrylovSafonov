# Independent audit: one-sided relative-velocity contacts

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Source: `core_one_sided_relative_contact_test.md` (ORC), frozen
`da11ef59738a1d1a95932d14f94b1fda5f8fed20`.
Verdict: **NO_GAP_FOUND in the stated one-dimensional auxiliary scope.**
The ordered spatial boundary is retained and the target remains open.

## 1. Placement and exact marginal collision scale

The height inequality `B(u+A)_+^2<=D`, together with `BA^2>=4D`,
indeed forces `u<=-A/2`. This applies on both the active quadratic
piece and the zero piece of the one-sided penalty. Thus relative
velocity is inward, while no false upper-speed conclusion is drawn.

For a residual single-coordinate mark, the global upper curvature is
`2B R^(-2theta)`. On the intermediate range
`A R^theta/2<=Delta<=2A R^theta`, the ordinary even exponential
contact estimate costs `C B^(sigma/2)R^(-sigma theta)` and is at
most `C(A sqrt B)^sigma Delta^(-sigma)`, with a structural factor
`2^sigma` absorbed. On `Delta>=2A R^theta`, all marks of magnitude
at most `Delta/2` remain in the flat part. Their receiving values are
at least the source value by the contact inequality, so their
contribution is nonnegative. The remaining finite mark intensity is
`C Delta^(-sigma)`. No global quadratic price is retained where the
actual penalty is flat.

For the even common-receiver component, the positive branch changes
the relative velocity from w to zero, and the reflected branch from
w to 2w. Its total mass is comparable to `lambda Delta^(-sigma)`.
Positivity bounds the full paired integrand below by -1. On the
selected receiver ball, the positive branch adds exactly at least
`S_R/(2Z)`. Integrating proves ORC4, with the correct coefficient
scales and no uncompensated drift. The residual marginal rows are
the exact even nonnegative residuals already verified in JCR.

## 2. Transport signs and comparison

At fixed physical velocities,

    T(w/R^theta)=-theta R^(theta-1)(w/R^theta)^2.

Multiplication by the derivative of the one-sided square gives
ORC6 with a nonpositive sign. The increasing spatial power also has
negative transport because w<0. Combining these signs with ORC4's
negative allowance gives exactly ORC8--9. The exponent condition
`a+theta(1+sigma)-1<0` is the favorable power stated in the source.

ORC does not claim that its sufficient comparison holds at every
global contact: it explicitly retains the required height/placement
and source conditions. In particular the fixed-strip NPL time factor
is not silently made coercive on an infinite native future.

## 3. Common receiver and the remaining boundary

The height-to-Z conversion in ORC10 has the correct exponential and
sign. JCR's sharp same-velocity bound then gives ORC11 after taking
the native classical index first and alpha small at each fixed
distance. The common factor `Delta^(-sigma)` genuinely removes the
previous collision mismatch at arbitrarily large inward speed.

The source correctly refuses to use this positive receiving term
as a contradiction at `R=0`: the inward physical transport points
out of the ordered domain there, so the needed upper bound for
`T(F-P)` is not available. Its suggested dimensionless variable
`s=Y/|w|^(1+sigma)` does satisfy
`T s=sgn(w)|w|^(-sigma)` at fixed velocities. The proposed new
receiving estimate for a penalty in that variable is explicitly
left unproved, and is an appropriate distinct next test.
