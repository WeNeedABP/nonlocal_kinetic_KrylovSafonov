# PARTIAL recovery of the SRE audit: exact visible fragments

Recovery date: 2026-10-26. Recorder: /root/solution_overlap.
This is NOT the original whole audit and must not be represented as one.
No new mathematical investigation or replacement audit was performed.

The original filename was single_reset_entropy_transfer_audit_20261025c.md.
Reviewer /root/signed_transport reported its final Git blob as
c0631ce4086d4b281b8c2faa909b068dc3464753 and final SHA-256 as
2c27cd7614e067e36b2fdc10234e1a8f64cdc31dace9fae2a8ec04dfb1036651.
The final whole bytes were lost from the restored filesystem and are not
available in the agents' compacted context. These fragments cannot be
used to reproduce that hash. The source SRE itself was recovered exactly
at f2782d2082174433c74d4e4fdb1929b94e0d34d4.

Fragment A is copied verbatim from the visible first-100-lines read of
the earlier SRE1--5 audit draft. Its initial frozen-source header refers
to that earlier source version, not the final SRE1--6 source. Fragments
B and C are copied verbatim from later tail reads after the corresponding
extensions had been reviewed. Missing material includes the remainder of
the initial whole audit and the final Section 10 scoped BCU algebra check.

## Fragment A: earlier draft header and complete Sections 1--3

```text
# Whole-source audit of the one-reset entropy and energy transfer

Date: 2026-10-26. Reviewer: `/root/signed_transport`.
Verdict for SRE1--5 below: **NO_GAP_FOUND in the stated auxiliary scope.**
This is a separate written reconstruction, not formal verification or a
claim that the exact research target has been solved.

## 1. Frozen source and review provenance

Candidate: `single_reset_entropy_transfer_20261025c.md` by
`/root/solution_overlap`.

Frozen Git blob at this review: `2fbc4d55fd9c89304380c3b1d99d6323020bc2f3`.
Frozen SHA-256:
`b58a9f143c781c0f621106863c7aa3c6afdbd950240b64b625b1248ae1dec609`.

I read the complete candidate, including the newly appended SRE5, and
reconstructed its probability and PDE calculations. I previously wrote
PTM, which supplies the continuous-pressure context; I also discussed the
compatible tagging and remaining spatial discrepancy with the author.
This collaboration is disclosed rather than presented as an isolated
fresh-start review. The source's original-P raw-hazard clarification was
made by the author before the final frozen version read here.

The existing reviewer `/root/phase_selection/audit_pas/audit_cantor`
independently checked the current marking/entropy interface and SRE5.
Its direct report agreed with the calculations below, including the
left-limit issue and the exact one-tag square identity. That focused
check is additional scrutiny; this file remains my complete-source report.

## 2. The reference tags are compatible with the original law

Under P the augmented jump intensity is K dw dtheta, and under Q it is
(K+j) dw dtheta. Theta is a uniform current auxiliary mark. The tag is
the same pathwise predicate theta<=j/(K+j), and its flag disables j
after the first tag under either law.

The actual tagged intensity is therefore

    P: K j/(K+j),       Q: j.

The Q untagged intensity is exactly K. Under P, ignoring the auxiliary
marks leaves precisely the original path law with kernel K. A tag that
is absent under P has not been introduced, so the augmented Q law is
not singular merely because the first tag is recorded.

For the joint construction, the added reset affects only the first
coordinate. The independent second original coordinate has the same
kernel under P and Q. A simultaneous common-mark jump of both independent
coordinates would need a different reference; that stronger operation
is not claimed in this source.

## 3. Path likelihood and the logarithmic entropy cost

The marked intensity ratio before the flag is 1+j/K, independent of
theta. Its usual likelihood logarithm is the jump sum of log(1+j/K)
minus the integral of j. Taking its expectation under Q gives

    H(Q|P)=E_Q integral [(K+j)log(1+j/K)-j]dw dt.

The scalar inequality is exact:

    (1+r)log(1+r)-r <=r log(1+r)

because log(1+r)<=r. If j/K<=M, the entropy is at most
log(1+M) E_Q integral j. The tag compensator gives
E_Q integral j=E_Q N_tag<=1, including the current tag if it triggers
the admissible stop. Thus H(Q|P)<=log(1+M).

Infinite original jump activity does not prevent this likelihood. For
each fixed strip width the assumptions include a deterministic bound B
on the total j rate. Then

    integral j^2/K dw<=M integral j dw<=MB.

Finite-jump localizations have a likelihood second moment bounded by
exp(MBT), by the compensated-jump square calculation. This finite,
fixed-width bound justifies uniform integrability and removal of that
localization. It is used only for existence of the likelihood formula;
it is not asserted to be uniform as the strip width tends to zero.
The quantitative transfer uses the sharper logarithmic entropy bound.
```

## Fragment B: complete later Section 8

