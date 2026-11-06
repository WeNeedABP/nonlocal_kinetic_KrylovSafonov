# Audit of the actual branch/reveal entropy reduction

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate: `actual_branch_reveal_entropy_cancellation_20261026b.md`.
Frozen Git blob: `ff2fead31637853bb4174fe3162352e4591fc8cf`.
Verdict: **NO_GAP_FOUND** in the all-dimensional branchwise bounds,
complete reveal identity, signed/absolute rectangle conclusions, and
the stated limitation of a finite-horizon CIC application to EBG.

Provenance: the child author and this reviewer independently reconstructed
the reveal/current relation during the shared investigation. The reviewer
supplied the stronger signed-branch consequence and its absolute-value
deduction during review. The candidate explicitly records that provenance.
This is separate mathematical scrutiny, not blind method independence.

## Reconstruction

1. The initial branch partition is fixed, equiprobable, and retained along
   the SAME continued phase law. It is not survival conditioning and not
   a new pair sampled at every time. NCL conditionally on I gives each
   deficit delta_i and energy <=8delta_i. Their weighted average is exactly
   the mixed delta. No inverse branch-survival mass is introduced.

2. For branch i, |R_i-i|<=2E_i|b-i| at every copied covariance. Hence
   |v-EI|<=2delta uniformly in t,h. This yields the complete boundary
   bound |B_v|<=4delta[(1-h_0)+T]. Revealing I can nevertheless change the
   mixed entropy by order one; small within-branch variance does not imply
   a small reveal defect.

3. Completing the square in the passive first variation gives exactly
   T_i=E_i(b-m(O))^2-E_i(b-m(O+J))^2. Its positive part is at most the
   pre-observation posterior variance and therefore at most Var_i(b).
   The independent centered-Gaussian Taylor bound is O(q ell): both
   Gaussian state and attached-colored density shifts have that L1 bound,
   since the attached label remains frozen under the Gaussian derivative.
   No derivative of a rough label, kernel or prestate map is used.

4. Splitting the full stable q integral at q=A_h(theta)Var_i(b) gives
   C A_h(theta)^(-alpha)Var_i(b)^(1-alpha). SCM makes its copied average
   C h^(-1)Var_i(b)^(1-alpha), uniformly over directions. The finite
   angular measure and concavity of x^(1-alpha) then give ARE2.1. All
   current sizes are included. AVI's all-dimensional amplitude telescope
   independently pays each branch insertion by C Var_i(b), yielding
   ARE2.2 and the stated complete positive-part bound.

5. For a fixed channel, differentiating the exact reveal defect gives
   T_mix=sum w_i T_i-d_dot_pass. Subtracting its values at the two
   Gaussian covariances gives, with the correct sign,
   L_mix=sum w_i L_i-[d_C-d_(C')]. Adding the two identities gives ARE3.3.
   The candidate now explicitly distinguishes these per-channel quantities
   from their full current/copy/amplitude integrals in the evolution
   equations. The copied insertion cannot be discarded or mistaken for
   a current-channel time derivative.

6. Subtracting the two ACTUAL localized balances gives
   (partial_t-partial_h)D=R_D+E_rev-E_mix. Both errors are single finite
   signed measures on h in (0,1), with total variation bounded by
   C sqrt(T delta)+C delta. Weighted Cauchy--Schwarz is sufficient for
   the revealed branch errors; there is no requirement that the two
   branches share actual clock histories or Brownian marks.

7. The revealed balance itself gives the constructive signed estimate
   |P_rev(h_0)|<=C sqrt(T delta)+C delta uniformly as h_0 decreases.
   Each branch's bounded-label zero-noise trace exists and the paid error
   has finite full-h variation, so the signed limit exists. Removing its
   finite nonnegative insertion also gives a signed first-variation limit.
   This is an actual-evolution conclusion, not a frozen-prior estimate.

8. The stronger finite-h absolute bound is legitimate but needs BOTH
   inputs: |x|=2x_+-x, the branchwise positive bound and the signed bound
   in item 7. It yields
   sum w_i int|P_i|<=C T log(1/h_0)delta^(1-alpha)
                        +C sqrt(T delta)+C delta.
   Since T_i=P_i-L_i, the insertion estimate gives the same bound for
   sum w_i int|T_i|. CIC alone did not assert this absolute estimate;
   the candidate correctly records the additional actual-law argument.
   No absolute bound uniform at h_0=0 is claimed.

9. The exact boundary identity B_D=B_v-B_u shows why these bounds do not
   close EBG. If B_u has a positive order-T gap, B_D is negative by that
   same amount up to the O(delta) revealed boundary. In the mixed passive
   balance the contribution is -B_D, with the POSITIVE order-T sign.
   Substituting the revealed balance merely recovers the original mixed
   equation. Nonnegativity of D supplies no sign for its full rectangle
   boundary or for its passive/copy derivative.

## The copied-horizon choice is a distinct open issue

Data processing gives u(t,h_0)<=u(t,0), even when the label is latent after
exit. Thus zeta(h_0)=int[u(t,0)-u(t,h_0)]dt is nonnegative and tends to
zero by the known trace limit. Removing the initial h interval changes
the horizontal boundary by at most h_0, so
B_u(h_0)>=B_u(0)-h_0-zeta(h_0), with the stated signs.

The available trace convergence is individual, without a structural rate
in delta. Choosing h_0=exp(-delta^(-beta)), beta<1-alpha, makes the CIC
logarithm inexpensive but does not prove the required trace closeness.
The two-atom static benchmark correctly demonstrates why within-branch
variance alone supplies no such rate; it is explicitly not an actual
bounded-source evolution. Even a new uniform trace rate would leave the
order-T reveal boundary from item 9. The two obligations are separate.

No further correction is required. The root target and the signed
mixed-population current estimate remain unresolved.
