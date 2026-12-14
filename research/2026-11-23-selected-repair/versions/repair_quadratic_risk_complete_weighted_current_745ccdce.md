# The complete quadratic-risk current for the weighted observer

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **QRC37**.
Status: **exact auxiliary reformulation and paid field-product terms;
independent audit requested**. One explicit weighted-kernel current remains
unpaid. No new target estimate or new optimized actual law is asserted.

## 1. Scope, sources and the changed functional

The root suggested using the observed quadratic risk of ACP37's affine
cap contrast. This note derives its COMPLETE current, including its actual
copy, field sources and every receiving product. It keeps USP37's gray
penalty unweighted. The risk below is a NEW functional; its decision and
any optimizing law must be formed for this functional. The original
exponential old decision is not reused or silently refitted.

Read in full: ACP37, `repair_affine_cap_contrast_and_product_energy.md`,
blob `b05326efae305434232da62cc60ed8a8ceca355e`; PMI37,
`repair_student_potential_mark_increment_bounds.md`,
`68cb258ad218967e85a6f72472db5ad08a960540`, with independent audit
`dbe6c16d725d1c3c6a7b37db41d2f99b84b513b4`; USP37,
`potential_universal_score_superpotential_and_copy_defect.md`,
`066544f4eded3babe505acc900ebde741d4d5edb`; and the exact PGC/RTO/SLO
sources and audits recorded in ACK37 and ACP37. GSC37 and CPC37 supply
the declared score-clock comparison only where expressly invoked below.

Work with the same actual source-feasible law, full even row a<=q<=b,
classical complementary caps 0<=f_i<=H, max(f_0,f_1)=H, and H>=1.
Put

    xi=(H+f_1-f_0)/(2H),    0<=xi<=1,
    beta=B/H, ell=exp(-B), g_i=exp(-beta f_i).

Take the usual deterministic future buffer u(t)>=0, with
u'(t)=-(C(t)+2eta), and set ghat_i=s(t)g_i,
s=exp(-beta u). On the native fixed horizon u is structurally bounded;
write s>=s_*>0. The actual constraints give

    A_q(f_i+u)+delta J_i<=-eta.                           (Q1)

For one terminal T and one declared age cutoff epsilon, take USP's
translation-invariant potential P_N^epsilon and define

    w_N(t,e)=exp(-gamma P_N^epsilon(t,e)),
    k_N(t,e)=K_(Gamma_t(N))(e)w_N(t,e),
    m_N(t)=int k_N(t,e)de<=1.                             (Q2)

All formulas below are first taken at the finite cutoff and honest
classical stages. The actual law is independent of the realized observer
N. No inverse mass m_N^(-1) is used.

Define, for this actual kernel and actual prior mu,

    p(y)=int k(y-z)mu(dz)>0,
    j(y)=int k(y-z)xi(z)mu(dz),
    r(y)=j(y)/p(y),                 0<=r<=1.

The weighted Bayes risk and signed candidate are

    B_k=m int xi^2 dmu-int j(y)^2/p(y)dy
        =int mu(dz)int k(y-z)[xi(z)-r(y)]^2dy,

    Ehat=(1+ell)-int(ghat_0+ghat_1)dmu,
    F_k=B_k-R Ehat.                                      (Q3)

The factor m in Q3 is essential. It gives the actual weighted conditional
variance, so B_k>=0 and its kernel derivative retains the source-independent
mass variation. The gray term remains unweighted exactly as proposed.

## 2. Exact first variations and actual finite-copy identity

For a fixed kernel perturbation dk, the minimizing-decision Euler equation
is

    int k(y-z)[xi(z)-r(y)]mu(dz)=0.                       (Q4)

Thus the kernel variation is exactly

    D_k B_k[dk]=int mu(dz)int dk(y-z)[xi(z)-r(y)]^2dy,    (Q5)

and the field variation is

    D_xi B_k[d xi]=2 int mu(dz)int k(y-z)
                                      [xi(z)-r(y)]d xi(z)dy. (Q6)

Let k_b be ANY positive receiving kernel, and use p_b,r_b for its actual
arrays on the SAME prior and field. Completing the square in its trial
decision r gives the finite identity

    B_(k_b)-B_k
      =int mu(dz)int [k_b-k](y-z)[xi(z)-r(y)]^2dy
                           -int p_b(y)[r_b(y)-r(y)]^2dy. (Q7)