```text
## 8. Checked SRE6 extension: the same receiving velocity at two positions

After the initial review, the author appended SRE6 and narrowly updated
the two earlier scope paragraphs to refer to it. I read the new section
in full and reconstructed it independently. Removing SRE6 and reversing
exactly those two paragraph replacements reproduced both the initial
SRE1--5 SHA-256 and its Git blob byte for byte. No other source change is
hidden by this extension.

Only the first coordinate receives the added reset. Under Q the second
coordinate therefore still has its original generator, even though the
first-coordinate hazard depends on its current state. A common adapted
stop, including the first tag, is legitimate for its bounded martingale.
For its high gap g_1, optional stopping and the original square identity
give

    E_Q g_1(tau)<=epsilon+eta T=delta,
    E_Q integral Gamma_K(g_1)
       <=E_Q g_1(tau)^2+2eta T
       <=epsilon+3eta T<=3delta.

The optional-stopping bound is also available at S wedge tau, where S
is the first tag, so it pays the outgoing second-coordinate gap on the
success event. No entropy loss is needed for this unchanged coordinate.

The actual tag changes only the first velocity. On a successful tag the
second path has no simultaneous original jump almost surely: the added
tag has a dt intensity and the original independent jump times do not
coincide with it. Thus its second-coordinate value in the compensator
is the correct predictable pre-tag value, also equal to its value at S.

The receiving density H is bounded by C times the actual second kernel
on the bounded pre-stop and receiving ranges. Together with hbar_l<=C/l,
the tag compensator therefore gives

    E_Q 1_success |f(S,X_1,U)-f(S,X_1,V_1)|^2
       <=(C/l)E_Q integral Gamma_K(f)(S,X_1,V_1)dt
       <=C delta/l.

This uses the SAME actual first-coordinate receiving mark U; it does
not insert a simultaneous jump into an independent reference law.
Cauchy--Schwarz, the unchanged-coordinate outgoing gap, and the first
coordinate's bounded entropy transfer now give exactly

    E_Q 1_success [f(S,X_0,U)+1-f(S,X_1,U)]
       <=b0+delta+C sqrt(delta/l).

Subtracting this bracket from 1 on the success event proves SRE6.4.
Under log(1/l_delta)=o(log(1/delta)), both b0 and delta/l_delta tend to
zero. The positive lower success probability remains the explicit
geometric hypothesis from SRE3.5.

The stronger conclusion is therefore a common-clock, common-receiving-
velocity observation with opposite near-extremal labels at two actual
positions within l. The unresolved spatial translation estimate is
still required. No equality of these positions, uniform modulus of
the sequence of solutions, or full target conclusion is inferred.

Verdict on the final frozen SRE1--6 source: **NO_GAP_FOUND**.
```

## Fragment C: visible Section 9 tail, beginning mid-paragraph

```text
frozen Git blob is `00871b98ef8ed86fbf0901ec992a04019fa47051`.
It is a separate source; the SRE source hashes above are unchanged.

For at most N added tags, the same compensator gives E_Q integral j<=N,
so the total-ratio hypothesis j/K<=M yields H(Q|P)<=N log(1+M).
For sequential nonoverlapping stages, the integral splits over the
predictable active stages; each has at most one tag and pays
log(1+M_k). Therefore the sum of these logarithms is valid.

I requested the explicit nonoverlap condition before accepting that
sharper stage formula. Concurrent channels share one baseline K and
have ratio 1+sum_k j_k/K; their entropy cannot in general be bounded
by summing the individual one-channel expressions. The author repaired
only the intended sequential-stage scope. This matches the application
of preliminary steering followed by the intense strip reset.

The original-P maximal-gap bound is unaffected by the number of Q tags.
Using the total entropy bound transfers its bounded supremum. In the
Q square identity, the terminal square costs one supremum and each
of at most N negative tag-square differences costs another. Thus the
original energy is at most (1+N)b+2eta T. Each tagged squared increment
is at most the path supremum, giving tagged energy at most Nb. The
combined coefficient 1+2N is correct. For a joint coordinate, only its
own actual tagged changes enter its square identity, while the whole
joint entropy can still be used to transfer its supremum.

Finally, with L=log(1/delta) and l=L^(-a), 0<a<1, finitely many fixed
preliminary ratio bounds plus a strip ratio C/l give entropy O(log L).
The denominator log(1/d_delta)=L-log(1+L) is asymptotic to L. Hence
b=O(log L/L) and b/l=O(log L/L^(1-a)) tends to zero exactly as stated.
This pays the indicated same-U comparison when the second coordinate
was also controlled, but adds no success geometry or spatial matching.

Verdict on the final separate BCE source: **NO_GAP_FOUND after the
explicit sequential-stage scope repair**.
```

## Retained reviewer-message provenance, not replacement audit text

The final reviewer message reported that full SRE1--6 and BCE passed,
while BCU received only a scoped algebra check; its full BFC/GSB
dependency review was separately assigned. The focused second reviewer
/root/phase_selection/audit_pas/audit_cantor reported no gap in the SRE
marking/KL, raw Cox hazard, bounded gap transfer, and one-tag energy
identity. Its separately restored RTB report also reconstructs the SRE6
interface against the exact final source. These reports do not restore
the missing original whole audit bytes.
