# Independent reconstruction of the Hellinger height-source action

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.

Version follow-up: the author's source
`2da800f34720d9c2d8d4e5f3b2290a4c31bb511e` explicitly incorporates the
Section 5 classifier clarification. The revised section was reread; the
mathematical action and source coefficients are unchanged. The same
NO_GAP_FOUND auxiliary-scope verdict covers that clarified source.

```
CANDIDATE_VERSION:
  notes/challenge_hellinger_power_height_source_action.md
  Git blob 4fef5a88763a51cc5ba9bd496a6a10340b22afe7
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent written reconstruction from the complete source and named
  supporting identities; not formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked HH1--15, finite regularized Gaussian/height calculations, source
  coefficient, classifier passage stated below, and the one-sided scope of
  HH20. Did not construct the original Stein law, close its full compensated
  unbounded-height rectangle, or prove strict coarse communication.
VERDICT:
  NO_GAP_FOUND in the auxiliary identities and conditional conclusions,
  with the explicit arithmetic-bridge classifier supplement in Section 5.
ISSUES:
  HH18 should name the arithmetic-height endpoint classifier when used for
  the actual moving bridge, rather than cite only frozen-feature PH21--24.
  Section 5 below supplies the missing explicit argument. Full source/exit
  limiting obligations remain open exactly as the candidate states.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  Completion of the original matrix current with the ACTUAL posterior-
  weighted source, keeping the coefficient 1/(2p+1).
SOURCE_AND_HYPOTHESIS_CHECKS:
  Complete source, PH source version 13e674b5622671006d849520c148cfacbeca39c2,
  incoming heat source f5e70eacb0e35dbe14d1f4c0bad4adc738c002aa, and actual
  bridge endpoint classifier 3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33 read.
```

## 1. Height convexity and the heat normalization

For Phi(a0,a1)=sqrt(a0 a1), the exact Hessian is
`Phi_ij=T_i T_j/Phi-delta_ij T_i/a_i`. Along a linear latent height
segment, `(a_i')^2/a_i <=p a_i''/(p+1)` follows from
`F'^2/(F F'')=p/(p+1)`. Substitution leaves exactly the positive
fraction `1/(p+1)` in HH2; both posterior variations remain present.

The profile `phi(beta)=sqrt(beta(1-beta))` has
`-phi''=1/[4(beta(1-beta))^(3/2)]`. Gaussian heat matrix C means
actual covariance 2C. Thus differentiation under added heat B gives
the precise Fisher in HH3. With `D beta=beta(1-beta)(s1-s0)`, its
equivalent expression is `I=(1/4)int sqrt(a0a1)|s1-s0|^2`. There is
no missing factor two.

## 2. Unbounded posterior weights and Gaussian tails

Write e=sqrt(a0a1), and `P_i(y,t)=P(|Xi|^2>t|Y=y,i)`. Cauchy--Schwarz
gives

    int e P_i <=sqrt(M_(1-i) int a_i P_i^2)
               <=sqrt(M_(1-i) int a_i P_i).

The last integral is `M_i P(|Xi|^2>t)` under the colour-i feature
prior. The independent observation Gaussian retains the same law after
feature weighting of the LATENT prior. Its tail is Gaussian, so the
square root merely changes the exponential constant. Bounding also
by E and integrating in t gives HH6, with
`log(e sqrt(M0M1)/E)` replaceable by `log(eM/E)`.

This argument never bounds T_i itself. It directly pays the actual
Hellinger-weighted conditional score. The extension of the incoming
heat theorem is valid because Hellinger is coordinatewise increasing,
degree one, and concave, hence has common-channel data processing.
All original mirror and original-dilation premises remain in force.

## 3. The sharp source completion

