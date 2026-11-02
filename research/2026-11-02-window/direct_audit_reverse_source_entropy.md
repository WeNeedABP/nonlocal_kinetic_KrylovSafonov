# Independent audit of reverse source entropy and annular aggregation

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen sources:

- current_reverse_entropy_source_bregman.md,
  5007e48bfa7d942b4b23831442a2ebb1693fe592 (RBE).
- rank_annular_reverse_entropy_aggregation.md,
  ee113e857f0af54334aac6ff55233ce9079e3c51 (ARE).

Outcome: NO_GAP_FOUND in the stated actual-law, fixed-h, buffered-strip
scope. This is an independent reconstruction of the reverse Ito signs,
simultaneous jump, distributional limit, and all-annular scalar algebra.
Neither source claims the missing entropy improvement.

## 1. Reverse dynamics and full source jump

Starting from RTP's reverse martingale representation and differentiating
the exponential weight gives dY=Y dr/h+exp(r/h)dM-dN_left/h. At a physical
source the reverse prevalue is the SRG right trace g and the reverse
postvalue is the predictable physical left trace a. The FULL reverse
jump is a-g. This includes the simultaneous martingale/count jump; the
convex remainder is D_Phi(a||g), with no separate fictitious bare-count
jump remainder.

Reverse Ito, then subtraction of the endpoint entropies in physical time,
gives the negative forward sign on every convex remainder. The source
term c Phi'(g)-D_Phi(a||g), c=1/h, is exactly
Phi(a+c)-Phi(a)-D_Phi(a+c||g). Source compensation applies only to the
predictable incoming function Phi(a+c)-Phi(a). It does not substitute
actual postlabel a+c for the different phase right trace g.

The bounded-curvature assumption, fixed-h supremum moments, and the
quadratic-variation estimate displayed in RBE2 pay localization removal.
All terms are finite for each fixed h. Dividing longer strips into finite
windows preserves both outer entropy faces and cancels only shared faces.

## 2. The observed-current limit

The common-convolution posterior recovery and polynomial domination yield
L1 time convergence of the observed entropy and reaction terms. Thus the
base current converges DISTRIBUTIONALLY to

 dH_Phi+c E[(a-lambda)Phi'(a)]dt.

Combining the exact reverse entropy identity gives

 E sum_source {D_Phi(a+c||a)-D_Phi(a+c||g)}delta_tau-R_non.

This is a finite signed time measure at fixed h. No prelimit total-variation
bound follows, and none is claimed. The source contribution is time
absolutely continuous because SRG makes g a Borel receiving-state
function on the actual source measure. The remaining singular part can
only have the favorable negative sign.

For psi(r)=(1+r)log(1+r)-r, direct differentiation gives

 F_c(a,g)=(1+a+c)log((1+g)/(1+a))+a-g.

Its unique maximum is at g=a+c, equal to D_psi(a+c||a). The elementary
bound D_psi(a+c||a)<=c log(1+c) is correct. It retains the critical
lambda h^(-1)log(1/h) upper scale and does not establish C/h.

## 3. Actual annular colors

SRG may be applied to all jumps in the fixed finite annulus. Its pathwise
right-germ identity then holds for both accepted and rejected categories.
The current independent thinning coin does not alter the underlying phase
path. Predictable compensation likewise supplies the same incoming a at
both categories.

With total row k, true source subrow j, p=j/k, the rejected events really
supply -(k-j)D_Phi(a||g) from R_non. Adding the accepted contribution gives

 j c[Phi'(g)-Phi'(a)]-k D_Phi(a||g)
       =k{D_Phi(a+p c||a)-D_Phi(a+p c||g)}.

I expanded both sides from the definition of D_Phi; every linear and
constant term agrees. Its optimum is g=a+p c. For fixed p>0 the generic
logarithmic maximum remains j c log(1+p c). Taking a=0 verifies the leading
critical order without making an assertion about actual a_h.

For normalized thinning j=theta and source rate theta nu(A), the jump
c_h=1/[h theta nu(A)] gives p c_h=1/[h k nu(A)] and j c_h=1/[h nu(A)].
Thus shrinking theta alone does not improve the fixed-mass entropy scale.

## 4. Scope kept intact

The audits rely on EOS's actual law, RTP's regulated posterior, SRG's
separate left/right trace identification, and true at-jump coin chronology.
They do not imply source-pressure phase coverage, identify g with a+c or
a+p c, remove the low-gap secant, or create a spatial receiving derivative.
The remaining substantive obligation is a lower payment of the actual
source Bregman deficit plus non-source reverse dissipation.