There is no intermediate unknown Euler decision in Q7: the final
adaptation square records exactly the difference between the trial r
and the true r_b. Both sides include the actual receiving kernel mass.

USP's boundary invariance of P implies that the ACTUAL capped variance
mark b has k_b=w(K*G_b), with w at the receiving displacement. Therefore

    k_b-k=w[(K*G_b)-K].                                  (Q8)

Let C_t be the literal RTO boundary variance-addition generator acting on
K, including its fixed positive intensity and own-time cap. Its complete
copy contribution to the risk derivative is, by Q7,

    -Copy(B_k)=-int mu(dz)int w C_tK [xi-r]^2dy+D_copy,

    D_copy=int variance_intensity(db) int p_b(r_b-r)^2dy>=0. (Q9)

This uses the ACTUAL copy. It does not substitute (wK)*G_b for w(K*G_b).
At a finite observer truncation Q9 is literal; at a positive age/cutoff
the full-copy limit is also explicit. Indeed the variational formula,
0<=xi,r<=1 and the two optimal trials give
|B_(k_b)-B_k|<=||k_b-k||_1. Equation Q8 bounds this norm by
C min(b kappa_t^2,1), because w<=1 and the Gaussian has an integrable
second derivative in the added physical mark directions. The adaptation
square in Q7 is at most twice the same norm. Its full variance integral
is finite for sigma/2<1 and scales as C kappa_t^sigma. Observer moments
at positive age justify averaging. All identities can alternatively be
retained on finite observer truncations before any desired limit.

## 3. Full physical product, including both receiving increments

Freeze the current output decision r when applying the physical jump
formula, as justified by Q4. Write

    l(z,y)=[xi(z)-r(y)]^2,
    Delta_w xi=xi(z+L_t w)-xi(z),
    k'=k(y-z-L_t w), Delta_w k=k'-k(y-z).

The sign convention for the displacement is immaterial as long as it is
used consistently; q is even. For free-calendar material A_q=Y+L_q,
with the explicit kernel-time derivative separated, the exact physical
product expansion is

    A_q(k l)
      = l L_q k +2k(xi-r)A_q xi
          +int q(w) k' (Delta_w xi)^2 nu(dw)
          +2(xi-r)int q(w) Delta_w k Delta_w xi nu(dw).   (Q10)

Here the left side means material variation of xi and physical receiving
variation of k; its separate explicit time variation is l K partial_t w.
One way to verify Q10 is to use

    A_q l=2(xi-r)A_q xi+Gamma_q(xi),
    Delta_w l=2(xi-r)Delta_w xi+(Delta_w xi)^2.

The terms k Gamma_q(xi)+int q Delta_w k(Delta_w xi)^2 combine
to the NONNEGATIVE receiving term int q k'(Delta_w xi)^2. Dropping the
second term before this combination would be incorrect.

Combining Q9 and Q10 gives the exact averaged risk derivative

    d/dt E_N B_k
      = E_N int mu(dz)int dy l(z,y) G_(q,N)(t,z,y)
           +S_xi+E_recv+C_mix+E_N D_copy,                 (Q11)

where

    G_(q,N)=K partial_t w+L_q(Kw)-w C_tK,
    S_xi=2 E_N int mu(dz)int dy k(xi-r)A_q xi,
    E_recv=E_N int mu(dz)int q(w)nu(dw)int dy
                                             k'(Delta_w xi)^2>=0,
    C_mix=2 E_N int mu(dz)int q(w)nu(dw)Delta_w xi
                                         int dy(xi-r)Delta_w k. (Q12)

The complete material source A_q xi is present. The population xi mu
has not been declared passive. Q11 holds for any admitted actual law;
no optimizer premise is used in its derivation.

## 4. The unweighted shifted gray penalty pays a full field energy

For every cap and every receiving mark define the convex exponential
remainder

    B_i(z,w)=ghat_i(z)
        [exp(-beta Delta_w f_i)-1+beta Delta_w f_i]>=0.

Using Q1 in the exact exponential chain rule,

    A_q ghat_i
       >=beta ghat_i(eta+delta J_i)+int q(w)B_i(z,w)nu(dw).

Consequently the COMPLETE gray contribution has favorable sign:

    d/dt[-R Ehat]
       >=R beta int sum_i ghat_i(eta+delta J_i)dmu
                       +R int mu(dz)int q(w)sum_i B_i nu(dw). (Q13)

