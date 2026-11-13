# Addendum reviewing KEC's spatial future-integral variant

Date: 2026-11-13 UTC. Reviewer: /root/native_communication.
Exact new source: KEC version 2,
6ed6d26b89f73dc75b5c90474d4dc2bba45447f2,
Section KEC6a only.

The independent v1 audit remains
6767146ff37bb6939c1f7405012142afdec22694, bound to the exact v1 source
a4a9088aef0551f4871e62fe684f00760c4102cb.

Provenance disclosure: this reviewer suggested the sigma>1 extension
to the author. The following is therefore a separate exact-source
verification of that contributed extension, not a claim of wholly
independent discovery. A root check supplies an additional independent
review if the extension is promoted.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

## 1. Uniform original displacement estimate

For 1<sigma<2 and 0<p<1, the fixed initial Student density has a
finite p moment. Splitting actual velocity jumps at radius R gives
a big-jump probability at most Ct R^(-sigma) and a compensated
small square bracket at most Ct R^(2-sigma). The finite annular
drifts vanish by the original increment evenness. Doob's inequality
and tail integration therefore give
\[
 E\sup_{s\le t}|V_s-V_0|^p\le C t^{p/\sigma}.
\]
Thus E sup_(s<=3t_e)|V_s|^p is uniformly bounded.
Since X_t-X_0=int_0^t V_s ds, KEC24 follows:
\[
 E\min(1,|X_t-X_0|/e)^p
       \le C(t_e/e)^p=Ck^p e^{p(\sigma-1)}.
\]
All original marks remain, and the constant is independent of e.

The true Student path density at 3t_e is uniformly bounded by the
same bounded-potential argument as in v1. It transfers this path
estimate to the same natural law without replacing its continuation.

## 2. Spatial reward and pre-reward energy

The spatial function
theta_e(x)=[1-cos(x/(Te))]/2 equals I at the two exact initial
locations. Its value error at later times is bounded by a constant
times min(1,|X_t-X_0|/e), and hence by its p-th power.
A nonnegative weight of mass one on [2t_e,3t_e] gives the stated
absolute future-reward error. Squared error is at most absolute
error because both values lie in [0,1].

The conditional value of this one future reward is harmonic on the
entire earlier interval [0,t_e], for the SAME full Student-natural
row. Its martingale bracket on that interval is bounded by the total
conditional variance of the future reward, which is at most its
squared error from the initially measurable I. This proves the
Gamma part of KEC26; conditional Jensen gives the fidelity part.
The exact endpoint-g comparison transfers both to the original
JBP weighted expectation, as in the independent v1 audit.

Nothing in this extension changes the observed bit-risk gap:
the actual row, product start, observation and current interval
remain exactly those of KEC1--15.

## 3. Scope remains restricted

The extension improves v1 by using a genuinely SPATIAL future
integral reward, with a positive gap before its support.
However the gap and support length shrink like t_e=k e^sigma.
For a fixed scaled smooth reward bump the amplitude of a_e grows
like t_e^(-1), and theta_e has growing spatial frequency 1/(Te).
The Gaussian observation width e^2 also tends to zero.

Thus this still does not meet NLA's fixed positive future gap,
fixed reward weight and native sharp-profile/selected-row requirements.
It also is not the complete HBA source-to-fine characteristic.
All fixed-dictionary and fixed-observation-order qualifications
in the v1 audit continue to apply.

The verified implication is only the failure of the structural local
bound uniform over this enlarged short-window family. No original
Holder counterexample or failure of the remaining native BTR-H
covariance payment is inferred.
