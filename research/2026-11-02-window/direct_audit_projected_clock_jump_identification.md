# Independent audit of eventwise projected-clock jump identification

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen source: rank_projected_clock_jump_identification.md,
ae56480adaeb9768feca05fb05a2a6b25bd2c8e1.
Outcome: NO_GAP_FOUND in the selected-law, finite-annulus scope.

## 1. The bounded past label is legitimate

At each actual all-annular event tau, H_tau may be any bounded F_tau
variable, including a function of Delta C_tau. The limiting clock is
adapted, so this choice is allowed. EOS compares its full future law with
the state-conditional label mean at the SAME postphase. The future tail
of each C_ell is intrinsic and excludes its current endpoint; continuity
of C_ell makes that endpoint convention immaterial for its integral.
The sum is integrable by N_ann C_ell(T) and the two L2 bounds.

Fubini converts this actual future-tail equality to the two finite-age
history-tag integrals in JGI3. No posterior formula for H is invoked.
Bounded event amplitudes and the true annular count's bounded predictable
rate give the PJP actual-tag forward increment bound, even though the
amplitudes need not be predictable before their own marks. Thus fixed-h
weak-clock passage applies to both sides. Sending h to zero afterwards
isolates the true postjump atoms of C and yields JGI5.

## 2. State coefficient and entrance atom

Let d be the event-Palm conditional mean of Delta C given postphase.
The right side of JGI5 is E_ann H d. Choosing the bounded sign of
Delta C-d proves that the random clock jump itself equals d at every
actual enumerated annular event, almost surely. The expected-count
null set is a genuine probability-zero event set after enumeration.

Its characteristic is d beta_ann=theta_ann beta_src. The true category
relation beta_src=p beta_ann and the already audited PJP identity
m0=p theta_ann imply d=m0. Thus the jump is eventwise equal to the
coherent entrance atom, with 0<=Delta C<=p. This also makes that physical
annular jump component independent of the weak subsequence.

Actual marked compensation gives its predictable rate integral of
k m0. Since m0<=p=j/k, the rate is at most the original source rate.
No ordinary graph value is inserted at an arbitrary clock point: it is
used only at actual physical jumps through their predictable compensator.

## 3. All finite clock moments

For capped C_n, the bounded future-tail test
p min(C_n(T)-C_n(t),L)^(p-1) may be transferred to D_n. The resulting
identity only needs the finite first clock moment. With
Phi_L(x)=p integral_0^x min(y,L)^(p-1)dy and
min(x,L)^p<=Phi_L(x), Holder gives

 E Phi_L(C_n(T))<=p^p E N_I^p.

Monotone passage in L and then the state cap proves the stated uniform
all-p bound. The limit inherits it by weak lower semicontinuity (or
uniform integrability and the same convex-combination realization).
Deterministic increment moments still have only first-order time decay
in the source-layer limit, so no continuous-clock conclusion follows.

## 4. Remaining scope

The theorem identifies genuine physical annular jumps. Directly from
nu_C=beta_A and predictable incoming graph equality on every finite
physical jump band, the clock has no jump at a physical mark outside
A's source support; countably many bands exhaust all nonzero marks.
Thus any remaining jumps can be at times of continuous physical phase.
Such jumps, their possible normality/renormalization, and the possibility
m0=p are not excluded by the audited argument.

## Addendum: outside-band support and exact kernel split

Revision 1f377af301f47e885a6f62f6156351c2dd6d4069 explicitly includes the
outside-band exclusion already checked above and adds JGI6. I reconstructed
its kernel calculation. At a physical annular jump, the deterministic
feedback factor k and the state-only jump weight m0(postphase) leave the
ordinary incoming past-age conditional law unchanged under predictable
compensation. The current independent source coin contributes p times
its zero-age, actual-mark atom. Thus the J-component's post past kernel
is kappa_pre+p delta_(0,w0), not the accepted-source kernel with unit atom.

The remainder C-J has no atom at any actual source event, so its actual
past-age kernel has no zero-age atom, even if that clock has other jumps.
Adding the two sampled measures and using PJP12 gives exactly

 kappa_src=theta[kappa_pre+p delta_(0,w0)]
                              +(1-theta)kappa_rem.

The coherent Laplace identity and the exact theta=1 optimizer follow.
The last paragraph correctly declines to equate kappa_rem with the source
entrance kernel: the remainder may jump at phase-continuous times where
the reverse posterior has an information jump. Consequently no binary
or zero conclusion for theta follows. NO_GAP_FOUND for the revision.
