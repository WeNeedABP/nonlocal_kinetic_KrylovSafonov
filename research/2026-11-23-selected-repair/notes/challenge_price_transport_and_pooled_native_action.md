# PTO37 — Price transport has a paid native action marginal

Date: 2026-11-23. Author: proof_frontier.
Status: proved same-law output-marginal domination, pooled native action
ledger, and contact-phase action bound. The sending-phase row difference
is not paid by this result.

Version 2 retains the actual fixed-classical entrance defect explicitly.
The exact first version `f051a620f4a36f3400ccc4f12871c6804f4031ff` is
preserved at `../versions/challenge_price_transport_and_pooled_native_action_f051a620.md`.
This clarification was requested by the root during independent review.

## 1. Exact scope and sources

Use the actual VSL37 powered-cap law, source
`potential_powered_cap_source_law_and_chain_birth.md`, exact
`2e9f66627ea66e4c359768e9340fdaa44491b746`, independently audited at
`a82520906316c53dc24b79808e63cf842ae925ea`. The fields remain

    u_i in [0,1], u_0 u_1=0, v_i=u_i^alpha, alpha fixed,
    A_q v_i >=-F(t)+delta_v J_i+rho_v B_i,
    A_q=Y+L_q,  a<=q<=b.                              (P1)

Here `J_i=J_(v_i)` is full absolute paired curvature, `B_i` is the
full original u-to-v chain birth, and `F=alpha C_cap/H+eta` includes
the honest scalar and approximation forcing. Neither J nor B discards
receivers outside a cap. All results are on one fixed positive
elapsed-time and observer-age band with the actual original prior mu_t.

The contact-phase input is CTP37,
`repair_price_weighted_contact_map_and_source_transfer.md`, exact
`c6b8dca51a30f7fe125a7f06ea27cfee118b6c7e`, independently audited at
`a6e6c13debf3e49b60d540ff2d8ea980e05d739c`. It uses NPP/NBO on this
same law. BPS's fixed-stage full-stable continuity input is
`a9222b89189df8ed8c60e776dec5601e64571eb4`.

The output-marginal observation and pooled ledger below were found
independently by this author and the potential worker. The latter
confirmed the same calculation before this source was frozen. This
shared origin is explicit; a subsequent review by that worker is not
independent discovery of these two ideas.

## 2. The material-price joint has a dominated output marginal

At a slice let `m=2/p`, `0<p<=1/4`, and `Gamma=p Sigma`. For slot i,

    P=K mu, A_i=K(v_i^m mu), R_i=A_i/P,
    B_i^obs=K(R_i^(p-1)),
    pi_i(z)=2v_i(z)^(m-1)B_i^obs(z),
    rho_(i,z)(dy)=K(y-z)R_i(y)^(p-1)dy/B_i^obs(z).

The superscript obs distinguishes this Gaussian backprojection from
the chain birth B_i in P1. Define the literal price joint

    Xi_i(dz,dy)=pi_i(z)rho_(i,z)(dy)mu(dz)
              =2K(y-z)v_i(z)^(m-1)R_i(y)^(p-1)mu(dz)dy. (P2)

Its source marginal is exactly `pi_i mu`. Conditional Holder in the
BASE Gaussian posterior gives

    K(v_i^(m-1)mu)(y)
          <=P(y)R_i(y)^((m-1)/m).

Since `1/m=p/2`, its OUTPUT marginal satisfies

    Xi_i(dy)<=2P(y)R_i(y)^(p/2)dy<=2P(y)dy.           (P3)

This is stronger than only the scalar bound `int pi_i<=2mu(1)`.
It is valid for the exact amplified material weight, with no lower
feature cutoff and no resampled physical history. For any nonnegative
measurable source test f at the output,

    int pi_i(z)E_(rho_(i,z))f(Y)mu(dz)
          <=2int P(y)f(y)dy=2int Kf(z)mu(dz).         (P4)

## 3. A pooled full-action ledger on the actual history

Normalize the constant mass to M; equivalently keep cohort masses in
every integral. Put `W=v_0+v_1<=1`. At the initial time s of the band
assume its actual gray defect is

    int [1-W(s,z)]mu_s(dz)<=e_0.                     (P5)

