# Fresh audit of the actual-bridge Hellinger action, including its initial germ

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.

```
CANDIDATE_VERSION:
  versions/challenge_hellinger_power_height_source_action_e4c6b27.md
  Git blob e4c6b27eb6437c15eac3222a37ea1e15f36af68d
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent fresh full-source reading and mathematical reconstruction.
  Not formal verification. The exact frozen source bytes were hash-checked.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked all HH1--20 and the actual KW/hidden-germ/BV source interface
  at bounded-height common-carrier scope. Checked the declared conditional
  classifier/history conclusions and the restrictions on limiting claims.
  Did not construct SDR from scratch, prove a complete unbounded-posterior
  compensated rectangle, or close strict coarse communication.
VERDICT:
  NO_GAP_FOUND in that exact auxiliary/conditional scope.
ISSUES:
  No new mathematical gap found. The stated unbounded-height/whole-rectangle
  and strict history/coarse obligations remain open.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  Actual KW current payment by the SAME posterior-weighted birth, retaining
  1/(2p+1), with initial latent disclosure and singular source handled by
  their exact positive output increments rather than frozen derivatives.
SOURCE_AND_HYPOTHESIS_CHECKS:
  Complete candidate read. Complete actual semimartingale source
  duality_actual_semimartingale_height_bridge.md at
  9bfb5918afe47d56e99dd4c26581d91708f5ecf4 read. Earlier exact frame,
  incoming-heat and endpoint-classifier identities named below were read
  in this run; the candidate preserves their hypotheses and limit order.
```

## 1. Version provenance

The earlier audit `mollification_audit_hellinger_height_source_action.md`
reviewed `4fef5a88763a51cc5ba9bd496a6a10340b22afe7`, with a follow-up on
the classifier-corrected `2da800f34720d9c2d8d4e5f3b2290a4c31bb511e`.
Those earlier source bytes were not retained locally through subsequent
edits/compaction. This audit neither reconstructs them nor labels new
bytes with an old hash. It is a NEW full review of the frozen source
listed above. The historical audit remains a record of its own review;
this current audit is independently tied to retrievable exact bytes.

## 2. Convexity and Gaussian normalization

Write F(u)=u^(-p), c=p/(p+1), e=sqrt(a0 a1), and
T_i=e/(2a_i). The identity F'^2/(F F'')=c and weighted Cauchy give
`(a_i')^2/a_i <= c a_i''` along a linear height segment. The Hessian
`Phi_ij=T_i T_j/Phi-delta_ij T_i/a_i` therefore leaves the fraction
1-c=1/(p+1) of the actual latent height second derivative plus the
positive square in HH2. Both posterior derivatives are included.

Actual observation covariance is 2C. The scalar overlap profile
sqrt(beta(1-beta)) has second derivative
`-1/[4(beta(1-beta))^(3/2)]`. Thus added heat B has the HH3 derivative,
and for D=L^T grad its Fisher is exactly
`I=(1/4)integral e |s1-s0|^2`. The antiheat in the original bridge is
therefore exactly -bQ I, without a missing factor two.

## 3. Gaussian tails with unbounded first variations

For `P_i(y,t)=P(|Xi|^2>t|Y=y,i)`, Cauchy gives

    integral e P_i <=sqrt(M_(1-i) integral a_i P_i^2)
                    <=sqrt(M0 M1 P(|Xi|^2>t)).

The observation Gaussian is independent of the COMPLETE feature-weighted
latent prior, so its unconditional score has the same Gaussian law under
either colour. The displayed integral is also <=E. Layer cake against
the minimum of this E bound and the Gaussian exponential tail gives
`integral e E_i|Xi|^2 <=C kappa E log(eM/E)`. This pays HH6--7 directly;
it does not infer any bound on T_i itself.

The incoming-heat extension HH8 uses only coordinatewise monotonicity,
degree-one homogeneity and common-channel data processing, all valid
for Hellinger. It retains the original dilation domination and its b
restriction from `root_incoming_heat_paid_by_native_history.md`, exact
source f5e70eacb0e35dbe14d1f4c0bad4adc738c002aa. The old feature there
is still the literal frozen incoming feature on the original carrier.

## 4. The actual KW and hidden-germ source

On one genuine Q bridge, W is a continuous martingale with bracket
Q A ds. The bounded arithmetic-height martingale is U=E[U_1|F_s].
Hilbert projection onto W stochastic integrals gives
`dU=eta dot dW+dN`, with N orthogonal to W. Hence

    d<U,W>=Q A eta ds,
    d<U^c>=Q |eta|_A^2 ds+d<N^c>.

