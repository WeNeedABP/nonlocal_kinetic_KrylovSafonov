# Independent audit of JRC36: the actual joint receiving excess

Date: 21 November 2026. Auditor: `/root/height_particles`.
Candidate: `../notes/current_joint_receiver_constrained_height_reserve.md`.
Frozen source: `d183fe9f8597e295607b0f0462d148fdab738808`.

**Verdict: NO_GAP_FOUND in the stated conditional native/current
interface.** This audit covers the complete written note. It does
not prove the receiving-carrier premise, a strict copy-current
discount, or the repository target.

## 1. Scope and provenance of this review

I read the complete frozen candidate and reconstructed its signs,
dual formula, source disintegration, and DHC specialization. I
authored the earlier DHC/BRR/STR inputs; this is therefore an
independent review of JRC's new coupling and excess argument, not
an independent audit of those antecedents. Their separate audits
and exact hashes are retained in the candidate.

Before this review I discussed possible scale-dependent common
receiving windows with the author. I did not derive or edit JRC's
tangent-weighted coupling, formulas J1--J18, or frozen text. This
audit does not certify a new quantitative rate from that discussion.

## 2. The actual mark sign and scalar minima

Writing c=-g'(H)B and d=g(H)B+cH, the exact tangent-subtracted
mark is

    g(Y)B'-g(H)B-g'(H)B(Y-H)
      =B'g(Y)+cY-d.

Both terms in F(Y)=B'g(Y)+cY must be kept before minimization.
The source assumptions ensure c>0: a convex strictly decreasing
positive C1 function tending to zero cannot have derivative zero
at a finite point, since its nondecreasing derivative would then
contradict strict decrease on the remaining half-line.

The separate infimum A is finite and achieved; cY makes the
objective coercive. Its excess R(Y)=F(Y)-A is nonnegative for
every true receiver. Dividing by c gives

    R(Y)/c >= Y-A/c.

For a native receiving pair with Y_0+Y_1>=L, summing and then
using nonnegativity yields J7 exactly. No positive incoming mass
is inferred merely from a lower bound on height. The lower bound
is on the complete tangent-subtracted excess.

For finite L the dual J8 has the correct multiplier sign. The
constraint is L-Y_0-Y_1<=0, so the scalar coefficients become
c_i-eta. For eta>min(c_i), one scalar infimum is -infinity;
the remaining interval is therefore precisely the one displayed.
A strictly feasible positive pair exists, and the objective is
coercive, so elementary convex strong duality applies. At the
endpoint eta=c_min the corresponding zero-slope scalar infimum
can be approached only at infinity, as explicitly allowed. The
L=infinity statement is the monotone limit of the finite ones.

## 3. Tangent weights and the true common receiving law

The channel j(v)rho(u)du is a submeasure of each full original
physical row. Marking it preserves the actual conditional law of
the receiving height given source and u; it does not create a
new receiving value. The same common u is used for both colors.

Multiplication of the source law by j(V)c produces exactly the
measure needed to integrate R/c. If pi_i is dominated by this
measure, restricting the nonnegative integral to pi_i decreases
it. Any coupling of the two actual conditional receiving-height
marginals then preserves both original one-color expectations.
The assumed common-field receiving inequality applies to every
legal paired receiver, hence survives this disintegration.
This proves J11 without an equal-source-mass assumption.

The distinction between outputwise and integrated Brier tests is
correct. In the outputwise case the same frozen beta_i(y) cancels
from the receiving/sending ratio, leaving precisely the kernel
ratio. In the integrated case it is the ratio of the same frozen
positive convolution test. No equality of the two quantitative
couplings is claimed.

The receiving-carrier premise is substantive. Own-height phase
separation does not by itself supply the same-velocity inequality
at these selected actual receiving marks. JRC states this premise
and retains compact/exterior restrictions explicitly.

## 4. The original even row is not replaced

The identity C=g(H)B f_H(log r)+R holds on every original mark.
The full even row is used for the first, possibly signed term.
Only the nonnegative R is restricted to the selected common
channel. Thus there is no use of an even-row theorem on the
generally noneven difference k-j rho. All unselected excesses
remain favorable. This is the main current-level distinction from
an invalid subtraction of a new receiver law.

For the double-exponential weight, -g'(H)<=C epsilon, so the
tangent measures are finite for bounded integrated tests and,
after output integration, for the outputwise kernel tests. Also

    -g'(H)<=C epsilon/(1+epsilon H)^2.

This follows directly from boundedness of
(1+z)^2 exp[-exp(1+z)] for z>=0. The cited BRR reservoir with
R=1/epsilon therefore pays the actual receiving first moment on
the same legal finite channel. This payment is a physical-time
integrated assertion, hence holds on ordinary time slices almost
everywhere; it is not a new bound at an arbitrary selected stopping
time. JRC's finite-excess consequence is conditional on that
finiteness and is stated only as ordinary-time source purity.

## 5. Explicit DHC minimum and the remaining obligation

For Q=exp(1+epsilon H), s=Q+log r, the source tangent coefficient
is epsilon exp(-Q)B/T(1). Substitution of the exact minimizer gives

    epsilon A/c=exp(s)T(1),                    s<=e;
    epsilon A/c=log(s)-1+exp(s)T(log s),        s>e.

The tail bound exp(s)T(log s)<=1/s, including its boundary
specialization exp(e)T(1)<=1/e, proves J17. The inequality

    log(max(e,Q+log r)/e)
       <=epsilon H+log(1+(log r)_+/Q)

has the correct direction. Replacing both ell_i by these upper
bounds in [L-ell_0-ell_1]_+ yields exactly J18.

This is a new positive term above the separately minimized full
physical conjugates. Its tangent-source mass, common-channel
rate, genuine post/pre ratios, native carrier, and source/exit
ledger remain in the statement. No estimate in the candidate
shows that it pays a fixed fraction of the actual adverse copy
action. The stated next quantitative obligation therefore remains
open after this audit.