At an ideal saturated entrance e_0 is zero. A fixed classical native
entrance generally has an actual small defect, bounded using its own
height by `alpha E f_i/H`; that defect remains in e_0. On a later common
band VSL's own-cohort ledger supplies an explicit `O(alpha/H)+O(eta)`
defect in addition to the true entrance defects. Distinct cohort
entrances can be treated separately and added with their true masses.
No common fictitious entrance is introduced.

Let `D_F=M int_s^t F(r)dr`. Sum P1 and use Dynkin's formula with the
same established stopping and full-tail cutoff passage as VSL. Since
`int W(t)dmu_t<=M` and `int W(s)dmu_s>=M-e_0`,

    delta_v int_s^t int (J_0+J_1)dmu_r dr
      +rho_v int_s^t int (B_0+B_1)dmu_r dr
                             <=e_0+2D_F.             (P6)

This pays BOTH slots on the pooled original law, including the other
slot's incoming births. It is not merely the own-cohort J_i estimate.

Each `A_q v_i>=-F`, so the sum of its negative-part integrals is at
most `2D_F`. The total signed integral of their sum is at most e_0.
Consequently

    int_s^t int (|A_qv_0|+|A_qv_1|)dmu_r dr
                             <=e_0+4D_F.             (P7)

Because `|L_q v_i|<=b J_i`, it follows that

    int_s^t int (|Yv_0|+|Yv_1|)dmu_r dr
                <=e_0+4D_F+(b/delta_v)(e_0+2D_F).    (P8)

In particular, for the fixed nonnegative native tests

    T_j=|Yv_j|+J_j+B_j,

we have

    int_s^t int (T_0+T_1)dmu_r dr
               <=C_(b,delta_v,rho_v)(e_0+D_F).        (P9)

This does not assert an original J_(u_i) or Yu_i estimate. It is a
ledger for the same powered fields whose source feasibility is P1.

## 4. Output and contact-phase native action are small

At a fixed classical stage the T_j are bounded and uniformly
continuous in phase on the band. The full-stable continuity of J and
B is the BPS estimate; Yv has its fixed native modulus. Thus

    e_p=max_j sup_(r,z)|K_(p Sigma_r)T_j(r,z)-T_j(r,z)| ->0. (P10)

This is an approximation of fixed source tests, not a regularity claim
for q or mu. The covariance matrices range over the same fixed compact
positive band. Combining P4, P9 and P10 gives, for either slot i,

    int_s^t int pi_i(z)E_(rho_(i,z))[T_0(Y)+T_1(Y)]dmu_r dr
           <=2C(e_0+D_F)+4M(t-s)e_p.                 (P11)

CTP's exact contact phase for slot i is

    F_(i,p)(z)=z-(2-p)Sigma_r grad log v_i(z),  u_i(z)>0.

CTP proves price-weighted concentration of the full old conditional
output at this phase. Apply it to each bounded uniformly continuous
T_j. For a fixed a>0, split `|Y-F_(i,p)(z)|<=a` and its complement;
the first part costs the fixed modulus of T_j times `int pi_i<=2M`,
and the second costs its sup norm times CTP's weighted probability.
Taking p to zero and then a to zero proves

    int_s^t int pi_i(z)[T_0(F_(i,p)(z))+T_1(F_(i,p)(z))]dmu_r dr
                     <=C(e_0+D_F)+o_stage(1).          (P12)

The error is uniform over the declared actual laws and positive bands.
Thus every absolute fixed native source component at the contact
phase is paid by the unweighted native action ledger, even when the
contact displacement stays nonzero.

## 5. What this removes, and what remains

For any even transported row in the original box,

    |Yv_j(F)|+|L_(qhat) v_j(F)|
                     +delta_v J_j(F)+rho_v B_j(F)
                     <=C T_j(F).

Therefore P12 pays the entire contact-phase absolute source expression
that occurs in CTP's T15, after price weighting and history integration.
There is no need to obtain a separate upper occupation theorem merely
to estimate that particular output-side expression.

The sending-phase term is different. Neither P3 nor P9 bounds
`int pi_i(z)T_j(z)mu(dz)` by an unweighted action integral. The source
marginal is pi_i mu and can be amplified. In particular this note does
not pay the remaining sending-row difference, repair qhat at z, assert
that the contact map is a physical trajectory, or remove the signed
raw capacity term. Those are precisely the remaining interfaces.

All bounds can retain the honest buffer eta_p of BPR. With fixed H and
native stage, eta_p tending to zero contributes its displayed D_F cost.
No previously chosen zero-buffer optimizer is identified with that law.
