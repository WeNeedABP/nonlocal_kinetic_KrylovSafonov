# Residual-stable obstacle contacts and an honest auxiliary-clock ledger

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **SOC35**. Status: **finite auxiliary theorem and a conditional full-operator transfer; independent audit requested**.

The purpose is to replace quadratic convex contacts by contacts adapted to the order sigma of the original jumps. The theorem below is an elementary finite uniformization construction. It does not establish communication or the target Hölder estimate. In particular, bounded total auxiliary clock alone is insufficient; Section 7 gives a direct test.

## 1. Frozen velocity problem and exact conventions

Fix a calendar time and position, and suppress them temporarily. Let G be Borel with 0<=G<=1 on all velocity space. Let D be a Borel live velocity region. A receiver outside D is a forced terminal receiver, with its actual value G retained. It may represent the true velocity-source exit or an original-feature exit.

Fix finitely many nonzero marks w_j and weights omega_j>0, and constants

    0<c<lambda,    eta=lambda-c,    M=Lambda-c.

For a=(a_j) in [eta,M]^J define

    L_a phi(v)=sum_j a_j omega_j
                    [phi(v+w_j)+phi(v-w_j)-2phi(v)]/2.       (O1)

Choose an auxiliary step h>0 with h M sum_j omega_j<=1. Then
P_a=I+hL_a is a Markov transition, with paired increment-even jump probabilities and a nonnegative holding probability. One performed step costs qh, where q>0 is fixed. The auxiliary elapsed time is h times the number of performed steps; this is a discrete operational clock, not calendar time. Calendar time and x remain frozen during the entire excursion.

Define S_0=G and, for n>=0,

    S_(n+1)(v)=G(v),                            v outside D,
    S_(n+1)(v)=max{G(v), sup_a P_a S_n(v)-qh}, v in D. (O2)

Every function is Borel. The optimizing a_j is M when the paired second difference of S_n is nonnegative, and eta otherwise; a zero difference permits either endpoint. Thus no abstract measurable-selector assertion is needed.

Induction gives G<=S_n<=S_(n+1)<=1. Put S=lim S_n. Monotone convergence in the finite transition and the explicit maximum over the compact coefficient cube give

    S=G outside D,
    S=max{G, sup_a P_a S-qh} inside D.                (O3)

This is the frozen residual-stable obstacle majorant. The coefficient range is the RESIDUAL range [lambda-c,Lambda-c], leaving the constant physical reference c intact.

## 2. Contacts, attaining excursions, and all terminal receivers

At a contact S(v)=G(v), for every a,

    P_a G(v)<=P_a S(v)<=S(v)+qh=G(v)+qh.

Consequently

    sup_(a in [eta,M]^J) L_a G(v)<=q.                 (O4)

The argument retains every receiver of the finite jump operator, including those outside D.

On the continuation set {S>G}, use the explicit maximizing feedback a^*(v) for S. Let tau be the first step index at which S(V_tau)=G(V_tau); outside D this is automatic. Until tau, O3 gives

    E[S(V_(n+1))-S(V_n) | V_n]=qh.                  (O5)

Apply this to n wedge tau. Since S<=1,

    qh E[n wedge tau]=E S(V_(n wedge tau))-S(v)
                       <=1-S(v).                   (O6)

Hence tau is finite almost surely and

    h E tau<=(1-S(v))/q.

Bounded convergence for the terminal S and monotone convergence for tau give

    E G(V_tau)-G(v)=W(v)+q E tau_aux,
    W=S-G>=0,    tau_aux=h tau.                     (O7)

This is an attained Markov stopping rule, including actual forced-exit receivers. It proves the optimal-stopping interpretation directly: O3 makes S(V_n)-qhn a supermartingale for any admissible policy before its stop, while O5--7 attain equality. The stopped feedback law is Borel because it is a countable composition of the explicit Borel transitions and Borel stopping tests.

At a contact, tau=0 is the selected law. At a noncontact, the excursion has strictly positive expected gain. No barycenter or finite full-tail second moment is claimed. Stable order, rather than quadratic transport distance, is the resource being charged.

## 3. The finite squared-value identity

Let S denote the SAME frozen value throughout one auxiliary excursion. From O5,

    E G(V_tau)^2-S(v)^2
       =2qh E sum_(n<tau) S(V_n)
          +E sum_(n<tau) |S(V_(n+1))-S(V_n)|^2.      (O8)

