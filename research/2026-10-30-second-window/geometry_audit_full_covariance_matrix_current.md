# Independent audit: full Gaussian covariance current and the ordered face

Date: 2026-10-30. Auditor: `/root/matrix_pressure_trace`.
Verdict: **NO_GAP_FOUND in the exact current and covariance calculations.**
The positive Gaussian gain and the full source coercivity remain the
explicit interfaces stated by the source; this audit does not upgrade
those interfaces to a completed entropy proof.

Frozen source: `root_full_covariance_matrix_current.md` (FCM), Git blob
`b528db68bfa9fc4b2d5c25252184e31d733259ee`.

## AFC1. Current and covariance conventions

FCM uses the ACTUAL Gaussian covariance S, not the heat matrix with
Gaussian covariance 2S. For

    S=[[e,b],[b,v]] tensor I_d,

the score identity is

    (b partial_yi+v partial_ai)G_S=(w_i-a_i)G_S.

Multiplying by the unchanged raw feature `(1,w)(1,w)^T` and
integrating proves FCM1 with the displayed plus signs. Its covariance
derivatives are `partial_e=(1/2)Delta_y`,
`partial_v=(1/2)Delta_a`, and `partial_b=sum_i partial_yi partial_ai`.
Both off-diagonal covariance entries contribute to the last derivative.
Thus the exact physical covariance drift is `2b partial_e+v partial_b`,
as in FCM3. No velocity feature is held fixed through an actual jump in
the collision term.

The integrated entropy bound FCM4 also checks. Conditional on the
displayed observation, V=a-Z_v; hence its conditional covariance equals
that of the velocity observation noise. Averaging gives a matrix bounded
by `v mass I`, even without an unconditional V second moment. AM--GM
for the covariance determinant and Jensen for d alpha<=1 give the
claimed bound. Global current localization still has to use either the
already available GMS moments or the explicitly retained localization
argument; FCM states this qualification.

## AFC2. The Schur variance and the gain mixture

The conditional factorization is

    G_S(y-x,a-w)
      =g_e(y-x) g_(v-b^2/e)(w-a+(b/e)(y-x)).

The center is therefore `a_tilde=a-(b/e)(y-x)` and the conditional
variance is `R2=v-b^2/e`. The sign and the distinction between R2 and
the marginal variance v are both correct.

Assume the pointwise Gaussian projective gain asserted in FCM3, in
its centered normalized feature coordinates. Conjugating that positive
matrix to raw features produces a positive moment matrix whose scalar
entry is comparable to the gain weight and whose velocity Schur
covariance is at least c R2. The lower covariance follows by minimizing
the quadratic form over its constant coordinate; a Loewner lower bound
by the centered reference matrix and an upper bound on its 00-entry
suffice. Positive mixtures over latent x retain this covariance bound:
their covariance is the weighted within-component covariance plus the
nonnegative covariance of component means.

This does not make a_tilde independent of latent x, and does not replace
R2 by v.

## AFC3. Velocity heat payment

For H symmetric, the scalar
`H_00/M_00` equals a unit-vector quadratic form of
`K=M^(-1/2)H M^(-1/2)`: use the unit vector
`M^(1/2)e_0/sqrt(M_00)`. Its square is therefore at most tr(K^2).
The homogeneous Hessian formula in FCM9 is the same trace-zero
calculation as RPE1 with the scalar reference M_00 rather than tr M.
It gives the stated upper bound by a structural multiple of
`alpha f_alpha tr(K^2)`.

The matrix Cauchy--Schwarz inequality in FCM8 follows from the positive
block matrix of the Gaussian score and the raw feature. In normalized
coordinates its remaining integrand is a Gaussian polynomial times
`R2^(-1)`. The assumed two-sided stable-tail gain dominates this
polynomial; congruence and integration preserve the Loewner bound.
Consequently the heat coefficient is `R2^(-1)` while the negative
source coefficient is `R2^(-sigma/2)`. Their ratio gives exactly

    |v'|<=c R2^(1-sigma/2).

This verifies the source-term payment interface. It does not drop the
gain's scalar entry, the normalization derivative, the scalar loss,
or physical endpoint terms from a complete entropy balance.

## AFC4. The two covariance curves

Let k=2/sigma and h=T-t. For the all-zero kinetic cone in FCM11,
direct differentiation in physical time gives `b'=v` and `e'=2b`.
Its determinant is positive, and

    R2/v=1-(k+2)/(2(k+1))=k/[2(k+1)]=1/(2+sigma).

The heat/source ratio is
`k A^(sigma/2)(2+sigma)^(1-sigma/2)`, so choosing the fixed A small
enough pays the stated heat interface.

For the ordered-face curve FCM13, the covariance is the sum of the
positive kinetic-cone covariance and the positive semidefinite matrix

    v0 [[h^2,-h],[-h,1]] tensor I_d.

It is therefore strictly positive for h>0. Expanding its quotient gives

    b^2/e=v0+[2A/(k+2)]h^k+O(h^(2k)),
    R2=[A k/(k+2)]h^k+O(h^(2k)).

Thus FCM14's coefficient k/(k+2) is correct. R2/v tends to zero even
though v tends to the retained positive observation variance v0.
Uniform source coercivity from the all-zero cone cannot be transplanted
to this face by changing the variance symbol.

## AFC5. Scope

Keeping the signed mixed covariance derivative genuinely removes the
absolute cross-current debit. The remaining degeneration is in the
actual conditional Gaussian variance seen by a velocity jump, so it
is not merely a defect of Young's inequality. The scalar Young
characteristic has the positive heat-derivative sign recorded in FCM6.
The separate scalar boundary-layer diagnostic GBL is consistent with
that sign. Neither exact current alone nor these covariance identities
pay the ordered raw spatial trace.

## AFC6. Full-stable periodized integration update

The updated source identifies CGR by its actual filename and periodizes only
the observed spatial coordinate. This update checks. For every lattice
summand, the Gaussian score and covariance heat equations retain exactly
the same coefficients; summation therefore preserves FCM1--3. At fixed
velocity center, the periodized kernel and all required derivatives are
bounded velocity tests after multiplying by the finite polynomial raw
features. This follows also by factoring out the Gaussian velocity
marginal of variance v: its conditional spatial Gaussian is smooth and
periodic. Positive gain mixtures retain conditional velocity covariance
at least c R2, and the velocity noise still has marginal variance v.
The scalar entropy bound and its center-tail truncation consequently
remain the CGR bounds. The free spatial current integrates to zero for
each fixed velocity center on the torus, before removing that center
cutoff. No large jump is suppressed and no original velocity moment is
introduced.

CGR1 now supplies the Gaussian positive-gain interface assumed in AFC2--3
for the full stable law. The complete ordered-face coercivity is still
missing; this update closes the stated integration/gain prerequisites
without changing the verdict on that final trace.
