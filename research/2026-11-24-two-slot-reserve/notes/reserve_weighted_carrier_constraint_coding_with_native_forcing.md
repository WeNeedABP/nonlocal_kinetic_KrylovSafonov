# The instantaneous carrier coding also retains the native C/H forcing

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **WSF38**, version 2.
Status: proved extension of WSC38; independent audit requested.
Use the corrected WSC38 version 2, blob
`5377f66336968d157aa9082a33ba8b4ff422d45b`, which retains the FULL
A_q material derivative after completing the native physical current.
The exact earlier WSF38 version 1, blob
`9bdb03766b8257fa65a5ec5bbe4048157b2460c5`, is preserved at
`../versions/reserve_weighted_carrier_constraint_coding_with_native_forcing_9bdb0376.md`.
All its finite-prior, source-only jet, true-tail and no-history
qualifications remain in force.

## 1. Match the original reference forcing before comparing selectors

WSC38 writes the source construction first with epsilon_H=0.
Simply allowing the selected source an extra -alpha epsilon_H
after that construction would introduce the uncontrolled quantity
epsilon_H/epsilon. That is not the correct extension.

Keep exactly its self-consistent native fields and carrier. Instead
prescribe the source time jet

    Yu_i=-L_(q_ref)u_i+delta J_(u_i)-epsilon_H,       (F1)

where epsilon_H>=0 is the ACTUAL original scalar forcing, for
example C/H. This gives the exact original reference inequality

    A_(q_ref)u_i=-epsilon_H+delta J_(u_i).

Apply VSL37 with its unchanged full curvature and chain birth.
The selected constraint is now its literal form

    A_q v_i>=-alpha epsilon_H-eta
                           +delta_v J_(v_i)+rho_v B_i. (F2)

The original reference remains feasible with the same VSL strict
margin. At inactive sources all full receiving births in the
construction remain zero, and their jets can stay zero.

## 2. The residual forcing error is O(epsilon_H), not epsilon_H/epsilon

The exact chain identity at an active source gives

    A_q v_i=-epsilon(I_q-I_ref)+B_(q_ref),i
          +delta alpha u_i^(alpha-1)J_(u_i)
          -alpha u_i^(alpha-1)epsilon_H.

Combining with F2 and WSC's Taylor bounds yields

    I_q<=I_ref+delta J_Phi
         +C_alpha(Lambda+delta)epsilon E_Phi+eta/epsilon
         +alpha[1-u_i^(alpha-1)]epsilon_H/epsilon.   (F3)

At every source the self-consistent identity is
v_i=1-epsilon Phi_i, and u_i=v_i^(1/alpha), with v_i>=3/4.
The mean-value theorem therefore gives

    0<=[1-u_i^(alpha-1)]/epsilon<=C_alpha Phi_i.     (F4)

The apparent factor 1/epsilon is canceled by the exact near-unit
source value. It must not be bounded before this identity is used.

The sum of the source Phi_i is uniformly integrable independently
of k. WCM's homogeneity and binary trial give

    sum_j mu_j v_(i(j))^2 Phi_(i(j))=Q_car<=2U<=2M.

Since v_i^2>=9/16 at those sources,

    sum_j mu_j Phi_(i(j))<=4M.                      (F5)

Consequently the total new error in F3 is at most
C_alpha epsilon_H M. The strict negative margin in WSC38 therefore
persists once epsilon_H is sufficiently small, uniformly in k.
The compactification tail errors remain exactly those paid in WSC.

## 3. The material forcing term has the favorable sign

The extra contribution of -epsilon_H in F1 to the ACTUAL FULL
material term sum 2v_i(Phi_i-1)A_qv_i of Z_car is

    -2alpha epsilon_H sum_j mu_j
              v_i(Phi_i-1)u_i^(alpha-1)<=0.         (F6)

Thus it cannot weaken the upper negative-current conclusion. It
is not estimated by an absolute O(k epsilon_H) term unnecessarily.
All the other actual material terms retain WSC's fixed-p,k
epsilon ->0 bound. A shrinking observer's literal copy is also
nonpositive and has not been reassigned to any source term.

## 4. Compatibility with small honest own-height defects

For any prescribed finite H,

    H(1-u_i)<=C_alpha H epsilon Phi_i.

After H,p,k are fixed, choose epsilon so that H epsilon C_k is
arbitrarily small, and then choose eta=o(epsilon) and finite true
collars so all WSC tail errors are smaller still. The reference
forcing can simultaneously equal C/H. In particular one may take
H tending to infinity and then epsilon tending to zero fast enough
that H epsilon C_k ->0. There is no forced tradeoff
epsilon_H/epsilon in the correctly matched source constraints.

This preserves only an INSTANTANEOUS finite-source statement.
It does not prove that these native profiles, their time jets,
their cohort entrances or their selected rows persist over the
original fixed horizon. The missing history/global-feasibility
requirements in WSC38 remain essential. The unrestricted kinetic
Hölder problem is not resolved by this source construction.
