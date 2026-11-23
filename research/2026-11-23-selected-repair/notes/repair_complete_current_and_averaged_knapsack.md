# Actual source completion and the covariance-averaged repair program

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **ACK37**.
Status: **self-reviewed exact identities and auxiliary reductions;
independent audit requested**. No target theorem or sublinear-in-R repair
bound is asserted.

## 1. Frozen dependencies and exact scope

All sources below are in `research/2026-11-22-rigorous-transfer/` at
integrated main `fb881e69d8a65f99c6d090b5c3767608730d6bb9`.
The complete sources and their listed version-specific audits were read.

| ID | Note basename | Exact Git blob | Matching audit blob |
| --- | --- | --- | --- |
| JCL35 | `contact_joint_convex_gray_loss_and_height_constrained_selector.md` | `c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58` | `570789198ec9087345d9cfbc75459ab445c54e47` |
| NCA35 | `communication_negative_height_mark_alignment_and_selector_repair.md` | `616db0c2580d130098cb78f1ee33dc29e02be3eb` | `4858011ea38c0183c28b94de071f23fb2f93306f` |
| PGC35 | `contact_pooled_cap_gray_height_and_all_exponential_sources.md` | `d51f6af0382a6a33828fdc439d07c9addbe04fd8` | `80b91d9b118cb35215c0cd1029a93376a3f517d7` |
| NFR35 | `challenge_near_full_constant_floor_decision_reserve.md` | `458d6c63c06528355ea2416674d9b95c0b6781ea` | `dced7109b138086682bf3147b731bcb1a5807614` |
| RTO35 | `contact_revealed_capped_observer_actual_history.md` | `b892602da21bb595d11a16dc13a3cc885e57455c` | `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba` |
| SLO35 | `communication_self_consistent_height_constrained_annular_law.md` | `4ffe43a1adbaaf37816e643bd8aa0240c35c258b` | `21e5fcde59d9c83bca164248e8b13dd51f7f8cb8` |

Fix one classical stage, one finite symmetric controlled annulus E,
one terminal T, and the actual SLO/RTO probability law mu_t. Put
`m=nu/2`, `Q=b-a`, and `q=a+r 1_E`, with `0<=r<=Q` even.
The full stable floor acts on every mark, including E's complement.
Use `Y=partial_t+v.grad_x` and

    L_q f = int q delta_w^2 f m(dw),
    J_i = int |delta_w^2 f_i| m(dw).

The original complementary caps obey `0<=f_i<=H` and
`max(f_0,f_1)=H`. The ACTUAL row satisfies both source inequalities

    (Y+L_q)f_i + delta J_i <= C(t)+eta,                 (A1)

where C is nonnegative and eta>0. These are the actual feasible
constraints, not a substitution of q into an inequality known only for
an original row k. SLO supplies them on the actual law.

Let `u(t)=int_t^S [C(s)+2eta]ds` be the common future buffer and
`fhat_i=f_i+u`. Write `beta=B/H`, `ell=exp(-B)`, and
`s(t)=exp(-beta u(t))`. Then

    (Y+L_q)fhat_i + delta J_i <= -eta.                (A2)

At covariance Gamma, let Fhat_R, Psihat_Gamma and
`bhat_i,Gamma=partial_(fhat_i) C_Gamma` be RTO's actual signed
functional, raw first variation, and height gradients. Take R above
JCL's gradient-sign and NFR's reserve thresholds. In particular
`bhat_i,Gamma<=0`. Bars below mean expectation over the independent
future covariance, before any positive-part operation.

## 2. Exact completion on the same law

At every positive terminal age, the complete derivative is

    d/dt Fhatbar_R
      = int sum_i bbar_i (Y+L_q)fhat_i dmu
        + int mu(dz) int q [Abar - sum_i bbar_i d_i] m(dw)
        - E_Gamma B_copy Nhat_Gamma,                    (A3)

where `d_i=delta_w^2 f_i=delta_w^2 fhat_i` and
`Abar=delta_w^2 Psihatbar`. The original height material derivative
and every receiving value are contained in A3. The equality is just
the first-variation chain rule followed by adding and subtracting
`sum_i bbar_i L_q fhat_i`; it does not optimize a new functional.

Because the source coefficients in A2 are covariance-independent,

    int sum_i bbar_i (Y+L_q)fhat_i dmu
      >= int sum_i |bbar_i| (eta+delta J_i) dmu >=0.       (A4)

NFR/RTO pay the matching covariance copy by the completed constant
floor, at their stipulated observer intensity. Consequently

    d/dt Fhatbar_R
      >= int sum_i |bbar_i|(eta+delta J_i)dmu
        + int mu(dz) int_E r [Abar-sum_i bbar_i d_i]m(dw).
                                                               (A5)

The adverse issue is therefore the COMPLETED excess current. There
is no legitimate additional debit `sum |b_i Yf_i|` after A3--A5.
Conversely, A5 does not say that the completed excess is nonnegative.
Its variable-row linear decision term survives.

All formulas may first be proved on finite mark/covariance cutoffs
and a closed positive-age band. The full background passage uses the
bounded Gaussian backprojections, the fixed classical caps and the
nonnegative NFR Bregman reserves, exactly as in RTO. No full tail is
discarded. If the construction uses a smooth positive-part multiplier,
that multiplier is fixed at the current averaged functional and lies
outside the covariance expectation; multiplication preserves A4--A5.

