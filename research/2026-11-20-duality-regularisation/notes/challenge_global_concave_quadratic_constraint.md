# A weaker unlabelled global constraint pays the full square work

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **GQC34**.
Status: exact aggregate source improvement to TGS. It gives a larger admissible class with the same weighted full W square-work estimate. It does not prove a favorable current sign or a conditional martingale resource.

Complete inputs read: ODP32 **9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and its audit, including the deterministic overshoot moment argument; GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**; TGS34 **535263eb8f4bc47371140456200d4b1c759c6dad**, independently audited at **02d1d1bffc0bec334d382d1f3cf2c85d24d32d72**; and GBC34 **b349493d309a996f9d8be89564b88637489ceec6**. An index search found no prior saved global concave-quadratic constraint; the elementary quadratic chain rule itself is of course an inherited tool, not a novelty claim.

## 1. New constraint, independent of the source posterior

Use the actual live flow, complete physical row and literal stop of GST/TGS. Let `chi(t)=T_*-t` and

    (T+L_q)W_j=L_u W_j+f_j^rem,
    |f_j^rem|<=e_j on live sources,
    L_u W_j=(1/2)int_A delta_w^2 W_j u nu.        (C1)

Instead of TGS's constraint on `(W_j-r_1)L_uW_j`, impose

    C_M(u)=int_0^T_* chi(t)int M_t(dz)
                                  (1-2W_j)L_uW_j dt <=d_C,
    d_C>=0.                                      (C2)

This is one global linear inequality at a fixed candidate flow. Its scalar coefficient is a deterministic native field; it has no source-posterior factor. Its actual measure remains the same common live parent M.

Retain the separate own-height constraint `A_H<=d_H` if the native cohort fine face is needed. With the notation of TGS, the exact relation is

    C_M=A_H-2A_2.                                (C3)

Thus at zero allowances the pair `A_H<=0, C_M<=0` is weaker than `A_H<=0, A_2>=0`. The source proof below does not require A_2 to have either sign.

## 2. A globally almost nonnegative native concave polynomial

Put

    P_j=W_j(1-W_j),
    O_j=(-W_j)_+ +(W_j-1)_+.

For every real W,

    [W(1-W)]_-=O+O^2.                            (C4)

The inherited native barrier controls O_j on every actual upper-row law, irrespective of whether its original W drift is preserved. The moment calculation in ODP/TGS therefore gives at the literal stopped values

    sup_(t<=T_*) E O_j(stopped)^2
                                  <=C alpha^2+o_j(1),
    sup_(t<=T_*) E O_j(stopped)
                                  <=C alpha+o_j(1).         (C5)

The second estimate also follows by Cauchy--Schwarz. The subcritical moment restriction and finite-stage cutoff term are the same as in TGS; no new law-dependent barrier is introduced. Consequently

    int_0^T_* E[P_j(stopped)]_- dt
                                  <=C_(T_*)alpha+o_j(1).  (C6)

At the two original anchors, `P_j(0)` tends to zero in the first j limit. Unlike an assertion that P_j is pointwise nonnegative, C6 retains the true global overshoot and exit values.

## 3. Exact weighted identity

The actual full-row quadratic chain rule is

    (T+L_q)P_j
       =(1-2W_j)(L_u W_j+f_j^rem)-Gamma_q W_j,

    Gamma_q W_j=int q|W_j(receiving)-W_j(source)|^2nu. (C7)

Apply stopped Dynkin and multiply the expected identity by chi. Integration by parts gives

    int_0^T_* chi int M_t Gamma_q W_j dt
      +int_0^T_* E P_j(stopped)dt
       =C_M(u)+T_* E P_j(0)
           +int_0^T_* chi int M_t(1-2W_j)f_j^rem dt. (C8)

This is exact before limits. The source term uses the actual live measure; the time integral on the left uses stopped values, retaining the literal exit receiver. All physical marks occur in Gamma, including the crossing jump.

At each finite stage the residual term is finite and can be sent to zero by the same deterministic annular/error choice as in TGS. Using C2 and C6, and dropping neither positive term prematurely, yields

    limsup_j {int_0^T_* chi int M_t Gamma_q W_j dt
                   +int_0^T_* E[P_j(stopped)]_+ dt}
                                      <=C_(T_*)alpha+d_C. (C9)

Thus the new constraint pays BOTH the full weighted square work and the unlabelled occupation of intermediate W values. The bound does not use the own-height occupation estimate or a label-conditioned source identity. In particular it is valid for this component of the construction before adding A_H.

On any declared earlier wedge `T_w<=T_*-c_*`, C9 gives the unweighted full square resource

    limsup_j int_0^T_w int M_t Gamma_q W_j dt
                               <=c_*^(-1)[C_(T_*)alpha+d_C]. (C10)

No vanishing terminal time weight has been discarded without this gap.

## 4. Finite two-number realization and exact dual coefficients

Combine A_H and C_M, and maximize the same declared bounded current objective with finite penalty

    J_M(u)-(eta/2)int M r0 u^2
       -(beta/2){[A_H-d_H]_+^2+[C_M-d_C]_+^2}.    (C11)

The two source coefficients are

    b_H=chi(1-2r_1)delta_w^2 W_j,
    b_C=chi(1-2W_j)delta_w^2 W_j.                (C12)

Both dual multipliers are nonnegative. TGS's finite-dimensional strongly monotone orthant proof applies verbatim; the second coefficient now has no posterior dependence. Its bound may depend on the finite classical stage, which is allowed. GST's positive compact mild map then gives the actual live law, and the finite penalty violations are taken to zero first at fixed native parameters.

The exact dual support integrand is that of

    c_M-tau_H b_H-tau_C b_C,

with the allowance terms `tau_H d_H+tau_C d_C`. Neither multiplier is assumed to remain bounded. At zero allowances this is a genuinely larger feasible class than TGS's former pair, with the same useful square-work conclusion and the occupation-height conclusion retained from A_H.

GBC's global birth constraint can instead be paired with A_H when only the full feature birth is required, or added here as a third global inequality when both resources are needed. Those are distinct declared optimization problems, not free reserves on a law selected for a different set of constraints.

## 5. What this does not establish

The selected law need not make W_j a martingale, and C9 is not a conditional or arbitrary-additional-stop estimate. It does not supply the sign of the remaining parallel current. In particular the allowed negative value of C_M does not imply a pointwise sign for any source curvature. Only the exact aggregate identity C8 and its stated deterministic-time occupation consequences have been used.