No pointwise gradient, Markov property, or equality of filtrations is
needed. Convex Ito supplies a nonnegative birth whose continuous part
dominates `(Q/2)F''(U)|eta|_A^2 ds`; jumps of U supply their exact scalar
Bregman remainders. Product Ito with smooth bridge tests yields the
current Q F'(U)A eta in M6/HH9. Since W is continuous, latent revelation
jumps create no position jump or new current term.

The original F_0 germ may be nontrivial. With m=E U_1 on the incoming
mark fibre, the initial disclosure m -> U_0 has mean-zero linear part
and positive scalar remainder D_F(U_0,m). At W_0=0 its Gaussian channel
is unchanged. Conditional on that incoming fibre, its output population
increment is therefore positive pointwise in y. Adding it to the birth
gives the exact total expectation E F(U_1)-F(m), as in M5. This preserves
the original source splitting M12. It avoids an unsupported zero-one
law for the actual initial germ.

## 5. Sharp matrix/source completion on the original carrier

Under the SAME feature-weighted output-conditional prior,

    A_i=E_i A,
    b_i=Q E_i[(F'/F)A eta_i],
    d_i>= (Q/2)E_i[(F''/F)|eta_i|_A^2].

Matrix Cauchy gives `b_i^T A_i^(-1)b_i<=2Q c d_i`. The conditional
matrix A_i is exactly the one in the second-order action. Replacing
it first by an upper ellipticity bound would needlessly lose this match.

Integration by parts produces `(Q/8)integral e Delta dot(V1-V0)` with
V_i=E_i[A Xi]. Its exact decomposition has principal matrix
Abar=(A0+A1)/2 and the stated covariance remainder R. The current is
`integral e Delta dot(b0-b1)/4` and the ACTUAL observed birth is
`S=integral e(d0+d1)/2`.

For eta0=1/[2(p+1)], spending only (1-eta0)S on the two current squares
leaves principal coefficient

    (Q/8)[1-c/(1-eta0)]=Q/[8(2p+1)].

The unused eta0 S is retained. Cauchy on the conditional covariance R,
the score bound in Section 3, and Young's inequality leave
`lambda Q I/[4(2p+1)]` before antiheat. The stated
b<=lambda/[8(2p+1)] gives HH14 exactly. This pays the genuine weighted
source; no once-paid unweighted source is substituted for it.

## 6. BV and singular source scope

At bounded-height COMMON-carrier scope, both features lie between a
positive fixed constant and one. Their output densities therefore have
a uniformly bounded ratio. Hellinger's first variations are bounded on
that cone, so the finite-variation chain follows from M10 by ordinary
positive-output/localization limits.

Only the positive source has singular time variation in that equation.
At a positive output jump the exact entropy increment is the integral
of the varying first variation along the segment from n_- to n_+.
It is nonnegative. Retaining the fraction eta0 of that full increment
is legitimate. Freezing the old first variation at the jump would not
be the exact BV chain; the candidate correctly does not do so.

Different underlying carriers need not give bounded output ratios even
when endpoint heights are bounded. The candidate explicitly retains
local integrability/approximation requirements in that case. Likewise
the unbounded common-carrier cap limit is not inferred from bounded
posterior tests. No absolute unpaired height-generator estimate is
claimed by HH20.

## 7. Full jumps, endpoint classifier, and surviving obligations

In HH15 the two ratios T_i(z')/T_i(z) are the opposite exponentials of
half the log-odds increment, while a_i T_i=e/2. The original scalar
source minimization therefore sums to the exact cosh expression; its
quadratic lower bound follows from cosh t-1>=t^2/2. A COMMON ORIGINAL
row at the same source is essential and is explicitly required.

For actual arithmetic heights, conditional Jensen gives output-by-output
domination by the actual endpoint-feature population. The candidate now
cites the correct endpoint classifier
3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33, E2--E5 and E10--15. Splitting
by any binary classifier gives `integral sqrt(a0a1)<=sqrt(M L)`.
Thus the endpoint full-tail certificate yields the stated p/2 decay;
the perspective risk-log adds one logarithm and is integrable for p>2.
The original native window, fixed-alpha floor, full receiving tails,
outside 1/(br) carrier, and limit order remain explicit.

Finally HH20 follows from -F'(u)<=pF(u), positivity of the actual first
variation, and Euler homogeneity. It bounds the negative paired drift,
not its unpaired absolute generator or arbitrary posterior moment.
The actual unbounded-first-variation rectangle, true faces, and strict
comparison of BOTH histories with the SAME coarse common component
remain open. Neither this audit nor the candidate claims the target.