Under the feature-weighted conditional prior,

    b_i=Q E[(F'/F)A grad U_i],
    A_i=E[A],
    d_i=(Q/2)E[(F''/F)|grad U_i|_A^2].

Matrix Cauchy--Schwarz proves
`b_i^T A_i^(-1)b_i<=2Q[p/(p+1)]d_i`, retaining the same A_i as the
matrix action. Replacing it first by a scalar Lambda bound would lose
this useful coefficient.

One integration by parts gives the exact matrix term
`(Q/8)int e Delta dot(V1-V0)`, where `V_i=E[A Xi|Y,i]`.
The decomposition in HH11 has principal matrix `(A0+A1)/2`; it is
therefore the same matrix used when summing the two current squares.

With `eta=1/[2(p+1)]`, colour i's current plus `(1-eta)` of its source
is bounded below by

    -Q[p/(p+1)] e Delta^T A_i Delta/[16(1-eta)].

After summing, the principal coefficient is

    (Q/8)[1-(p/(p+1))/(1-eta)]
       = Q/[8(2p+1)].

This reconstructs HH12. Spending half this reserve on R dot Delta
leaves `lambda Q I/[4(2p+1)]`, while the HH6 score estimate pays the
remainder by `C_(d,p)(Lambda^2/lambda) Q kappa E log(eM/E)`.
The exact antiheat contribution is `-bQ I`, so the stated restriction
on b gives HH14 with its displayed coefficient and retained eta S.

The proof pays the ACTUAL observed source `S=int(T0B0+T1B1)`, not
its unweighted mass. No estimate of an unpaired signed generator is
hidden in this completion.

## 4. Full-jump reserve

The scalar PH4 minimization is valid for every positive original
transition. For Hellinger, `a_i T_i=Phi/2` and the two first-variation
ratios are `exp(plus/minus Delta_ell/2)`. Summation is exactly

    (p+1)Phi[cosh(Delta_ell/[2(p+1)])-1].

Using `cosh z-1>=z^2/2` proves HH15. This integration requires one
common ORIGINAL source row for both populations at that source.
Observed conditional rows need not satisfy that premise. The source
states this restriction correctly.

## 5. Explicit supplement for the actual arithmetic bridge classifier

For a finite original bridge, let
`U_i(s)=E[1+tau H_i,post|Stein_s]`. The actual endpoint classifier
source at blob `3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33`, E4--E5,
proves pointwise output domination

    n_i^bridge(y)<=n_i^endpoint(y)

under the SAME current bridge, independent Gaussian and future clock.
It uses convexity of u^-p and retains every physical receiver.
Hellinger is coordinatewise increasing, so its bridge overlap is at
most the endpoint overlap.

For a binary classifier with error L, split the observation space
into its two decision sets. Cauchy--Schwarz on each set and once
more on the two resulting terms gives `int sqrt(a0a1)<=sqrt(M L)`.
Applying the source's E10--E15 noise and outside-receiver bounds
therefore proves HH18 for the actual arithmetic bridge too. The
same argument applies to the frozen old feature used in incoming
heat. Perspective Jensen then gives the one-logarithm history bound,
whose displayed large-z certificate is integrable precisely for p>2.

The direct endpoint source should be cited when HH18 is used in
the complete moving-bridge rectangle. This supplement supplies the
argument without adding any native hypothesis. The finite native
window, full receiving tails, and j-first limit remain unchanged.

## 6. Exactly what the source and limiting statements establish

Assume the inherited A>=0, u_i>=1 and `(P+L)H_i<=A`.
Since `-F'(u_i)=pF(u_i)/u_i<=pF(u_i)` and `T_i>=0`, the negative
drift has lower bound `-p tau A E` by weighted Euler homogeneity.
This remains a legitimate bound on the paired displayed expression
even when T_i is unbounded.

It does not show absolute integrability of `K^*T_i` against an
unweighted measure, an unpaired signed height generator, or every
positive source component. In particular a vanished colour may have
an infinite first derivative on re-entry; pointwise conventions at
zero do not justify a full source limit. Gaussian score estimates
pass by their explicit domination; positive Fisher/source terms
permit Fatou only after a uniformly controlled finite rectangle has
actually been obtained. True exit values and all unfavorable faces
must be retained before that passage.

The candidate explicitly leaves that complete compensated rectangle
and its physical/exit limits open. The present audit does the same;
neither the checked local action nor the integrable history bound
constitutes a completed proof of the target.
