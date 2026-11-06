# Independent audit: finite-tag likelihood moments and retained actual records

Date: 2026-10-26. Reviewer: `/root/flatness_all_dimensions`.

CANDIDATE_VERSION: `sharp_single_reset_likelihood_20261026.md`, final reviewed
Git blob `b43f2fa25dced7ab73272ad5b1c5f6265a262265`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate actual LLM worker, with inherited
parent research context. The reviewer did not author the candidate. This is
not a fresh-context, expert, or formal-verification certificate. The complete
candidate was read, its marked compensator and killed-weight calculations
were independently reconstructed, and the author repaired two scope/wording
issues identified during review. No previous favorable verdict was used as
evidence.

SCOPE_CHECKED_AND_NOT_CHECKED: RLM1-8 as an auxiliary theorem for the explicitly
given actual stopped jump laws, compatible marks, bounded added rates and
bounded deterministic ratio bounds. The PDE conclusions require the stated
bounded normalized gaps and actual original-law drift/energy identities;
the approximation error remains part of eta. RLM7 uses the product reference
with independent driving jump measures and no simultaneous coordinate jumps.
No construction of the unrestricted target process, crossing probability,
spatial translation bound, or full-target Holder conclusion is certified.

VERDICT: NO_GAP_FOUND in the final frozen version, within this stated scope.

## 1. Frozen sources inspected