First prove O8 for n wedge tau. Its nonnegative right-hand terms and bounded terminal S^2 permit passage to the limit. In particular the full discrete S jump energy, including the final exit mark, is paid by the squared-value increase. Since S(v)=G(v)+W(v),

    E G(V_tau)^2-G(v)^2
       >=W(v)^2
          +E sum_(n<tau) |S(V_(n+1))-S(V_n)|^2.      (O9)

The omitted terms 2G(v)W and 2qh sum S are nonnegative.

**This is an energy estimate for S during the auxiliary excursion, not for the original field G there.** G may lie well below S at intermediate continuation states. The original kinetic source cannot be applied to frozen-(t,x) auxiliary motion without accounting for its material derivative. O8 does not do that.

## 4. Contact transfer to the original source and finite physical mesh

Restore calendar time and position. Suppose the original bounded classical G satisfies, at legal sources in the original pointwise or almost-everywhere sense,

    (Y+L_k)G>=B-e,    B>=0,    lambda<=k<=Lambda,     (O10)

where Y is the actual forward or backward material orientation being used, and all original receiving integrals are full. Keep the physical reference A_c=Y+L_c with 0<c<lambda.

Let M^+_res be the full increment-even residual extremal operator with coefficients in [lambda-c,Lambda-c]. At a true contact of an exact full residual obstacle, O4 would say M^+_res G<=q, and therefore

    A_c G=(Y+L_k)G-L_(k-c)G>=B-e-q.                (O11)

For the finite O1 construction, the correct hypothesis is the explicit approximation estimate

    |M^+_res G-M^+_J G|<=epsilon_J                 (O12)

on the compact physical source region, where M^+_J=sup_a L_a. Then O11 holds at its finite contacts with q replaced by q+epsilon_J.

At a fixed classical stage, O12 is obtainable by cutting small marks, cutting far marks, and quadraturing the remaining paired integral: the small-mark error is bounded by the stage's second-velocity-derivative bound times C epsilon^(2-sigma), and the bounded full far tail costs C R^(-sigma). The paired positive/negative-part integrands on the finite annulus are uniformly continuous when the corresponding finite receiving box is classical. This approximation is made for the extremal operator, so it does not impose continuity on the original measurable row k. A rough far exterior remains in its explicit tail error.

At deterministic physical mesh times apply the frozen obstacle excursion, retaining a terminal source/feature exit immediately. Every completed live receiver is an O4 contact for that frozen (t,x). Between these times run the exact c-stable kinetic reference, stopped at its true source/time/feature exit. On a fixed classical stage, continuity of M^+_J G and the stable maximal-displacement estimate give a physical mesh debit epsilon_mesh tending to zero in expected integrated form. On small-displacement intervals transfer O4 from the last contact; on the complementary event use the finite-stage bound. The mark truncation, classical stage, q and h are fixed before this mesh limit.

Because c>0, positive-age physical segments have densities. They can evaluate the original a.e. source O10 legally, even when reset/contact endpoints are singular. No original source is asserted on an auxiliary step or beyond a true physical exit.

Thus, along the physical pieces, the integrated form of

    A_c G>=B-e-q-epsilon_J-mesh_error              (O13)

is justified under precisely the stated finite-stage approximation and modulus conditions. This is a finite transfer statement. No infinite-activity auxiliary limit, limiting original-row law, or regularity of the obstacle S is being asserted.

## 5. One full finite stopped ledger

Let D_0=E[1-G(initial)]. Include a reset at time zero if it is needed. Let T be the upper bound on PHYSICAL elapsed time. Let U_aux be the sum of all completed auxiliary clocks, including an excursion that ends in a true or feature exit. Suppose the expected integrated mesh debit is at most epsilon_mesh. Stopped Dynkin for the smooth ORIGINAL G on the physical pieces, and O7 at each reset, yield

    E[1-G(terminal)] + E int_physical B dr
       +E sum_resets W +q E U_aux
      <=D_0+(e+q+epsilon_J)T+epsilon_mesh.           (O14)

All values are evaluated at their actual receiving state. The bound is valid at any additional honest stop which terminates an auxiliary excursion at its prescribed forced boundary or at its obstacle contact. An arbitrary intermediate interruption would replace G by S in the auxiliary stopped identity and must be tracked separately; O14 is not stated for such an interruption.

In particular,

    E U_aux<=T+[D_0+(e+epsilon_J)T+epsilon_mesh]/q.   (O15)

If D_0=O(alpha), e=O(alpha), alpha/q->0 while q->0, and epsilon_J T+epsilon_mesh=o(q), then the expected auxiliary clock is at most T+o(1), and the terminal original deficit and physical birth budget tend to zero. The finite-stage order permits this last requirement: fix q first, then choose the mark approximation and physical mesh to meet the stated error rate. The additive T term is real; this construction does **not** make auxiliary clock vanish.

