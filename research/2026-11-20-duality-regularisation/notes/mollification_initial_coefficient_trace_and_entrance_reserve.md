# The initial coefficient has a native height trace and an exact entropy entrance reserve

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **ICT34**.
Status: exact scalar trace and a modified actual entropy ledger which
retains the initial coefficient tag at its own entrance. The moving
output tests and the row-specific Q profile are not identified across
different clocks or auxiliary fractions.

Inputs: IGS34 v2, exact blob
**f75baf32db7ed17a75e6ca5dc36a85a74a5062d6**; EBI34 fractional revision,
**e2b2fc1165d7b2b8e2425f3ecb103ae3d395a9f1**; RGT34,
**5ef555784a4c9e931ff6b33cbfbfe58f4a7588c7**; and NWR34,
**21e0484631d5216766e826dd559df0c9dcd269f3**. All are retained in this
window's `notes/` directory. This note also records the independently
noticed joint convexity of the scalar trace functional.

## T1. Scalar trace on the actual arithmetic-height bridge

Fix the actual residual PMG row, original mark Q and incoming history.
Use normalized tilted Brownian time 0<=s<=1, its own Brownian motion W,
and

    A_s=J_s-I,
    dA_s=-A_s J_s/(1-s)ds+grad J_s.dW_s,
    dU_s=zeta_s.dW_s,    U_s>=1,
    g_s=U_s^(-p),       0<p<=1.                      (T1)

The height U_s is the conditional mean of the TRUE receiving height
under this same row. Put

    B_g=(1/2)p(p+1)U^(-p-2)|zeta|^2,
    ell_g=-p U^(-p-1)zeta.

Then `dg=ell_g.dW+B_g ds` and

    |ell_g|^2/g=[2p/(p+1)]B_g<=B_g.                (T2)

Ito's formula gives exactly

    drift d(g||A||^2)
      =-2g tr(A^2J)/(1-s)+g||grad J||^2
          +||A||^2 B_g+2 ell_g.(A:grad J).          (T3)

The last three terms are nonnegative: Cauchy and T2 complete their
square. Equivalently `(U,A)->U^(-p)||A||^2` is jointly convex for
0<p<=1. Since J<=Lambda_J I,

    E[g_s||A_s||^2]
       >=(1-s)^(2Lambda_J)g_0||A_0||^2.            (T4)

Every expectation here is conditional on the fixed incoming history.
Multiplying by a nonnegative incoming-history factor preserves T4.
For any beta>0, integration on [0,beta] with beta<1 therefore gives
an explicit interior control of this SAME initial height tag.

There is also a full endpoint trace:

    g_0||A_0||^2
       <=2Lambda_J E int_0^1 g_s||A_s||^2/(1-s)ds. (T5)

To see it, integrate T3, move the completed square to the adverse
side, and use `E[g_s||A_s||^2]->0` as s increases to one. This terminal
limit follows from g<=1 and BIE's L1 limit `E||J_s-I||^2->0`.
Localized formulas justify the calculation before passing through the
nonnegative energy terms; an infinite right side is permitted.

T4--T5 do not by themselves carry an output test T_s(y) or an observer
kernel K_s(y-V_s). They are not a theorem about two separately tagged
Hellinger populations.

## T2. The exact price of an arbitrary moving scalar test

Let phi_s>=0 be an adapted scalar semimartingale, with

    dphi_s=beta_s ds+eta_s.dW_s,

initially bounded away from zero and localized so all products exist.
The extra terms in T3 after multiplying by phi are exactly

    g||A||^2 beta
       +eta.[||A||^2 ell_g+2g(A:grad J)].           (T6)

For 0<p<1, completing the gradient square and then the height-current
square yields the usable inequality

    phi_0 g_0||A_0||^2
       <= E int_0^1 phi g||A||^2
          [2Lambda_J/(1-s)-beta/phi
                     +C_p |eta|^2/phi^2]ds,
    C_p=(2-p)/[2(1-p)],                             (T7)

provided the terminal product vanishes. Otherwise the same statement
has `phi_0 g_0||A_0||^2-E[phi_1 g_1||A_1||^2]` on its left; a positive
terminal term may not simply be dropped. For a direct check, let
a=ell_g/g, t=eta/phi. The adverse
quadratic remainder divided by phi g is at most

    ||A||^2[|a|^2-B_g/g+a.t+|t|^2]
       <=C_p ||A||^2 |t|^2,

because `B_g/g=[(p+1)/(2p)]|a|^2`.

Thus a moving Gaussian observation has a real generator and score
cost, and a moving Hellinger first variation has its real time
derivative. They cannot be removed by calling phi a passive weight.
The endpoint p=1 requires retaining the exact T6 rather than T7.

## T3. Preserve those tests by using the actual entropy evolution

There is a different, exact way to retain an initial coefficient tag
in the entropy ledger. It uses the actual output tests at every
fraction and produces a positive finite auxiliary entrance. It does
not claim that the tests in T4 are frozen physical tests.