- Exact target: `launch_message.txt`, blob
  `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. The question retains all d>=1,
  all s in (0,1), arbitrary measurable increment-even stable kernels, bounded
  classical solutions, and a structural Euclidean interior Holder estimate.
- `single_reset_entropy_transfer_20261025c.md`, blob
  `f2782d2082174433c74d4e4fdb1929b94e0d34d4`: complete SRE1-6, compatible
  marking, actual square identity, and common-U trace conventions.
- `bounded_count_reset_entropy_20261025c.md`, blob
  `00871b98ef8ed86fbf0901ec992a04019fa47051`: complete sequential-stage and
  finite-tag energy conventions.
- Complete RLM candidate, final blob above. Initial reviewed blob
  `5c74df4441e3b459b210c28a895658b510600d7c` was superseded by the repairs
  in Section 6 below.
- Companion `reset_moment_threshold_20261026.md`, blob
  `ad9320911f1dcae9f3462e5da2f03ed5e2992145`, reviewed separately in Section 7.

## 2. Most fragile step reconstructed: the killed likelihood weight

Under P the marked original intensity is K dw dt dtheta. The likelihood
changes it to (K+j) dw dt dtheta under Q. Because a current mark is tagged
precisely on theta<=j/(K+j), the two actual Q channels have intensities

    untagged: K dw dt,       tagged: j dw dt.

This uses the SAME predictable flag and marks under both measures. Introducing
a tag event absent under P would invalidate the likelihood argument; the
candidate does not do that.

For beta=q-1 in (0,1], let W=R^beta until the first tag and let W become zero
at that tag. Before stopping, its continuous differential contributes
-beta J R^beta, its untagged jumps contribute

    R^beta int K[(1+r)^beta-1]dw,

and the killed tagged channel contributes -J R^beta. Thus the total drift
is bounded above by -J R^beta, by concavity of (1+r)^beta. At beta=1 this
is equality. The exact untagged intensity K, rather than K+j, is essential
in this cancellation.

The stopped nonnegative drift inequality therefore gives

    E_Q W_T + E_Q int 1_no_previous_tag J R_-^beta dt <=1.

At the tag the actual final likelihood factor is 1+r, and it stays constant
after that one tag. The tagged compensator bounds the payout by (1+M)^beta
times the displayed occupation term. On no tag, the terminal contribution
is W_T. Adding the two disjoint cases proves

    E_Q R_T^beta <=(1+M)^beta,
    E_P R_T^(1+beta)=E_Q R_T^beta.

Ordinary stopping retains the post-jump likelihood; a tag at the stopping
jump belongs to the killed/payout case. The proof therefore does not omit
overshoots or misclassify a terminal tag.

## 3. Construction, localization, and sequential conditioning

The bounds r<=M and int rK=J<=J0 ensure that the uncompensated logarithmic
jump sum is integrable under P. The local likelihood square drift is
R_-^2 int r^2K<=M J0 R_-^2, yielding the stated crude finite-horizon L2
bound, uniform integrability of stopped likelihoods, and mean one. These
facts justify the change of measure before the sharper argument is used.
For infinite activity one may truncate/localize the stochastic integrals
on the given reference path; no continuity of the coefficient or convergence
of separately constructed coefficient-dependent paths is needed.

The nonnegative killed occupation term passes by monotone convergence;
terminal terms use Fatou. The given bounded-rate construction supplies the
initial integrability. There is no use of an unproved moment bound for the
solution's Gamma energy.

For sequential stages, the conditional one-stage bound applies for every
past because the ratio bound M_k is deterministic. Conditioning on the last
stage start first removes that stage, leaving the preceding likelihood to
the q power; repeat backward. A stage that never starts contributes one.
An active stage ending without a tag still has its nontrivial likelihood
and uses the same conditional one-stage estimate. The argument covers a
fixed finite maximal number of sequential stages for each family member,
not arbitrary overlapping streams paid only by their expected count.

The elementary Holder calculation gives

    E_Q G <=(A_N delta)^((q-1)/q),

for 0<=G<=1 and E_P G<=delta. At A_N delta<=1 the exponent is strongest
at q=2 among the stated range.

## 4. Actual solution energy and the maximal cap

For the normalized nonnegative gap g, the stopped process
g+eta(T-time) is a nonnegative supermartingale under P, initially <=delta.
Its maximum Y obeys P(Y>a)<=min(1,delta/a). Direct layer-cake integration
gives

    E_P Y^4 <= delta^4+4delta int_delta^1 a^2 da
             =(4delta-delta^4)/3 <=4delta/3.

Cauchy-Schwarz with E_P R_T^2<=A_N yields E_Q Y^2<=b_N. In the Q square
identity, the terminal square costs at most Y^2 and each negative tagged
square difference costs at most its pre-tag square, also <=Y^2. There are
at most N tags. Thus the original-K energy is at most (1+N)b_N+2eta T.
Every tagged squared increment is <=Y^2, because 0<=g<=Y. This proves the
separate j-energy bound N b_N and the stated total (1+2N)b_N+2eta T.

The repaired RLM6 has a direct TRUE-submartingale proof, avoiding an invalid
inference from a nonnegative local submartingale alone. Bayes' formula and
the P martingale property give

    E_Q[R_t|F_s]
       = E_P[R_T R_t|F_s]/R_s
       = E_P[R_t^2|F_s]/R_s >=R_s.

All products are integrable by the global L2 bound, and R_s is strictly
positive. The maximal inequality then proves Q(sup R>L)<=A_N/L. On the
same event B={sup R<=A_N/epsilon_cap}, pathwise domination R_T 1_B<=
A_N/epsilon_cap proves the linear transfer for every nonnegative path
quantity, including unbounded original Gamma energy. No PDE or optional
stopping identity is claimed under the restricted measure 1_B Q.

## 5. Same-U comparison and remaining target obligations

Under the repaired product reference, a first-coordinate tag leaves the
second coordinate unchanged. Its P receiving intensity is

    K_0 j_final/(K_0+j_final) <=j_final<= (C/l)H(u).

Using H<=C K_1 gives the original-law trace bound Cdelta/l from the second
coordinate's original Gamma budget. This argument uses domination of the
P mark law; it does not incorrectly identify that law with H. Under Q the
unrestricted current receiving law is H, but after restriction by B no
such independence is used.

Multiplying the full nonnegative trace by 1_B and applying terminal
likelihood domination yields C A_N delta/(epsilon_cap l). The two endpoint
gaps are controlled in the same way by original optional stopping at the
actual tag, using post-jump values. Cauchy-Schwarz then gives exactly the
two errors in RLM7.5. The records retain a common physical clock, common U,
both actual positions, and all original residual noise.

If A_N<=C l^(-p), l=delta^a, and 0<a<1/(p+1), the endpoint error has
power 1-ap>0 and the squared common-U error has power 1-a(p+1)>0.
This checks the claimed polynomial strip regime. A uniform success
probability and actual position matching within l remain independent
geometric premises. Spatial translation control must hold for these SAME
path-restricted records. Translation regularity of some unweighted record
does not survive arbitrary measurable restriction automatically.

## 6. Issues found and repaired

1. Initial RLM4 said empty or aborted stages contribute one. An active
   no-tag stage generally has a nontrivial likelihood. The final source
   now distinguishes unstarted/zero-addition stages from active stages
   stopped without a tag. The product theorem itself is unchanged.
2. Initial RLM7 did not explicitly exclude simultaneous jumps in a general
   coupled reference. Its compensator proof needs the second coordinate
   unchanged at a first-coordinate tag. The final source expressly uses
   the SRE product reference with independent driving jump measures and
   no simultaneous coordinate jumps.
3. The final source adds the direct conditional proof in Section 4 above
   to justify that R is a true Q-submartingale. This closes a potential
   localization ambiguity without any extra hypothesis.

No remaining material issue was found after these changes. This statement
does not certify a target solution or correctness of unrelated repository
claims.

## 7. Separate companion audit: exact higher-moment threshold

The complete frozen RMP companion was also checked. Its killed drift for
beta>=1 is -R^beta j d_beta(r), where

    d_beta(r)=1+beta-[(1+r)^beta-1]/r,   d_beta(0)=1.

The secant term is nondecreasing in r, so d_beta(r)>=d_beta(M). When
d_beta(M)>0, survival plus tag payout gives the bound
(1+M)^beta/d_beta(M); this ratio is >=1 since d_beta(M)<=1. Crude finite
moments for construction follow from
int[(1+r)^p-1-pr]K<=C_(p,M) J, so this use above q=2 is legitimate.

For constant r=M and added rate J, the untagged survival expectation is
exp(-d_beta(M)Jt). Integrating the tag payout reconstructs RMP2.1 exactly,
including the linear formula when d_beta(M)=0. The limit as JT->infinity
proves both sharpness of the finite constant and failure of any universal
duration/hazard-independent bound when d_beta(M)<=0.

The strictly convex equation for beta_*(M) has one root above one. For
M>1 that root lies below two, since the defining function at beta=2 is
M^2-M>0. Dividing its defining equation by M then shows
(beta_*(M)-1)log M->log2. Thus the asserted large-M threshold asymptotic
also checks. Conditional stage iteration is the same as in Section 3.

COMPANION_VERDICT: NO_GAP_FOUND for RMP1-3 at the frozen companion hash.
This is an exact moment-range result, not a geometric or Holder estimate.
