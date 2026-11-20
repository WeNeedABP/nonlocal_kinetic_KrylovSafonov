# Aligned height and birth multipliers pay the tested controlled source

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **ABD34**.
Status: exact fixed-core two-source dual estimate and vanishing complete tested-source mismatch. The constrained Young-row feasibility problem remains open.

Sources read completely: FHK34 **7b81965cc5ec5ba73192298b41fda9f6c459033a**, FCM34 **75ce5366c717b56e11421cf8a0343d5546aae833**, GBC34 **b349493d309a996f9d8be89564b88637489ceec6**, CAS34 **7fc8fd2c0988f014e338f2f917caa5243e9ae024**, and literal ZBU32 **13364903477669cc33c67f721b252a011b191c57**. CAS was independently checked in **51b1f6fac9e9479fb041890a1f892f8040aa9ac6**. The alignment and paired-source calculation below were reconstructed independently by `/root/native_challenge` in correspondence before this note was saved.

## 1. The precise live flow and two constraints

Use the freshly declared FHK+GBC law from CAS. Fix the structural height threshold M0, positive age band h0<=h<=H-zeta t, and resource gap T_w<T_*. The common row lies in [ell,U], with ell=lambda/2 and U=Lambda+lambda/2. At every live source exactly one cohort is present, because the two own-height domains are disjoint. Write I for that live colour and s=1-2I.

Take the actual cap

    rho_M(H)=MH/(M+H),  M=alpha^(-K), K>1,
    G(H)=(1+theta rho_M(H))^(-p),  0<p<=1,
    a_i=-G'(H_i)>0,

with theta fixed. The two global constraint coefficients in the one-half paired convention are

    b_H=chi(t)s delta_w^2W_j,  chi=T_*-t,
    b_B=(a_0-a_1)delta_w^2W_j/alpha.              (A1)

The constraints are A_H<=d_H and A_B<=d_B, with nonnegative allowances. Both use the actual live parent and the original source comparison row k. The current objective is the same passive full fixed-band current as FHK. It is declared before constructing this two-constraint law.

## 2. The two coefficients align pointwise on the live cores

The function

    a(H)=p theta rho'_M(H)(1+theta rho_M(H))^(-p-1)

is decreasing. On a live source H_I<M0, whereas the original global height sum gives H_(1-I)>=c/alpha-M0. For sufficiently small alpha,

    c_(M0,theta) p<=d(t,z):=a_I-a_(1-I)<=theta p. (A2)

For the lower bound, rho'_M(H_I)>=1/4 and
(1+theta rho_M(H_I))^(-p-1)>=(1+theta M0)^(-2) once M>=M0. On the opposite height, rho_M(H_(1-I))>=c'/alpha, so
a_(1-I)<=C p alpha^(p+1)<=C p alpha. These bounds are uniform for 0<p<=1 after the stated small-alpha restrictions.

Thus a_0-a_1=s d. For nonnegative dual multipliers tau_H,tau_B,

    tau_H b_H+tau_B b_B
       =s m(t,z)delta_w^2W_j,
    m=tau_H chi+tau_B d/alpha.                    (A3)

On the objective horizon chi>=chi_*=T_*-T_w>0. Define

    xi=alpha tau_H+p tau_B.

There are structural constants, allowed to depend on the fixed M0,theta and horizon gap, such that

    c xi/alpha<=m(t,z)<=C xi/alpha.               (A4)

In particular the multipliers cannot cancel through opposite source signs. This alignment is special to the fixed own-height cores and these two declared constraints; it is not claimed on an unrestricted parent.

## 3. A negative fixed-band gate excludes xi tending to zero

For the hard two-source dual, the support integrand is

    sup_(ell-k<=u<=U-k)u[c-s m delta_w^2W_j],

plus the original reference current and the nonnegative allowance terms tau_H d_H+tau_B d_B. Here c is the complete passive fixed-band coefficient.

Use FCM's support-function test: q=k on the controlled marks |w|<rho, q=ell on its complementary large marks, and zero control outside the objective horizon. The constant ell current is nonnegative. The small current costs C rho^(2-sigma).

At every live source the literal nonnegative height gives

    s delta_w^2W_j
       =alpha delta_w^2H_I-delta_w^2(G_I+E_j)
       >=-2alpha M0-delta_w^2(G_I+E_j).

The original barrier has full absolute curvature at most C alpha, while the cutoff curvature has its explicit classical debt epsilon_j. Combining this with the upper bound in A4 yields

    D_j(tau_H,tau_B)
       >=-C_0 rho^(2-sigma)
          -C_1 xi[M0 rho^(-sigma)+1+epsilon_j/alpha]. (A5)

Optimize rho proportional to sqrt(xi), when xi is small enough to remain in the fixed-band derivative range. After the original j-first passage, uniformly on bounded xi ranges,

    D_j(tau_H,tau_B)
       >=-C[xi^(1-sigma/2)+xi]+o_j(1).            (A6)