The squared original-field physical identity is

    A_c(G^2)=2G A_cG+Gamma_c(G)
             >=Gamma_c(G)-2(e+q+epsilon_J+mesh_error),

because 0<=G<=1 and B>=0. Combine it with O9 and telescope. The result is

    E int_physical Gamma_c(G) dr
      +E sum_resets W^2
      +E sum_resets sum_aux_steps |Delta S|^2
       <=2D_0+2(e+q+epsilon_J)T+2epsilon_mesh.        (O16)

The S in each inner sum is that excursion's frozen obstacle. All final exit marks are included. This is a full auxiliary Snell-value energy estimate and a full physical original-field energy estimate, not an auxiliary original-field energy estimate.

## 6. Honest full-auxiliary-path native tag retention

Fix zeta in (0,1). In the frozen problem choose

    D(t,x)={v in the legal velocity source:G(t,x,v)>1-zeta}.

The auxiliary process is forced to stop at its FIRST exit from this set. The physical reference is also stopped at its first G<=1-zeta entry or true source/time exit. A forced auxiliary receiver with G<=1-zeta is a terminal receiver in O14, so

    P(any native feature loss before or at terminal receiver)
       <=[D_0+(e+q+epsilon_J)T+epsilon_mesh]/zeta.    (O17)

Before that event, every intermediate auxiliary state really has G>1-zeta, by definition of the honest stop. There is no unrecorded traversal through a low-G region followed by return. A physical exit whose receiver has low G is counted by the same terminal deficit. Choose zeta tending to zero more slowly than the right-hand numerator if a vanishing maximal native loss is desired.

O17 does not supply the missing auxiliary Gamma_k(G) bound: a small-amplitude G can still have very large fine-scale jump energy. It also does not make the original material term legal on paused motion. Those are distinct obligations.

For complementary original fields, disjoint high-feature regions allow the same current-state classifier and first-class-exit killing device as CKR35. The frozen obstacle is built for the currently read feature; until class exit that index is determined by the current state. This produces a common stopped rule, but no communication follows from O14--17 alone.

## 7. A direct obstruction to a generic bounded-clock communication claim

Even a deterministic upper bound on operational duration does not by itself enforce spatial communication when physical transport may be paused. Here is an elementary d=1 test, independent of obstacle optimality.

In operational time u run one common symmetric sigma-stable velocity V_u, stopped at actual velocity-box exit. Define

    a_u=1_{X_u V_u>0},
    t_u=int_0^u a_s ds,
    X_u=X_0+int_0^u a_s V_s ds.                    (O18)

For X_0>0, X can only increase; for X_0<0, it can only decrease. Thus the common current-state rule preserves the two spatial half-spaces exactly. Physical time advances only for outward velocities; otherwise both physical time and x are frozen while stable velocity continues. Stop also at a fixed operational cap U_* and the first t_u=T. The total operational time is bounded deterministically by U_*.

For either sign, there is a positive-probability event on which an early stable jump puts V in a fixed outward subinterval and subsequent increments stay in a smaller interval long enough for t to reach T. Such an event follows by specifying one finite-intensity mark channel and suppressing larger additional marks, while controlling the compensated small-mark part by its finite truncated second moment. Choose fixed source boxes and U_*>T with room for that event. Both cohorts therefore have a fixed positive live physical-time occupation, but their spatial occupation measures are supported in disjoint half-spaces. The initial velocities may both be zero; the two prescribed early marks have opposite signs.

This is a common adapted operational rule with uniformly stable velocity motion and bounded total clock. It is **not** shown to arise from O2--7 or from the global native PDE. Its role is precise: O15 and common-state Markovianity cannot be promoted alone to a communication theorem. Obstacle optimality, the original full source away from the physical carrier, or an additional full-height/exit mechanism must enter.

## 8. What has been gained and the next obligation

The finite contact algebra controls the entire rough residual row by q, replacing a quadratic curvature price by the correct jump-order stopping clock. It has an attained Borel construction, honest exits, a maximal native tag after explicit feature killing, and an exact energy identity for the auxiliary Snell field.

The earliest unresolved target-facing step is a communication estimate using these **specific optimal excursions and the global original source**, or a proof that their full native height/receiving tails rule out operational selection such as O18. A second unresolved technical task, if needed, is an infinite-activity auxiliary limit with its correct killing and clock topology. No such limit is required for O1--17, and none is claimed here.
