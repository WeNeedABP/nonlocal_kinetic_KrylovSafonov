# Independent audit of the exponential mass-padded native current

Date: 18 November 2026 UTC. Reviewer: `/root/alternative`.
Candidate: **EMB31 version 1**,
`../notes/root_exponential_mass_padded_shared_current.md`,
blob `fccaa59496b2f27bb6c799f25835a34772820041`.
Verdict: **NO_GAP_FOUND**, as a complete auxiliary current and conditional
sharp-profile reduction. The signed gate EMB16 remains unproved.

## Exact reviewed inputs

The entire candidate was read and reconstructed. Its unchanged common
folded law and strict native drift are those of CPB v2 and NFC31; its
current and faces use NPR31 v2, blob
`6701e4b48e0e6bda299adf99c30bd9d35faebad4`, previously independently
audited in `alternative_audit_native_power_reservoir_shared_current.md`.
The TKH shape equation and true copy intensity are retained exactly as
in that source. NVD31's current replacement was also read completely
at this use point; it needs only `0<h<=1` and the same original native
budgets, so its use for this exponential feature is legitimate.

The following checks reconstruct the new mass term, exponential product
bound, and the complete face comparison. They do not import a new law,
an independently optimized receiver, or a hypothetical covariance sign.

## 1. Original feature and actual first variations

With `h=exp(-kF)`, the convex chain rule gives

    B h=-k h B F+h integral q(s-1-log s)dnu,

before the favorable fold-corner contribution is dropped. Thus EMB1
gives EMB3 with the complete actual receiver ratio `s=h'/h`. For large
marks the last expression is `h'-h+k h(F'-F)`; the full large receiving
tail is integrable under the stated inherited `2alpha<sigma` bound.
At small marks the established paired smooth-fold passage applies.

For `E_A=16 M+E_Brier`, each first variation is `16+beta_i`, and its
backprojection lies in `[16,17]`. Euler homogeneity and posterior
derivative cancellation are unchanged. The added constant contributes
zero to the frozen physical observation and copy currents, since both
translate or evolve a probability density. Its nonzero contribution
is precisely to the true feature source and to the true weighted mass
at the endpoints.

## 2. Shared receiver minimization and Jensen

Write `a=tau B`, `d=B'-B`, `ell=a+d`, with `tau=1/2`.
The minimized expression is

    ell(s-1)-a log s.

Its critical point is `s=a/ell>0`, and its minimum is
`-d+a log(1+d/a)=-KL(a||ell)`. Here `a>=8` and `ell>=7`, so no
domain or pure-posterior singularity occurs. The resulting divergence
is jointly convex and homogeneous, being KL composed with two linear
maps. The actual translated test satisfies

    B_i(z')=integral G_r(y-Xi_r z) b_i(y+D_r w)dy,

with the very same sender density as `B_i(z)`. Jensen therefore has
the direction in EMB8, and retains the actual original `q h` outside
that averaging. This is the required shared-output step.

The scalar Taylor bound
`KL(a||b)<=(a-b)^2/(2 min(a,b))` follows by writing KL as the Bregman
divergence of `x log x`, whose second derivative is `1/x`. Since
`|beta_i'-beta_i|<=2|u'-u|`, EMB9 follows with constant `2/7`.
This bound is valid for every mark and every source height.

## 3. Complete square and source allocation

The exact frozen physical current is still

    J_q=D_q+X_q.

After applying the preceding Jensen bound, the loss from spending
half of the actual exponential source is at most `(2/7)D_q`: sum the
two coefficient-weighted numerators `N_i` to obtain exactly `N`.
The true TKH copy satisfies

    D_copy<= (a/q_0)D_q<=D_q/8,

because `N>=q_0P` and `a_r<=a`. The remaining coefficient is
`1-2/7-1/8=33/56>1/2`. Thus EMB12 retains one half of the physical
square, all of `S_N`, and one half of `S_Phi`, along the characteristic
`r=T-t`. No second reference Dirichlet payment or separate receiver
optimization has entered this calculation.

At a positive floor, TKH's relative derivatives and the original
classical receiving bounds provide the finite current identities used
in NPR. The true-box removal is a concave finite-removal secant with
first variations between `16` and `17`, so it is nonnegative and at
most `17` times the actual removed receiving `h` mass. The inherited
barrier sends that receiver weight uniformly to zero at expanding
true exits for each fixed exponent and floor. Velocity overshoots
are included; there is no cap or branch sink.

## 4. The nonzero mass offset is paid

The elementary inequality `1-exp(-kF)<=kF` bounds the missing entrance
mass by `Ctheta+o_j(1)`, since `k=theta/alpha`. The unweighted compact
entrance has a uniform strictly positive TKH Brier overlap `e_0` over
the prescribed horizon interval. Brier's original first variations
are in `[0,1]`, so removing that entrance mass costs at most its mass.
This reconstructs

    E_A(0,T)>=16m_*+e_0-C(17)theta-o_j(1).

The fixed small choice of `theta` occurs after the fixed observer and
before the native exponent limit; it leaves a fixed positive gap.

At the fine face, the wrong native branch has original mass `Oalpha`.
Sources with `F>=alpha L_alpha` have exponential weight at most
`exp(-theta L_alpha)=alpha^(theta K/16)`. For the remaining correct
sources, the same raw-bit distance and sharp separation calculation
already audited in NPR applies. The declared TKH central scale is
smaller than their phase separation, and the actual tail is
`O(exp(-c alpha^(-K/2)))`. Bounded Brier first variations therefore
give exactly EMB15. This is compatible with every fixed `K>0`,
including the small fixed `theta` required at the coarse face.

The total weighted mass always satisfies `M<=m_*`. Consequently the
fine functional has upper limit `16m_*`, not zero. The coarse lower
limit exceeds this by a fixed positive number. Integrating EMB12,
first removing the true boxes at fixed exponent/floor and then taking
the native limit, shows that EMB16 would contradict these faces.
The note correctly states this as a sufficient condition, not as a
proved estimate.

## Remaining scope

NVD's replacement continues to remove the immutable-bit and latent-
velocity errors at vanishing total cost; the surviving coefficient
covariance is still spatial and still uses the original sender row.
Neither the mass term nor the source minimization supplies its sign.
The optional full-stable observer is correctly left outside this proved
TKH theorem pending its own integrability and face checks.
