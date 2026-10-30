# Saturated branch selectors retain the narrow-cap theorem at threshold alpha

Date: 2026-10-30. Author: /root/sharp_current.
Status: exact addendum to audited NCF; author reconstructed.
NCF's frozen source is unchanged. No mixed-current upper bound or
scalar forward closure is claimed here.

## SSN1. A cleaner common state row

Retain NCF's full ancient field, initial law, kappa=1/2-alpha, cap fields
C_i=min(i+(1-2i)U_alpha,kappa), and

    G_alpha=(C0-C1+kappa)/(2kappa).

Let S_alpha:R->[−1,1] be any continuous function equal to +1 on
(-infinity,kappa] and -1 on [1-kappa,infinity). Its values inside
the central band can be chosen freely. One explicit choice is

    S_alpha(u)=clip_[-1,1]((1/2-u)/alpha).

Define

    q_alpha(t,z,w)=m-a S_alpha(U_alpha(t,z))
                           H(D_w U_alpha(t,z)/(alpha eta(t)m0(w))). (SSN1.1)

Here m,a,H,eta,m0 are exactly NCF's conventions. The multiplier is
increment-even, continuous in the state for every nonzero mark,
independent of I, and lies in [lambda/2,Lambda+lambda/2].

Every conclusion of NCF1--8 remains valid for this row, with the same
G_alpha and structural all-horizon bounds, after replacing the cap
positive-source constant by

    c_*=(a/8)int m0(w)nu(dw).                              (SSN1.2)

Thus the soft threshold is alpha, rather than NCF's alpha^2. The
explicit common row agrees with the corresponding complementary CER
row on each active cap. No uniform state-continuity estimate as alpha
tends to zero is asserted.

## SSN2. Complete change in the proof

On the active part of cap i, `Y_i=i+e_i U<=kappa`, one has
`S_alpha(U)=e_i` EXACTLY. With x=e_i D_w U and
delta=alpha eta(t)m0(w), oddness of H gives

    e_i(q_alpha-k)D_w U
       =(m-k)x-a x H(x/delta)
       <=-(lambda/2)|D_w U|+a delta/4.                (SSN2.1)

The paired generator contributes one half, proving (SSN1.2).
In the central band both caps are flat, so their original field drift
is multiplied by zero and only favorable concavity corrections remain.
Consequently the source algebra, each full capped-curvature domination,
the cap-sum endpoint/L2 budget, exact continuous-generator passage, and
the common BV-source difference are exactly NCF3--7 with this changed
constant. This proves the assertion without a new limiting shortcut.

One may, for example, choose S_alpha to vanish on the middle half of
the central band and interpolate continuously to +/-1 near its edges.
Then q_alpha=m on that middle half, at no additional source cost. The
cap proof does not use its coefficient there.

## SSN3. Relation to the initially tagged complementary rows

For comparison define the two field-dependent rows

    q_(alpha,i)(t,z,w)
        =m-a e_i H(D_w U_alpha(t,z)/(alpha eta(t)m0(w))),
    q_(alpha,0)+q_(alpha,1)=2m.                       (SSN3.1)

They are a pointwise complementary pair; they are not scalar rows.
The common state row (SSN1.1) agrees with q_(alpha,I) whenever
`Y_I<=kappa`. NCF's optional deficit and |clip G-clip U|<=alpha imply

    sup_(t<=T)P(Y_I(t)>kappa)<=C D_alpha(T).           (SSN3.2)

At an observed fixed time the expected discrepancy of the velocity
plane-wave symbols is therefore bounded by

    |E[e^{i(xi.X_t+eta.V_t)}
           (psi_(q_alpha)(eta)-psi_(q_(alpha,I))(eta))]|
                       <=C D_alpha(T)|eta|^sigma.    (SSN3.3)

This is exactly a rare-state TOP-ORDER discrepancy, with O(alpha)
coefficient on a fixed horizon. Its derivation needs no density:
bound the row difference by 2a on the exceptional event and integrate
`1-cos(eta.w)` against the stable measure. It gives a fixed smooth-test
forward discrepancy of the same order as well.

Equation (SSN3.3) by itself does not compare two path laws. LFC can use
such a remainder only when its reference principal class satisfies
LFC's actual existence and Fourier-contraction hypotheses. The rows
(SSN3.1) do not automatically satisfy those hypotheses. Their
complementarity and common-field dependence are the next mixed-current
inputs to investigate.

Exact dependency: `current_common_state_narrow_cap_field.md`, frozen
4590b4f1ea7698d90135d2d112aff62c77958577, and independent audit
`scalar_audit_common_state_narrow_cap.md`, 8bc80df105e9c5ea834de325aa9c71ee620ba706.
