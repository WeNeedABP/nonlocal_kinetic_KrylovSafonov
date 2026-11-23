# Independent audit of PTO37 v2: price transport and pooled native action

Date: 2026-11-23 UTC. Auditor: `/root`.

**Verdict: PASS, with the sending-price interface explicitly open.**

Read `../notes/challenge_price_transport_and_pooled_native_action.md` in full, exact Git blob `9d9658fc62b7ef59c2feadd6a1236d3d38b14f60`. The root independently reconstructed the conditional Holder bound, pooled Dynkin ledger, and output/contact transfer. Version 2 retains the actual fixed-stage entrance defect, as requested during this audit; only an ideal saturated entrance has zero such defect.

For m=2/p, the output density of the literal source-price joint is `2 R^(p-1) K(v^(m-1)mu)`. Conditional Holder bounds the convolution by `P R^((m-1)/m)`, hence the output by `2P R^(p/2)<=2P`. This is the actual material-price coupling, not a physical posterior pair process.

Summing the two VSL inequalities, integrating on the actual history, and using `v_0+v_1<=1` pays both slots' J and chain birth by `e_0+2D_F`. Their total negative generator part is at most `2D_F`; the total signed generator integral is at most e_0. Thus their absolute generator integral is at most `e_0+4D_F`. The Y bound follows from `|L_qv|<=bJ`. All source and receiving tails remain included.

Applying the output domination to the fixed native action tests yields a Gaussian convolution of those tests under the original prior. Fixed-stage uniform continuity gives convergence to the unweighted paid action. CTP then moves the output test to the exact contact phase using its price-weighted concentration and the same fixed native modulus. The constants and errors have the declared fixed-stage order; no uniform native derivative bound was introduced.

An additional exact extension, useful for continuation, appends the original base posterior at the output. If Xi(dz,dy) is the price joint and `Q_y(dz')=K(y-z')mu(dz')/P(y)`, then the (y,z') marginal of `Xi Q_y` is at most `2K(y-z')mu(dz')dy`, and its z' marginal is at most `2mu(dz')`. Thus actual native action at this posterior source is paid directly, without a Gaussian approximation. This does not provide a sending marginal bound: the source marginal remains `pi(z)mu(dz)`.

The source document correctly keeps that final distinction. Its old uncapped material price can be amplified; neither the output bound nor the pooled ledger alone pays sending-price native action or makes the transported row source feasible. No complete selected-current or new regularity regime follows from this lemma alone.