There is no negative R C/H debit in Q13, because the true future
buffer was included before differentiating. Its cost remains in the
initial and fine values of Ehat, as it must.

Since |beta Delta_w f_i|<=B, the exact Taylor integral gives

    sum_i B_i >= (s_* exp(-2B) beta^2/2)sum_i(Delta_w f_i)^2
                          >=c_B (Delta_w xi)^2,
    c_B=s_* exp(-2B)B^2>0.                               (Q14)

Thus Q13 supplies c_B R int Gamma_q(xi)dmu at EACH time, on the
same actual law and over every physical mark. This is stronger than
merely citing the integrated ACP energy when absorbing a mixed product.

## 5. All field terms have an acceptable debit

ACP's actual source ledger and 0<=r,xi<=1, m<=1 imply

    |S_xi(t)|<=2 int |A_q xi|dmu,
    int_0^T |S_xi(t)|dt<=C M/H,                          (Q15)

where M is the fixed unscaled source/entrance budget. The bound is
independent of N, R and the observation mass.

PMI proves the literal complete kernel increment estimate

    int |Delta_w k|dy<=A_N(t)min(kappa_t|w|,1),
    E_N[A_N(t)^2 kappa_t^sigma]<=C/(T-t),                 (Q16)

for k=K exp(-gamma P), with gamma fixed structurally. One may take
A_N=C(1+gamma L_N), where L_N is PMI's all-moment increment constant.
This estimate includes both receiving factors in Delta(Kw).

Using |xi-r|<=1 in C_mix and Young's inequality at each actual source
and mark gives

    |C_mix|
      <=(c_B R/2) int Gamma_q(xi)dmu
                    +(C/R)E_N[A_N^2 kappa_t^sigma].     (Q17)

Indeed the remaining radial integral is the full finite integral
int min(kappa_t^2|w|^2,1)nu(dw)=C kappa_t^sigma. There is no truncation
of the physical tail or unproved posterior action comparison.

From Q11--Q17 the signed candidate obeys

    F_k'(t)
      >= E_N int mu(dz)int dy l G_(q,N)
             +E_N D_copy+E_recv
             +(c_B R/2)int Gamma_q(xi)dmu
             -C/[R(T-t)]-2 int |A_q xi|dmu.              (Q18)

The other positive source terms in Q13 can also be retained. On the
polynomial age floor with R=H/(kappa_* log H), the total displayed
deterministic debit is O(log(H)^2/H); the source debit is O(1/H).
Both are acceptable for a complete SLC-style closing comparison.
The first term in Q18 has NOT been bounded below by these errors.

## 6. The remaining kernel term, stated without cancellation

The exact product identity in USP yields

    G_(q,N)=w(L_q K-C_tK)+K(partial_t+L_q)w+Gamma_q(K,w). (Q19)

If the potential's score majorant is chosen for CPC's full floor/copy
comparison, the first term has the lower bound -C k w a_N, and

    K(partial_t+L_q)w>=gamma k a_N+K B_q(w;P),

where the exponential B_q is nonnegative. It follows that

    G_(q,N)>= (gamma-C)k a_N
                           +K B_q(w;P)+Gamma_q(K,w).     (Q20)

The last two terms combine, for each mark, into

    K w [x(exp(v)-1)-v],
    x=K'/K, v=-gamma(P'-P),                              (Q21)

as in USP. They have no established sign. They are multiplied in Q18
by the order-one loss l=(xi-r)^2, not by a physical increment Delta xi.
Therefore Q17 CANNOT be applied to them. The favorable copy adaptation
D_copy is retained in Q18 and may be useful, but no domination of Q21
by it is claimed. This is the precise residual gate of this reformulation.

## 7. A simple exact constant-floor decision reserve

The quadratic functional does admit a transparent analogue of NFR.
For a constant physical row a0>0, change output variables in its receiving
term and set Delta_w r(y)=r(y+L_t w)-r(y). After subtracting its actual
field-linear contribution, Q4 cancels the remaining linear decision term.
The completed constant-floor current is exactly

    a0 int mu(dz)int k(y-z)dy int nu(dw)
                              [Delta_w xi-Delta_w r(y)]^2. (Q22)