## 3. Scalar source-completed linear program

At a source with one active cap i, put j=1-i, `D=f_i<H`, and

    d=delta_w^2 f_i,
    p=-bbar_i>=0,
    p_j=-bbar_j>=0,
    c=C+eta-delta J_i-Yf_i-a L_1 f_i.                  (A6)

The only nonautomatic annular constraint is exactly

    int_E r d dm <= c.                                (A7)

The inactive cap has `Yf_j=0`, `d_j<=0` on all marks, and its source
constraint is automatic. Define the covariance-averaged raw value

    V(c)=sup {int_E r Abar dm: 0<=r<=Q, int_E r d dm<=c}.
                                                               (A8)

SLO optimizes A8 on its actual marginal when the fixed-terminal
objective has a positive scalar weight. It does NOT optimize a
separate row for each covariance.

Subtracting the completed constant-floor current from the full
physical derivative, before the covariance copy, gives EXACTLY

    p(c+eta+delta J_i)
       + p_j[C+2eta-a L_1 f_j] + V(c).                (A9)

To verify A9, the active floor source is
`Yf_i+aL_1f_i-(C+2eta)=-c-eta-delta J_i`; multiply by `-p`.
For the inactive cap use `Yf_j=0` and multiply its shifted floor
source by `-p_j`. The bracket multiplying p_j is nonnegative.

Thus the nontrivial scalar expression is

    M(c)=p c+V(c)
        =sup_feasible {int_E r(Abar+p d)dm
                           +p[c-int_E r d dm]}.        (A10)

The second term inside the supremum is favorable constraint slack.
If `c>=0`, the comparator `r=0` gives `M(c)>=0` immediately.
If `c<0`, the term p c is adverse and MUST remain: completion has
not erased the mandatory negative-height constraint.

Strict feasibility gives the ordinary fractional-knapsack dual

    V(c)=inf_(lambda>=0)
             {lambda c + Q int_E (Abar-lambda d)_+ dm}. (A11)

Writing `Dbar=Abar+p d` and `rho=lambda+p` yields

    M(c)=inf_(rho>=p)
             {rho c + Q int_E(Dbar-rho d)_+dm}.         (A12)

The lower bound `rho>=p` is essential. Removing it silently replaces
the raw objective by the completed objective and changes the program.
In particular the raw optimizer is not generally a maximizer of
`int r Dbar` over the same feasible set.

For c<0 one may choose a comparator supported on `{d<0}` with
`int r |d|=-c` (the minimal-height row and strict feasibility ensure
capacity). Its contribution to A10 is

    int_(d<0) r [Abar-p|d|] dm.                        (A13)

This is the precise place where the aligned `p|d|` raw credit cancels
the mandatory source-completion debit. The surviving signed decision
term cannot be cancelled merely by citing an unselected constant-row
identity. NDS35's selected-leading-term obstruction remains consistent
with A13; it was not a lower bound for NCA's entire aligned defect.

At a source with both caps equal H, all unshifted material derivatives
vanish, both paired height increments are nonpositive, and r=0 is
feasible. There is no missing active-index division in that case.

## 4. NCA can be applied AFTER covariance averaging

This observation slightly sharpens the Jensen version obtained by
averaging NCA's already-squared error. Define the actual averaged
backprojections

    phibar_i(z)=E_Gamma [K_Gamma^* exp((-1)^i theta_Gamma)](z).

They still lie in `[exp(-B/2),exp(B/2)]`. The raw averaged unshifted
first variation is exactly

    Psibar=sum_i g_i phibar_i-2sqrt(g_0g_1)
                         +R(g_0+g_1-1-ell).            (A14)

NCA's proof uses only these backprojection values and their receiving
increments. Therefore it applies directly to phibar. At an active
source, on `d<0`, with NCA's same nonnegative feature remainder S,

    Abar >= p|d| + s(R-1)S/2 + s Dbar_R,
    Dbar_R=sum_l g_l delta_w^2 phibar_l
               -(R-1)^(-1)sum_(l,sign)|Delta_sign phibar_l|^2.
                                                               (A15)

Here p is the SHIFTED averaged gradient from A6. The feature remainder
S is unshifted and covariance-independent. The common multiplier s
appears on every unshifted term, as required by RTO.

Jensen gives `|E Delta phi|^2<=E|Delta phi|^2`, so A15 is at least as
strong as averaging NCA with its separate square penalties. This is
only a finite algebraic improvement. It gives no bound of the selected
leading decision curvature by unweighted PGC action.

## 5. Exact remaining research obligation

A3--A15 locate the terms before any absolute value or selected negative
part. They establish neither an R-independent nor a strictly
sublinear-in-R paid-history remainder. The actual q source constraints,
the true prior, the full receiving tails, and the independent covariance
are indispensable in every displayed identity.

Relevant checks read in full: NLR35 `b763218d048e08765da04b1814018b6a2f7c5642`
with audit `58339d1f3636f00bb6b1246bccd7546cbf818c9d`; NDS35
`2e3a9cd61bf3179d56a406677a836794d479fead` with audit
`4b2e053eb204f8c18892537e9561976feac9e2cc`; and JZF35
`aa833b1396099952e5c8ad9373f68eaccf208bbf` with audit
`5d31c5c0733693ff78ba95a809db60776cc17268`. Their instantaneous,
non-native limitations are retained. The unrestricted target stays open.