Let P_s be EBI's endpoint-balanced potential, with

    P_0=P_1=0,
    dP=(Kbar-c_ent)ds+xibar.dW,
    Kbar>=c_intr[||grad J||^2+||A||^2/(1-s)+|b|^2],
    |xibar|^2<=Cbar Kbar,
    0<=c_ent<=K0,    |P|<=3K0.                     (T8)

Choose a fixed positive kappa such that

    kappa<=c_intr/(4Lambda_J),

and set

    P_s^kappa=P_s+kappa||A_s||^2,
    K_s^kappa=Kbar_s+kappa||grad J_s||^2
                         -2kappa tr(A_s^2J_s)/(1-s),
    xi_s^kappa=xibar_s+2kappa(A_s:grad J_s).         (T9)

Then

    P_0^kappa=kappa||A_0||^2,    P_1^kappa=0,
    dP^kappa=(K^kappa-c_ent)ds+xi^kappa.dW,
    K^kappa>=(1/2)Kbar+kappa||grad J||^2.           (T10)

If `M_A=sup||A||_F`, then

    |xi^kappa|^2
       <=[4Cbar+8kappa M_A^2]K^kappa.              (T11)

All constants are structural. The bound on P^kappa is
`3K0+kappa M_A^2`. These statements are on the same original
tilted Brownian bridge, not on a newly tilted endpoint law.

Take EBI's constant mark weight

    w_Q=[Q/(Q+c0)]^gamma,    gamma>a,

and define the actual interior features

    gtilde_i=U_i^(-p) exp(epsilon w_Q P_s^kappa).    (T12)

This construction works for all p>0, even though the separate scalar
trace T4--T5 was stated for p<=1. The entire source-current completion
of EBI applies with K^kappa,xi^kappa. Its constants use T11, its
retained intrinsic energy is at least one half of the previous one,
and its only new bounded-potential debit is still

    epsilon K0 w_Q Etilde ds.                       (T13)

In particular there is no new time derivative of an output test to
estimate by hand. Each Ttilde_i is the ACTUAL first variation of the
current modified output density. The exact signed matrix remainder
must also be computed from those modified densities; an old remainder
is not silently carried across the modification.

## T4. Exact finite entrance gain with its honest parent

At the start of the actual residual bridge, let

    n_i^0(y)=E_parent[g_i0 K_entr(y-Z_0)],
    e^0=sqrt(n_0^0 n_1^0),
    T_i^0=e^0/(2n_i^0),
    H0=||J_(R,0)(Q)-I||^2.                         (T14)

Here g_i0=F(U_i0), where U_i0 is the true conditional receiving
height mean. K_entr is the ACTUAL entrance observer including the
full current mirror. H0 is a tag of that same incoming parent and
original Q. It may vary among parents because their full rows differ.

For ell>=0 set

    E_entr(ell)=int sqrt(
       E_parent[g_00 exp(ell H0)K_entr]
       E_parent[g_10 exp(ell H0)K_entr])dy.

Each parent integral is log-convex in ell; their geometric mean is
log-convex, hence convex, and integration preserves convexity.
Differentiating at zero gives

    E_entr'(0)
       =sum_i int T_i^0(y) E_parent[g_i0 H0 K_entr]dy.

Consequently the exact extra finite entrance in T12 is bounded below by

    E_entr(epsilon kappa w_Q)-E_entr(0)
       >=epsilon kappa w_Q
           sum_i int T_i^0 E_parent[g_i0 H0 K_entr]dy. (T15)

The physical pre-feature and the final receiving feature have not
changed. One includes T15 as an additional positive auxiliary entrance
after the original arithmetic entrance. The full original signed
height mean and original finite entrance Bregman remain unchanged.
The observed operational source and matrix terms then belong to T12.

This proves a source-compatible initial-tag reserve in that NEW
entropy ledger. It is not an inequality obtained by replacing a
moving posterior with a frozen one in T5. The right side of T15 is
exactly its own unmodified entrance first variation, not a physical
pre-test, a later bridge test, or a post-jump test.

## T5. Payment, limitations and the next native interface

The features T12 remain within a structural exponential factor of
the original actual features. RGT therefore bounds T13 on the same
parent/base channel, with only that factor changed. The all-Q finite
common-G action multiplicity remains at most m_max^a, and the critical
base-overlap term remains

    C epsilon c_a B(gamma-a,a)c0^(-a)E_base.         (T16)

Its actual physical/age allocation must be made. In particular, if
epsilon must tend to zero with a vanishing native age exponent, both
the initial reserve T15 and the retained intrinsic reserve keep that
same epsilon. Neither becomes a fixed uniform coercivity constant.

NWR's scalar resolvent can be integrated against incoming factors
independent of Q. The actual tag carrier in T15 depends on Q through
the receiving mean, mirror observer and entropy first variation.
Therefore NWR17 cannot simply be inserted under T15. The exact
remaining obligation is to control the row-specific resolvent of
THAT Q-dependent profile (or to compare it with an honestly frozen
incoming profile using retained finite source action). T15 closes
the moving-test bookkeeping of an initial reserve, not this profile
comparison or the unrestricted Holder theorem.
