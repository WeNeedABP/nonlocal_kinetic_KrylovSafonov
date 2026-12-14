# Independent audit of the attenuated repair gray clock

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Source: AGC37, `../notes/root_attenuated_repair_price_gray_clock.md`.
Exact audited Git blob: `891e6a7669af448f2d582246bf9b988ab8b6b2dd`.
Verdict: **NO_GAP_FOUND in the gray-mass refinement and unchanged-law
current consequence**. The whole copy and signed-gauge propagation
are not closed by this audit.

## 1. Exact inputs read

Read the full AGC37 source and HDL37,
`repair_low_dual_price_and_gaussian_attenuation_localization.md`,
exact `5eec2f8cf018e87ac78391c4cce0be388cbdb92f`.
Re-read LGR37, exact `68b66e5173ba296d528dba77fa4dbf2a2f27c958`,
and the full APR37 source
`root_positive_hinge_reserve_at_every_penalty.md`, exact
`cbd1fe571124ce29b1371e53141be49c2bcabf7a`.
For APR, this review independently reconstructs its finite-increment
reserve A1, which is the part used in AGC. The separate LSI
complete-current application in APR is not needed for this audit.

## 2. The sender-height factor was retained correctly

On HDL's actual retained debit, pi>0 and d_i<0. Hence h_i<2L,
the opposite cap is H, and nonnegative true receiving values give
|d_i|<=2f_i. The actual hinge obeys P_i<=2a_i, with
a_i=(1-h_i/(2L))_+. Since f_i<=h_i,

    (4/L)|d_i|P_i <=(8/L)f_i P_i
                   <=(16/L)h_i a_i <=16 G.

The final inequality is exactly
2a_i(1-a_i)<=1-a_i^2, whose difference is (1-a_i)^2.
Only the sender's genuine small height is used; no receiver or
output is artificially clipped. At pi=0 the retained price is zero.

G depends on the actual source and its height fields, but not on
the independent observer or output. This is the decisive difference
from replacing a first hinge amplitude by a risk, which would be
invalid in general.

## 3. Full stable integration and observer averaging

After inserting the preceding inequality into HDL D21, all remaining
restrictions can be dropped because the tail indicator is nonnegative.
The ball of radius c S_Q/(|xi|+sqrt(S_Q)) in normalized mark space
lies in the complement of the tail. Integrating the full stable
measure outside that ball gives exactly the two powers in G3.

Under each source Gaussian, the directional score xi is standard
normal. Its sigma moment is uniform, and the CFC moment
E kappa^sigma<=C/tau is independent of the actual physical prior.
Since sigma=2beta and S_Q>=1, the S_Q^(-sigma) term is bounded by
the S_Q^(-beta) term. This proves G4 with the full original mark
measure, including both its singular core and its exterior tail.
No association, posterior pair law, or replacement of the actual
optimizer by a covariance-dependent row is used.

On Fbar-R_hi Gbar>0, the deterministic inequality Gbar<Fbar/R_hi
has precisely the direction in G5. It is a conditional positive-risk
clock; it does not identify that risk with the signed gauge.

## 4. The explicit reserve in the complete current

APR's three-point inequality follows from convexity and the
2-Lipschitz gradient of sum(x_i)_+^2. It gives

    D_theta <=(sqrt(B_joint,a)+2|Delta a|)^2
              <=(1+4/R)(B_joint,a+R|Delta a|^2).

The convex height composition has nonnegative outer derivative,
so every additional composition remainder is nonnegative, including
height-cutoff crossings. Thus B_joint+R B_g>=R/(R+4)D_theta.

On the same actual law, the added height feature's generator is its
favorable source plus its full nonnegative Bregman. The row lower
bound q>=a pays the reserve by spending the entire old constant
floor once. Combining it with HDL D23 and G4 therefore gives G6,
with the displayed R/L source derivative, the unchanged pi source,
and exactly one copy term. No separately retained KHG gain or
second joint floor has been added again.

## 5. Scope retained

The refinement legitimately improves the attenuated repair price
to a source-only gray ledger and exposes its logarithmic-Q gain.
It does not remove HDL's separate C Q omega(Fbar)/tau term. Nor
does it pay the literal copy or guarantee entry into a fine-age
activation band before the signed gauge reaches zero.

Those are real remaining obligations, and the source states them
without replacing Fbar by the signed gauge or taking an untracked
upper-box limit.
