# Independent audit: strict log-radius versus power barriers

Date: 2026-10-28. Author: /root/final_coupling_audit/log_power_check.
Audited source: `coupling_pair_strict_log_power_equivalence.md`, Git blob
`c90a4e628e453fbfe728aac2cb78397a47fe6cf8`.
Status: accepted as a conditional generator-level equivalence in the
stated periodic C2 angular class. No existence of a qualifying profile
or of the singular-rate coupling is inferred.

I independently checked the source against the PCS, PPB, and PSR
formulas. The normalization by f(theta) leaves the centered power
increment exactly

    Q_alpha=(exp(alpha h_+)+exp(alpha h_-)-2)/2.

Thus Q_alpha>=alpha Q_H. Both x_+ and min(x,0) are nondecreasing,
and all kernel weights are nonnegative. In particular the favorable
reflection term has the claimed direction: min(Q_alpha,0)>=
alpha min(Q_H,0). The two-point reset term obeys the same convexity
comparison. The power-to-log implication is therefore exact and does
not require differentiation under an integral.

For the converse, the compact-ratio expansion pays both troublesome
regimes. Near eta=0 the exponential remainder is O(alpha^2 eta^2),
which is integrable for sigma<2. At large eta, H grows logarithmically,
and alpha_0<sigma gives an integrable logarithmic-square majorant.
At a selected target u=z, the centered selected remainder is
O(alpha^2|u-z|^2), so its rate factor |u-z|^(-sigma) causes no
continuity gap. The omitted-selected-channel convention at equality
is consistent with the zero continuous generator limit. The PSR
bracket tends to zero almost everywhere as delta tends to zero and
is dominated by the stable kernel; dominated convergence applies
after multiplication by the centered increment. This justifies the
finite open cover of a compact ratio interval by fixed working
actions and then a Borel finite-action selector.

The global weighted derivative assertions are correct. As z tends
to infinity, (log S)' is O(|z|^-1), (log S)'' is O(|z|^-2),
theta' is O(|z|^(-p-1)), and theta'' is O(|z|^(-p-2)); at zero,
p>1 gives a continuous bounded theta''. Thus S|H'| and S^2|H''|
are globally bounded. Small normalized marks remain in a region
where S is comparable to its original value. The far-mark upper
bound uses only positive individual exponential increments, so an
arbitrarily negative h near a large-z cancellation creates no
uncontrolled positive contribution.

The crucial far-tail estimate keeps r_1^alpha exact:

    selected <= -c_0(1-exp(-alpha L))+C alpha,
    L=log(S(z)/A).

After fixing L_0 large, imposing L>=L_0 and alpha L_0<=1 yields
1-exp(-alpha L)>=alpha L_0/2. The same fixed far region therefore
works for every sufficiently small alpha, even though the limit of
the target term itself is nonuniform in z. This avoids the erroneous
uniform Taylor expansion identified in PPB4. The nonselected upper
bound is C alpha uniformly over all ratios, and PSR reflection can
be discarded in this upper bound. Endpoint continuity can also be
verified directly from the PPB3 formula; the reset contributes the
finite negative term proportional to 2^alpha-2 there.

The proof establishes an equivalence only after allowing the control
to depend on the profile and state. It does not establish one policy
that works for every candidate profile. Its finite compact action
selection and fixed far target remain within the stated action
family. A qualifying periodic C2 angular function is still missing
at arbitrary contrast, and actual process construction near singular
selected rates remains a separate obligation.
