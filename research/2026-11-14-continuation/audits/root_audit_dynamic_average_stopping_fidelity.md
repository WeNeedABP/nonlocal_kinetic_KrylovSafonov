# Independent audit of dynamic-average stopping fidelity

Date: 2026-11-14 UTC. Reviewer: /root.
Candidate: DAF v1, `notes/native_dynamic_average_has_arbitrary_stopping_fidelity.md`, exact blob `5ab9e7347759e0ceb81538c13a290a2d068fc5f6`.
Moment-notation clarification: `audits/author_clarification_dynamic_average_moment_notation.md`, blob `159cec391814cfbe11c3da246c0e44765b04a55e`.

DAF uses the actual native transition throughout. The envelope F is a bounded supermartingale before the fixed reward, while U is its harmonic value for that SAME reward. Therefore the drop F-P_sF is nonnegative and bounded by F-U. The velocity smoothing error is pointwise bounded by C l^sigma A_gF. Its average on a future interval of length delta is bounded by C l^sigma/delta times the actual conditional future-work potential, which PSM3 bounds by F-U.

These two facts give both sides of DAF6 with the displayed signs. The bound is pointwise at the starting phase. Consequently, when l^sigma/delta is bounded, the new dynamic average G has binary error at most C h_i, with h_0=F and h_1=1-U. Both h_i are nonnegative supermartingales. Optional sampling and their elementary maximal inequality give the arbitrary-stopping threshold estimate, including simultaneous choices from the stated parameter family. All future intervals must remain before the reward begins.

The intended higher moment in DAF10 is E[(sup error)^p], as the author's clarification specifies. The bound follows by integrating min(1,C d_j/eta) against p eta^(p-1) on the bounded error range; it is linear in d_j for every p>1. A first-moment linear maximal bound is not inferred from that calculation.

No gap found in DAF v1 with the notation clarification. The velocity score belongs to the instantaneous regularization F_l, whereas arbitrary-stopping fidelity belongs to G. Differentiating the actual rough transition in its starting velocity is not authorized by the proof. The exact stable-age alternative follows from SVS with a/delta in place of l^sigma/delta. No spatial communication conclusion follows yet.
