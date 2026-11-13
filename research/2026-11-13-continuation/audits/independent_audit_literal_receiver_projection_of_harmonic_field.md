# Independent audit: literal receiver projection of the same harmonic field

Date: 2026-11-13 UTC. Reviewer: /root/current_bound.

Exact source reviewed: HRP v1,
88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71,
notes/literal_receiver_projection_of_same_harmonic_field.md.

Exact interfaces checked:
GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, especially GSR8--10;
NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, especially
NLA14--22 and its original r_0=r birth convention;
BTR-U v2 49bf86b86b85dc08703200a2a3753f6cdb52e1de, read in full;
BTR-H v1 45286c29866f9e90c407c830de4563570dc5a5e6, read in full.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.**
The receiver projection, linear native replacement, and exact remaining
conditional covariance are valid. No transport PDE for the spatial
average and no high-pass cancellation follows from them.

## 1. The receiver and pointwise square inequality are genuine

GSR8 transforms the already marked original product gain into the
actual constant-rate channel a_* eta(y)dy. It is part of the full
natural receiving measure, including the original companion and all
other physical marks. HRP does not install a new reset law.

For a probability eta, expansion of the square gives
int eta |U(y)-U(v)|^2=Var_eta U+|bar U-U(v)|^2.
Restricting the full natural jump energy to the actual product
channel therefore proves HRP3 pointwise at every sender. Integration
against the same natural population proves HRP4.

The variance in HRP4 concerns receiver VALUES of U. It is not the
jump-energy density evaluated under an instantaneous product receiver.
The source explicitly preserves this distinction.

## 2. The fixed future reward pays the absolute receiver error linearly

Before the one future reward support, NLA16 gives the exact binary
affinity identity
|U_t-I|=E[|Y_rew-I| | F_t].
The same optional identity applies at each actual receiving reset
time, with its postjump state. Summing nonnegative terms gives
E sum_(R_k<=T1)|U(R_k,Z_Rk)-I|
 =E[N_T1 |Y_rew-I|].
The NLA final-count input bounds this by C d_j. There is no
independence assertion between count and future reward.

Predictable compensation then evaluates U at the literal receiver y,
with the fixed rate a_* and law eta. The resulting integral is
exactly HRP6, with the original source measure and bit retained.
Because U is bounded between zero and one and I is binary,
|bar U-I|=int eta |U(y)-I| without a Jensen loss.
The triangle inequality and ordinary NLA fidelity prove HRP7.

At the original product birth, r_0=r makes the transformed receiver
exactly eta. Thus the conditional and aggregate equality HRP8 is
valid. It would not be an identity for an arbitrary initial receiver,
which is why the convention matters.

## 3. The fixed-dictionary population comparison has the correct direction

BTR-U8 bounds the frozen reproducer residual by a fixed polynomial
in the observed coordinates, uniformly over the finite dictionary
and without coefficient derivatives. The subexponential endpoint
weights and the fixed auxiliary moments give HRP9. The field
U-bar U is independent of the auxiliary samples after the actual
parent is fixed.

The exact Student-natural path density is
g_S(V_t)/a_0 times exp(-int V_S).
Since the potential is bounded in absolute value, this gives the
needed comparison in the direction
E_original[g_S(V_t) F_t]<=C E_natural[F_t]
for any nonnegative parent observable F_t. Merely using the
one-sided bound of the natural density by the original law would
not give this direction; HRP correctly invokes the full explicit
bounded-potential formula.

Apply that comparison to |U-bar U| and then HRP7. The result is
the linear C_D d_j estimate HRP10 and the exact replacement HRP11.
The physical/horizon integration has bounded multiplicity on the
fixed strip. Uniformity over the finite dictionary also covers its
active selector. The dictionary and observation floor remain fixed
before the native limit.

For HRP12, the elementary bound
|(U-Phi)^2-(bar U-Phi)^2|<=2|U-bar U|
is valid for all three quantities in [0,1]. The same comparison
at the true product birth, using HRP8, pays the aggregate source
loss difference. No switching derivative of the spatial-field risk
has been inserted.

If only the square-energy input is used, HRP3 gives the stated
integrated square error. The squared version of the fixed polynomial
bound in BTR-U8, absorbed by the same endpoint weights and auxiliary
moments, supplies the other factor in Cauchy--Schwarz. This yields
C_D sqrt(d_j), not the stronger linear bound. The latter depends
on the actual counted future-reward identity.

## 4. The remaining covariance is not removed by spatiality

Conditioning under the same finite observed measure gives
E[(bar U-Phi)A]
 =E[Cov(bar U,A | O)]+E[(u-Phi)a],
where u=E[bar U|O] and a=E[A|O]. This is ordinary disintegration;
normalizing the finite measure does not change its conditional
expectations.

For the unrestricted posterior Phi=u the second term vanishes.
For the actual finite dictionary it need not vanish, and HRP keeps
it. Spatiality of bar U does not make the physical source row or
the frozen residual A observable. In particular no conditional
row/color independence has been asserted.

The differentiated ledger remains BTR-H's U ledger. Its negative
large receiving form still contains the TRUE U at the physical
postjump velocity. HRP11 changes only the specified covariance
factor. Replacing U by bar U throughout the harmonic PDE or that
receiving form would require additional transport/receiver estimates
not supplied here.

The useful established reduction is therefore exact: the remaining
high-pass covariance may use the literal spatial receiver average
bar U, with a fixed-model linear native error. Its spatial coefficient
correlation and finite-dictionary refit term remain unpaid.
