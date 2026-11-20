# Independent audit of the shrinking age wedge

Date: 20 November 2026. Reviewer: `/root`.
Candidate: SWQ34,
`../notes/challenge_shrinking_wedge_quadratic_balance.md`,
frozen Git blob **3cdaf5671739f34a4c31858ff7b01737618599a9**.

**Verdict: NO_GAP_FOUND in the exact wedge identity, its inner-error
allocation and the stated native necessary tail inequality.** The
favorable signed tail estimate remains unproved.

I read the complete candidate. TQB34, DPW34, TDP34, QFF34 and the
complete TNF34 conservative-carrier argument were read and checked
at their actual use points during this run; the first two and QFF
were independently derived by this reviewer. I reconstructed the
moving-domain integration rather than inferring the signs from the
rectangular formula.

Let F=wM. Since w'=-delta w/h,

    (partial_t-partial_h)F
       =w(P-E_in+Tail+Source)+delta wM/h.

Its boundary integral on the declared wedge is exactly

    Fine-Initial-(1-zeta)Sloping.

The top graph h=H-zeta t has outward unnormalized conormal
(zeta,1); the vector (F,-F) therefore pairs to -(1-zeta)F.
The last physical-time section has zero length. This proves W4
with all four signs as stated. A limiting finite-time section
also has vanishing contribution because M is bounded by the
finite passive mass and e is held positive at this stage.

At each fixed physical t, the prior is the actual fixed mu_t and
the upper age H_t is a numerical bound. The identity
w(h)=w(H_t)(H_t/h)^delta proves W5 by the original DPW estimate.
In particular the coarse contribution is exactly Sloping, with
its global weight. There is no unpriced derivative of H_t and
no differentiated R(h) profile. Choosing kappa so that the two
original inner-error constants fit inside fixed fractions of
1-zeta and delta leaves W7 and the unspent positive actions.

TNF's same conservative law has the exact passive Source=0.
Its continuation after the actual stop is used only for this
source-free forward equation; the live height estimate and the
comparison with conservative cohorts keep the same separately
paid exit error. QFF's bound is uniform on the shorter bounded
time interval and hence still makes Fine vanish when T_e varies
with the fine age. The new slower diagonal SFT34 also satisfies
this same fine-face requirement, although it is not needed for
the wedge identity itself.

At t=0, positive anchor weights and compact anchor locations are
actual native inputs. Strict positivity and continuity of K_h
on the compact set with H/2<=h<=H give a uniform lower bound
for both observed densities on one fixed output ball. Their
quadratic overlap is consequently bounded below there. Since
w>=1 and e<H/2 eventually, W8 gives a fixed positive Initial.
No later-time transition-density lower bound is invoked.

Combining these facts proves W9 in the declared j-first order.
It is a necessary negative-tail lower bound on an assumed native
contradiction sequence, not a construction of such a sequence or
a target counterexample. The wedge removes the rectangular
terminal comparison but does not change the remaining physical
operator. No full theorem or generic adjoint regularity follows
without the strict opposite bound for that signed tail.
