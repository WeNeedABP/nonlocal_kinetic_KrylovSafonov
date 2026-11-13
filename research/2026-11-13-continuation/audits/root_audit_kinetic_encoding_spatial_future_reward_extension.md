# Independent root check of the spatial future-reward extension

Date: 2026-11-13 UTC. Reviewer: /root.
Source: KEC v2, 6ed6d26b89f73dc75b5c90474d4dc2bba45447f2,
Section KEC6a only.
The v1 core has the separate independent audit
6767146ff37bb6939c1f7405012142afdec22694.
The contributing reviewer's addendum is
e0cd57a85c48641b10294b21d4dc7591f1f1f35b.
Verdict for the added section: **NO_GAP_FOUND**.

For 1<sigma<2 and any p in (0,1), the original bounded even row gives
a uniform p-th velocity maximal moment on [0,3t_e]. The true initial
Student receiver has that moment. Since X'=V,
E min(1,|X_t-X0|/e)^p <= C(t_e/e)^p
= C e^(p(sigma-1)).
The bounded original-to-Student path density transfers this exact
estimate to the same natural row.

The spatial decoder equals I at the two literal initial positions.
A deterministic unit-mass time weight in [2t_e,3t_e] therefore gives
the stated small absolute and squared reward errors. Its conditional
natural value is harmonic on [0,t_e], strictly before the reward.
The martingale bracket over that interval is bounded by the full
terminal reward error, and G<=C s transfers the bracket and fidelity
to the exact weighted original observation. This proves KEC26.
The earlier actual Brier risk gap is unaffected by the changed
choice of the auxiliary harmonic reward.

The extension still has a shrinking gap and time window and a reward
weight of height order 1/t_e. Its spatial frequency, Gaussian width
and any dictionary resolving it also vary with e. It therefore
refutes the stated STRUCTURAL uniform local clock-plus-Gamma bound,
but not a fixed-model bound with a model-dependent Gamma coefficient
taken before the native limit. Nor does it supply NLA's fixed bounded
future weight, the selected native row/profile relation, or the full
HBA source-to-fine chronology. Those distinctions are essential.
