# A rooted entrance permits the classical stage before the entropy power

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **RBF35**.
Status: proved entrance and parameter-order lemma. No current estimate is asserted.

## 1. Fixed actual fields and a fixed direct common law

Fix one GCP/DCC classical capped pair f_0,f_1, its plateau H, and its actual conservative common calendar law. These fields and that law do not depend on the entropy parameters p,k. Suppose the initial tagged population has masses m_0,m_1>0, m_0+m_1=M, at phases z_0,z_1, with

    0<=f_i(0,z_i)<=B<H,
    f_(1-i)(0,z_i)=H.                                         (R1)

The native construction permits a structural B after choosing a sufficiently accurate classical stage at each fixed alpha. In ZBU one may take B=1 for large j; the alternative LHB35 has a structural bounded birth. The cap plateau is of order 1/alpha.

Set u_i=1-f_i/H and w_i=u_i^k. At entrance let b_i=u_i(0,z_i), so b_i>=1-B/H. Use the SAME positive Gaussian observation of covariance Gamma on all three slots, in any fixed common linear phase chart. Write K_i(y)=K_Gamma(y-Az_i),

    P=m_0K_0+m_1K_1,
    a_i=m_i b_i^k K_i,
    E=int P^(1-2p)a_0^p a_1^p,  0<p<=1/4.                    (R2)

The displayed colored densities are exact because the other weight is zero at each anchor. Put

    E_base=int P^(1-2p)(m_0K_0)^p(m_1K_1)^p.                  (R3)

Then, with c=kp,

    E=(b_0 b_1)^c E_base,
    E^(1/c)=b_0 b_1 E_base^(1/c).                              (R4)

Thus the rooted entrance never requires k times the classical birth error to vanish. It needs b_i close to one, which is the much weaker requirement f_i(0,z_i)/H small.

## 2. Explicit Gaussian coarse lower bound

Let d_Gamma^2=|Gamma^(-1/2)A(z_0-z_1)|^2. Since P>=m_0K_0 and 1-2p>=0,

    E_base>=m_0^(1-p)m_1^p int K_0^(1-p)K_1^p
      =m_0^(1-p)m_1^p
                    *exp[-p(1-p)d_Gamma^2/2].                 (R5)

The last equality is the exact equal-covariance Gaussian product integral. Interchanging 0 and 1 gives another valid lower bound. Therefore

    E^(1/(kp))>=b_0 b_1
       *[m_0^(1-p)m_1^p]^(1/(kp))
       *exp[-(1-p)d_Gamma^2/(2k)].                             (R6)

In particular, for normalized equal masses,

    E^(1/(kp))
      >=(1-B/H)^2 2^(-1/(kp))
                           *exp[-d_Gamma^2/(2k)].              (R7)

Unlike an unspecified positive coarse face, this keeps its complete dependence on the Gaussian width and on k.

## 3. A collapsing coarse covariance can still have a nonvanishing root

Suppose the actual chosen coarse covariance obeys

    d_(Gamma_k)^2=o(k).                                        (R8)

Then, if kp->infinity, R6 gives

    liminf_(k->infinity) E_k^(1/(kp))>=b_0 b_1.                 (R9)

For example Gamma_k=k^(-s)Gamma_* with one fixed positive matrix Gamma_* and 0<=s<1 satisfies R8. The constant in d_(Gamma_*) may depend on the already fixed classical stage. Such dependence is harmless when k is chosen AFTER that stage. More generally a stage-dependent positive amplitude factor in front of k^(-s) is allowed if it is fixed before k.

This is not a uniform lower bound for the UNROOTED E_k. That quantity can be extremely small. Absolute current errors must still be compared with its actual size or with the root after the appropriate chain rule. R9 cannot convert an absolute error into a relative one.

## 4. Legal native order and what it can unlock

The following order is valid:

1. Choose alpha, hence H, the source collar, and a classical approximation with structural capped source and own birth at most B.
2. Construct the DCC common row and conservative actual law from those capped heights. All their finite-stage support and derivative constants are now fixed.
3. Choose p,k and the observation covariance, retaining R6. In particular k may be arbitrarily large after all finite-stage constants are known.
4. Take the fine observation limit at those fixed choices. Only afterward decrease alpha.

For NCF35 native geometry, the two literal approximation corrections cancel the opposite-pair approximation errors exactly. Its fine-face bound therefore remains valid for this already chosen classical stage. Set beta=kp/H after choosing k. The scalar source for the root is still 2C/H, and the native algebraic fine exponent is proportional to beta.

Consequently a hypothetical actual-current bound with a finite-stage constant C_stage multiplying k^a, a<1, can be tested by taking k large after that stage; one need not demand a structural C_stage in advance, provided no other step changes the fields or law with k. The actual coarse covariance may also shrink as in R8. This only improves the admissible parameter order of NCF's conditional criterion. It does not establish the required current bound, and GRC35 still rules out an abstract cap-source-only closure that ignores native history.

The distinction is useful in the fractional-to-quadratic problem: field-colored source sets are compact at a fixed DCC stage, while the conserved base has genuine heavy tails. Compact colored support may enter a later estimate, but compactness of the entire base must not be inferred.

## 5. Exact dependencies

GCP35: `communication_global_capped_native_pair_and_soft_killing.md`, **37236ccd745edc8334a58a80269949704ba4821a**.

DCC35: `communication_direct_capped_common_calendar_law.md`, **5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6**.

FPC35: `communication_disjoint_power_field_colors_and_complete_current.md`, **344dcc32223b4817dd9fc03417fe81426c4461f4**.

NCF35: `challenge_native_cap_uniform_gaussian_fine_face.md`, **6e9d78fadc0ca0422e358a267e57f2a5f27a593c**, independently audited at **e86f8b7ccf840c61fc87d7c53d02d7b594bcae86**.

The present observation strengthens the entrance bookkeeping in those conditional current tests. It changes none of their unresolved current or communication claims.