If a declared part of Q13 supplies an additional a0 Z int mu(dz)int
k(y-z)dy int nu(dw)(Delta_w xi)^2, minimization in Delta xi gives

    completed floor + declared energy
       >= [Z/(1+Z)] a0 int p(y)dy int (Delta_w r(y))^2nu(dw). (Q23)

One may take Z to be a fixed positive multiple of R, using m<=1 and
q>=a0. Its exact size depends on how much of Q13 was already spent in
Q17. No energy can be spent twice. Equation Q23 is near-full as R grows
and involves no inverse observation mass.

For an ordinary common convolution k*G, the old-decision trial and Q4
give the familiar upper copy bound by int p E_G(Delta r)^2. For the
ACTUAL weighted copy one must still use Q7--Q9 or retain USP's literal
copy discrepancy. Q23 alone does not change that copy into a convolution.

Q22--Q23 are an alternative decomposition of a declared part of the
physical floor. They must not simply be appended to Q18 after the same
floor has already been used in a pointwise Q20 comparison. To combine
them, split q=q0+a0 first, retain a positive lower endpoint for q0 in
the CPC comparison, and reserve the a0 current for Q22. Both the
physical floor and the gray energy must be allocated exactly once.

## 8. Coarse/fine values compare to the existing Jensen gap

There is an exact compact-band comparison that avoids rebuilding the
native geometry merely because the risk has changed. For any probability
posterior pi, write h_i=sqrt(g_i), a=sqrt(E_pi g_0 E_pi g_1),
b=E_pi sqrt(g_0g_1). Then

    2(a-b)=E_(pi tensor pi)[h_0 h_1'-h_1 h_0']^2/(a+b).  (Q24)

The cap contrast satisfies the exact ratio identity

    sqrt(g_0/g_1)=exp(B(xi-1/2)).                        (Q25)

Since g_i in [ell,1] and xi in [0,1], the mean value theorem in Q25,
followed by Q24, proves

    B^2 exp(-3B) Var_pi(xi)
          <=2(a-b)<=B^2 exp(2B) Var_pi(xi).              (Q26)

Integrating against the unnormalized output density p gives the same
two-sided comparison between B_k and N_k-m U for the unshifted features.
For the shifted features the Jensen gap is multiplied by s, with
s_*<=s<=1. No inverse kernel mass or density lower bound is required.

Also, directly from the variational risk formula,

    exp(-gamma sup_e P_N(t,e)) B_(K_Gamma)
                    <= B_k <= B_(K_Gamma).               (Q27)

Thus the inherited Gaussian native fine upper bound transfers to B_k
with only a structural rescaling of the gray coefficient R. For a
coarse positive bound on a covariance band of positive probability,
intersect that band with {sup P_N<=L}; the uniform first moment from
USP makes this intersection have positive probability for a sufficiently
large FIXED L. The lower bound in Q27 then transfers the coarse gap.
These statements use the existing native coarse/fine hypotheses; they
are not a new overlap theorem for arbitrary priors.

The terminal cutoff is compatible with this comparison: P_N^epsilon=0
at t=T-epsilon, and all estimates above are uniform in epsilon. One
can choose the declared cutoff at or below the inherited certified
negative fine age before constructing any proposed new optimizing law.

## 9. Law and proof-status obligations

Q11 and Q18 are actual-law identities/inequalities for any law satisfying
the displayed cap constraints. They do not use optimizer optimality.
The risk source derivative with respect to either cap has absolute value
at most m/H<=1/H; adding -R Ehat makes both full height derivatives
nonpositive once R B s_* ell>=1. This is compatible with the existing
height-constrained selector framework.

Nevertheless, if a later argument uses the new raw objective's optimality,
it must construct or verify the SLO law for THIS averaged risk and the
universal weighted observer. The original exponential objective's law
cannot be declared optimal for the changed functional. USP's universality
and translation invariance remove an obvious circular dependence, but
this note does not replace the required fixed-point/selector check.

The verified gain is narrower and concrete: all affine-field sources,
all physical receiving products involving Delta xi, the actual variance
copy, and the near-full constant-floor reserve are explicit. The source
and mixed-field debits are small enough for closing. The surviving gate
is the weighted-kernel expression Q19--Q21 together with its favorable
copy adaptation and any honestly retained reserve. It is not removed by
calling the cap field passive or by applying an unweighted action bound
to its posterior.
