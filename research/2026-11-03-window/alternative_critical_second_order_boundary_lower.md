# The boundary second-order coefficient in the lower construction is attained

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete boundary companion; independent audit requested.
The envelope was proposed by root. The uniform-constant extension
below was checked in discussion with the communication agent.

This sharpens CKL's lower construction from every
`beta>1/|log(1-theta)|` to the boundary value itself, at the
cost of one fixed linear log-log subtraction. It remains an
explicit lower family for the added power-Kato class, not a
resolution of the unrestricted some-positive-exponent target.

## BCL1. Exact conclusion

Fix the KRL parameters `d>=1`, `0<sigma<2`, `0<theta<1` and
strict contrast `0<lambda<Lambda`. Put

    a=1-theta,       l=|log a|,
    c_theta=1/(2l),  beta0=1/l,
    alpha_*=sigma/(1+sigma).

There are fixed constants `D>=0`, `C,c>0` and an actual smooth
stationary family with the SAME exact classical/even-row scope
as KRL, uniformly bounded data, one uniform additive-reference
Kato budget of power `theta`, and interior separations
`delta_r->0`, for which, with `T_r=log log(e^e/delta_r)`,

    |f_r(z_r)-f_r(z'_r)|
       >= c delta_r^alpha_*
            exp[c_theta T_r^2-beta0 T_r log T_r-C T_r].     (BCL1)

The budget and bounded-data norm may both be normalized to at
most one by the same fixed kinetic dilation and amplitude
normalization as KRL. The coefficient `C` is not asserted
optimal. This does not characterize the exact second-order
upper modulus.

## BCL2. A globally monotone extension gives constants independent of D

For large `L`, set `u=log L` and define

    F_D(L)=u^2/(2l)-(u log u)/l-Du,
    A_D(L)=exp(F_D(L)).                                    (BCL2)

Direct differentiation gives

    F_D'(L)=[u-log u-1-Dl]/(lL).

For `u` sufficiently large compared with `Dl+1`, this is
positive and bounded above by `u/(lL)`. On the same range,

    |A_D''(L)|/A_D(L)<=C_l (log L)^2/L^2.                  (BCL3)

These constants do NOT depend on `D` once the starting point
of the range is allowed to depend on `D`.

Here is a precise extension that avoids a hidden D-dependent
signed-primitive constant. Choose `L_D` so large that on
`[L_D/2,infinity)` the numerator above is positive and all
the displayed derivative bounds hold, with
`A_D'/A_D<=sigma/2`. Let a fixed smooth cutoff `chi` be zero
on `(-infinity,1/2]`, one on `[1,infinity)`, and between zero
and one. Define the extended logarithm for all real `L` by

    Ftilde_D(L)=F_D(L_D)
          +int_(L_D)^L chi(s/L_D) F_D'(s) ds,              (BCL4)

with the integrand set to zero below `L_D/2`. The formula for
`F_D'` is used only above that positive threshold.

Then `Atilde_D=exp(Ftilde_D)` is positive, smooth and
nondecreasing on the entire real line, is constant below
`L_D/2`, and agrees EXACTLY with BCL2 for `L>=L_D`.
Its relative first and second derivatives have uniform bounds
independent of `D`; increasing `L_D` makes the first at most
`sigma/2`. The transition term is
`chi'(s/L_D)F_D'(s)/L_D`, bounded by
`C_l log(L_D)/L_D^2`, so introduces no D-dependent factor.
Use this extended envelope in the profile, and omit the tilde
in the rest of the note.

The constant value below the threshold may depend on `D` and
may be large. It remains fixed along the family and is harmless
for its later data normalization. More importantly, monotonicity
and the uniform relative derivatives give the following profile
estimates with constants independent of `D`:

- `rho^sigma A_D(log(e/rho))` increases with `rho`;
- the near-radius and compact-bump tail comparisons in KRL
  have uniform constants;
- the signed radial primitive is bounded by `C A_D(endpoint)`.

For the last assertion, integrate `A_D(1+y)sin y` by parts.
Its variation integral is just the difference of its two
endpoint values, because `A_D` is nondecreasing. Thus the
constant is universal rather than concealing a large primitive
from a D-dependent nonmonotone transition.

## BCL3. The ratio buys any prescribed contrast reserve

Set `L'=aL+1-a`. For both arguments above the extension
threshold, expansion of BCL2 gives

    log[A_D(L)/A_D(L')]
       =log L-log log L-Dl-l/2-1+o(1).                   (BCL5)

The remainder is uniformly bounded after the core is chosen
so that `log L` is sufficiently large compared with `D`.
Indeed the shifted-log error is `O((log L+D)/L)`, and the
expansion of `u log u` contributes `O(1/u)`. Hence

    A_D(L)/A_D(aL+1-a)
           <= C_l exp(-Dl) L/log L,                     (BCL6)

with `C_l` independent of `D` after this lawful core choice.

Use KRL's smooth kinetic radius, fixed cutoffs, fixed kinetic
bump and FULL even sign-annulus response. The residual bound
is `|G_r|<=C_* A_D(L_rho)`, with `C_*` independent of `D`
by BCL2's uniform derivative and primitive estimates. The
leading positive response is at least

    c_* [L_rho/log L_rho] A_D(aL_rho+1-a),                 (BCL7)

again with a constant independent of `D`. To check this last
uniformity, take the final logarithmic interval of length
comparable to `L/log L`. The upper logarithmic derivative
`C_l log L/L` makes the envelope ratio there bounded below
by a fixed constant; the absolute sine has a fixed positive
mean over its many full periods.

The full kinetic-radius, velocity-translation and departure
errors are still bounded by

    C_* [rho^[2(1-a)]+rho^[2(1+sigma)(1-a)]
                         +rho^[sigma(1-a)]] A_D(L_rho).

Their ratios to BCL7 tend to zero. Reducing the fixed core
makes their sum at most half that leading response. Combining
with BCL6 then gives

    |G_r|/J_r <= C_** exp(-Dl),                           (BCL8)

where `C_**` is independent of `D`.

Choose `D` once so large that the right side fits inside the
prescribed half-contrast `(Lambda-lambda)/2`, and then choose
the corresponding fixed core. This order of choices is
legitimate because the constants in BCL8 were made independent
of `D`; only the location of the core depends on it.

## BCL4. Exact equation, reference action and physical lower bound

Define the row by the actual formula `k=a0+(G/J)H` on that
core and by `a0` outside. The denominator contains the FULL
original-profile response, including the nonzero departure
and kinetic bump terms. Thus the equation correction is
exact. The row is Borel and increment-even with the original
full stable floor. The genuine forcing is zero on the core
and uniformly bounded elsewhere for this fixed `D`. Every
profile is smooth at each positive regularization and has
all bounded exterior values.

The action is bounded by `C rho_0^(-a sigma)`, so the checked
joint kinetic-volume/density calculation in KRL gives the
same restart-uniform budget `B u^theta` in every dimension.
No extra coefficient or original-law hypothesis is introduced.

The fixed kinetic bump still dominates the background at the
two interior test points. Its amplitude can be chosen
independently of `D`, since monotonicity bounds the background
at the fixed multiple of the small radius. Therefore their
endpoint quotient is at least a fixed multiple of `A_D(L_r)`.

For their physical separation, the exact relation is
`log L_r=T_r-log(1+sigma)+o(1)`. Substitution gives

    log A_D(L_r)
       =c_theta T_r^2-beta0 T_r log T_r+O_D(T_r).

Retaining the negative linear bound proves BCL1. Fixed
normalizations affect neither its leading coefficient nor
`beta0`. The new statement is the attained lower boundary
`beta0=1/|log(1-theta)|` with a finite linear remainder;
no optimal value of that remainder or matching second-order
upper bound is claimed.

## Exact dependencies

- KRL, `communication_kinetic_radius_sharp_modulus_lower.md`,
  `8b43eac7a29746953277599d9d362edb363e58a1`, independently
  audited in `f1e8bda3a13af120e98fe32de01c83e8b5830286`.
- CKL, `communication_critical_leading_kato_lower_modulus.md`,
  `f396e154f9bfa550a06532c3067e3e5df8b1e95c`, independently
  audited in `141969298b4be2ba6b9e9de3ccd4165facdaf3cd`.

The new ingredient is the uniform-in-D monotone extension and
the resulting fixed-contrast bound BCL8 at the boundary beta.
The unrestricted authoritative research target remains open.
