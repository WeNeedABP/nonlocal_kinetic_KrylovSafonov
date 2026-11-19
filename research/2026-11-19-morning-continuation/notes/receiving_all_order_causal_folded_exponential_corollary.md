# The common-folded causal reduction at every nonlocal order

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **ACE32**, version 1.
Status: all-order conditional current and face reduction. The actual
signed reserve-minus-endpoint estimate remains OPEN.

## 1. Exact inputs

Read the complete STC32 source
`alternative_soft_tempered_causal_log_kernel.md`, frozen blob
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, and CFE32,
`receiving_causal_common_folded_exponential_current.md`, frozen blob
`8ca53466ad626f46891cafc082e67213e77e2d1b`. CFE has the independent
audit `alternative_audit_causal_common_folded_exponential_current.md`,
blob `5e2b5a1cfb02fc73ace559ce99cd5dabe91e3750`. STC's independent
packet audit is `native_audit_soft_tempered_causal_log_kernel.md`.

Fix ANY 0<sigma<2, choose 0<a0<min(1,sigma), and fixed b,c>0 with
b<lambda/2. Use STC with m=0:

    M_r=b int_0^r int exp[-(|w|/(c s^(1/sigma)))^a0]
                             delta_((s-r)w,w)nu(dw)ds,
    b_r(w)=b exp[-(|w|/(c r^(1/sigma)))^a0].          (ACE1)

This is the actual full soft-tempered observer, not a truncated
hard-cap surrogate. STC proves its positive smooth probability density
K_r, ordinary kinetic scaling, bounded relative derivatives, and a
stretched-exponential moment of the normalized noise. In particular,

    |L_q^z log K_r(y-z)|<=gamma/r                    (ACE2)

for EVERY original increment-even row 0<=q<=Lambda+lambda/2, uniformly
in sender and output, with the COMPLETE original stable mark integral.
The exact causal identity is CFE2 with the endpoint row in ACE1.

## 2. The unchanged common source and exact current

Keep exactly CFE's common CPB law, immutable original tags, true box
stop, amplified common barrier, and bounded common field

    g_j=exp[-(theta/alpha)(min(W_j,1-W_j)+B_j)].

It is the SAME true receiving value for both tags and every output
and age. Define P_i, E_j, beta_i, Res_j as in CFE3 and CFE5, now
using K_r from ACE1. All source and field hypotheses CFE1 are
unchanged. CFE4's exact exponential identity and the causal commutator
therefore give

    (partial_t-partial_r)E_j
      >=-[gamma/r+(theta/alpha)e_j]E_j
                      +Res_j-E_b,j-D_box,j,          (ACE3)

with the exact full soft endpoint

    E_b,j=(1/2)int dy int b_r(w)nu(dw)
                  [P(y)+P(y+D0w)]
                  [u(y+D0w)-u(y)]^2>=0.             (ACE4)

Unlike hard-cap GSI's isolated logarithm, ACE2 is legal for every
sigma here: its large-mark growth is |w|^a0 with a0<sigma. The full
soft endpoint also has integrable tails. The small-mark and literal
box passages are exactly CFE Section 3; bounded labels, subcritical
barrier growth, and STC's relative derivatives provide their stated
majorants. No new source density or native exponential moment is
being assumed.

CFE9--10's common-receiver Jensen identity holds without change.
One cannot separately spend its improved backprojected logarithm
and the same Jensen remainder. There is no independent shape-dilation
term in ACE3.

## 3. Every face and the exact remaining gate

The compact entrance gives the same positive coarse face for fixed
theta and positive coarse ages. The actual CPB clipped fidelity and
the static good-source deletion remain CFE11--12. At fine age r_f
use exactly CFE's normalized noise cutoff r_f^(-1/(2sigma)). STC's
stretched-exponential tail bounds its removed mass by

    C exp[-c r_f^(-a0/(2sigma))],

which is smaller than every fixed power of alpha when
r_f=alpha^(sigma K). The good-pair proof is unchanged, including
its explicit square-root factor. Thus

    limsup_j E_j(T-r_f,r_f)
       <=C_theta alpha^(theta K/4+o(1))
                          +C alpha^(1-eta)+o(alpha^N) (ACE5)

for every fixed N. Choose theta>4 sigma gamma, then eta in (0,1),
then K>0 with sigma K gamma<min(1-eta,1/2). The weighted fine face,
relative source error, and true box debit all have precisely the
ordered limits proved in CFE14--15. The constant gamma belongs to
this fixed soft observer; it is not claimed uniform as its parameters
degenerate.

Consequently the SAME single conditional gate now applies at every
0<sigma<2:

    liminf_j int_(T1)^(T2) int_0^(T-r_f)
       (T-t)^(-gamma)[Res_j(t,T-t)-E_b,j(t,T-t)]dt dT
                                                      >=-o_alpha(1). (ACE6)

If ACE6 is proved, the actual coarse/fine/source/receiving comparison
gives the sharp-profile contradiction. ACE6 is not proved here.
The positive conditional time/age and receiving terms have not been
replaced by a static arbitrary-prior assertion.

For completeness, STC with any fixed m>0 adds the favorable term
`(m/r)D_(M_r)E_j` to ACE3, where D is the ordinary positive Brier
Levy dissipation of these same observed populations. All constants
and gamma then depend on that fixed m. It is permissible to retain
that term in ACE6, but increasing m is not a free absorption argument.

The established result is an all-order reduction with a complete
full-tail logarithmic clock and no separate shape error. Neither an
endpoint absorption theorem nor the unrestricted target is claimed.