The fixed negative current gate therefore forces

    xi>=c_*>0                                  (A7)

along every near-minimizing sequence responsible for that gate, after the stated ordered passages. All constants are fixed before alpha and p tend to zero. This is the two-source extension of FCM, not an assumption that either individual multiplier is positive.

The same argument applies to the finite penalty realization. The quadratic control penalty costs its declared vanishing eta error; the additional quadratic multiplier term is nonnegative. Thus one may use its actual finite penalty multipliers without asserting attainment of an infinite-parameter hard dual.

## 4. The exact support controls the full native curvature

The admissible control interval contains [-lambda/2,lambda/2]. Therefore its one-half support is at least

    (lambda/4)|R|,
    R=c-s m delta_w^2W_j.                        (A8)

The original reference current and the fixed-band objective have a deterministic absolute bound C_J=C(h0,H,T_*), independent of alpha,p,j and the live flow. Nonnegative source-allowance terms can only improve A8. A bounded near-minimal dual value consequently gives

    int_0^T_* int M int_A |R|nu dt<=C_J+o(1).    (A9)

For finite control penalties subtract only their declared O(eta) support error. No derivative of a posterior is involved.

On the objective horizon, A4, A8--9, and the same bound on int|c| give

    int_0^T_w int M int_A |delta_w^2W_j|nu dt
                           <=C alpha/xi+o(1).   (A10)

The exterior absolute-curvature debt of the original classical annulus remains separate. With A7 and its prescribed removal,

    int_0^T_w int M A_Wj dt<=C alpha+o_j(1),
    A_Wj(t,z)=int |delta_w^2W_j(t,z)|nu(dw).       (A11)

For use in normalized bounds, the exterior error is removed at fixed alpha first, so o_j(1)/alpha tends to zero. A statement uniform in arbitrarily chosen multipliers before that passage is not needed.

This is a resource on the actual live source carrier. It gives no automatic material or curvature estimate on a new receiving spatial fibre or a deterministic flight.

## 5. The previously unsigned tested controlled source vanishes

Let q' be ANY even trial row in the same structural interval [ell,U], evaluated on this fixed actual live flow. Let phi_i(t,h,z) be the actual feature pre-tests of CAS, with 0<=phi_i<=1. Consider the complete controlled-source difference

    C_(q',k)(t,h)=sum_i int M(dz) G'(H_i(z))phi_i(z)
                    int (q'-k)(z,w)[H_i(z+w)-H_i(z)]nu(dw).

Pair the original even marks FIRST. The inner integral is one half of the corresponding delta^2H_i integral. Since |G'|<=p theta and the original rows are bounded,

    |C_(q',k)(t,h)|
       <=C p/alpha int M[A_Wj+C alpha+epsilon_j]. (A12)

The estimate uses the literal identity
alpha delta^2H_i=(1-2i)delta^2W_j+delta^2(G_i+E_j)
for BOTH height fields. It does not require either receiving height to lie in its own core.

Integrating A12 on the fixed band and applying A11 proves, uniformly over these trial rows,

    int_0^T_w int_(h0)^H_t |C_(q',k)(t,h)|dhdt
                                      <=C p+o_j(1).        (A13)

Thus CAS C13's original-k versus actual-q source mismatch closes on this particular negative-gate, near-optimal two-constraint law. No sign has been assigned to a posterior-tested source constraint. Its absolute size is paid instead by the aligned dual's original absolute-curvature estimate.

## 6. Uniform trial action freezing, and the remaining feasibility issue

CAS supplies the full cap birth under the ACTUAL row q. Since q>=ell and q'<=U,

    B_(q')<= (U/ell) B_q

on the same parent and actual height fields. Therefore CAS's all-mark Cauchy estimate applies uniformly to any such q'. Its fixed-band feature-to-passive comparison is also uniform over these bounded rows. If p->0, alpha^p->0 and d_B->0, A13 consequently yields

    original-k source-subtracted action of q'
                 = passive complete current of q' +o(1),   (A14)

uniformly over the trial row interval, on this fixed actual flow.

PYF34's structural-floor Young row lies in that interval. Its favorable unconstrained action may therefore be compared numerically with its passive current here. It is STILL not known to satisfy the own-height and birth constraints on this flow. The actual optimizer is constrained by those two linear sources, and A14 does not remove their dual penalties. In particular a source of size O(alpha) or O(p) may have a nonvanishing product with multipliers of size 1/alpha or 1/p.

Positive allowance d_B=D_B p can make the scaled birth multiplier p tau_B small when D_B is large, without changing the own-height sink budget. That observation does not eliminate the independent alpha tau_H mode. No constraint feasibility or final current sign is asserted.

## Outcome

The two source coefficients reinforce one another on the true fixed-height cores. A negative optimized current therefore supplies enough absolute original curvature control to pay the formerly unsigned posterior-tested source difference. The remaining gate is the actual mean-height/source feasibility of a favorable row, rather than an unidentified source convention.
