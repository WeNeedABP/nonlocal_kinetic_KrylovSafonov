# A bounded intrinsic bridge potential on the actual source carrier

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **WIP34**.
Status: exact auxiliary feature, actual weighted curvature reserve,
and bounded-multiplicity finite-action payment of its new debit.
The linear intrinsic matrix term and the frozen incoming variance label
are not thereby eliminated.

## P1. The exact intrinsic process

The complete old BIE source,
`research/2026-10-30-second-window/bridge_intrinsic_coefficient_energy.md`,
blob **cdf8977e749d6fc6e3d6098fb72d64650c9360f6**, has been read. Fix one
actual PMG frozen residual row as in LBC34/RGT34. In its normalized
tilted Brownian coordinates write

    h_s=P_(1-s)f, b_s=grad log h_s(B_s),
    H_s=Hess log h_s(B_s), J_s=I+(1-s)H_s,
    dB_s=b_s ds+dW_s.

BIE proves db_s=H_s dW_s and
`d log h_s(B_s)=(1/2)|b_s|^2 ds+b_s.dW_s`.
The even row gives b_0=0. Define

    Z_s=(1-s)|b_s|^2+4 log[h_s(B_s)/h_0(0)],
    K_s=||J_s-I||_F^2/(1-s)+|b_s|^2,
    xi_s=(2J_s+2I)b_s.                              (P1)

Direct Ito calculation yields the EXACT relation

    dZ_s=K_s ds+xi_s.dW_s.                           (P2)

Because f stays in fixed positive bounds, heat differentiation and
PMG's uniform Jacobian bounds give structural constants K0,Cxi with

    |Z_s|<=K0,     |xi_s|^2<=Cxi K_s,     Z_0=0.    (P3)

For example `(1-s)|b_s|^2<=C(d,M/m)` and
`Cxi=4(1+M/m)^2` is valid. These are pathwise bounds; no unweighted
conditional average has replaced the source carrier.

## P2. Make the potential vanish at BOTH physical mark faces

Fix the actual future residual clock and age, with its c0>0. Let

    q=Q(1-s),    omega_s=q/(q+c0),
    omega_s'=-Q c0/(q+c0)^2.                         (P4)

The potential omega_s Z_s is zero at the incoming face because Z_0=0
and tends to zero at the physical endpoint because Z is bounded and
omega_s tends to zero. No terminal limit of the measurable row's
derivatives is needed for this conclusion.

For the ACTUAL arithmetic capped height martingale U_i>=1 put

    g_i=U_i^(-p),
    gtilde_i=g_i exp(epsilon omega_s Z_s),            (P5)

where epsilon>0 is fixed and small if a close comparison is desired.
Both physical faces agree exactly with g_i. Throughout the interior,

    exp(-epsilon K0)g_i<=gtilde_i<=exp(epsilon K0)g_i. (P6)

The original finite entrance height mean/Bregman term, physical
transport, endpoint feature, and physical-age faces are unchanged.
P5 is used only INSIDE filled residual marks. Its positive interior
curvature is not a new original receiving source.

## P3. Exact scalar source completion, including the weights

In these coordinates the actual U_i has differential
`dU_i=zeta_i.dW_s`. Set a_i=zeta_i/U_i and

    m_i=-p a_i+epsilon omega_s xi_s,
    L_i=(p/2)|a_i|^2+epsilon omega_s K_s.

Then the complete multiplicative differential is

    dgtilde_i/gtilde_i
       =m_i.dW_s+
         [(1/2)|m_i|^2+L_i+epsilon omega_s' Z_s]ds.  (P7)

Weighted Cauchy--Schwarz and P3 imply

    |m_i|^2<=(2p+epsilon Cxi)L_i.                   (P8)

For clarity, the two coefficients in this Cauchy estimate are 2p for
`-p a_i`, relative to `(p/2)|a_i|^2`, and at most epsilon Cxi for
`epsilon omega xi`, relative to `epsilon omega K`; omega<=1.

Choose any 0<delta<1 and define

    chi=(2p+epsilon Cxi)/
                    [2p+epsilon Cxi+2(1-delta)]<1.

P7--8 give the ACTUAL drift lower bound

    drift(gtilde_i)
      >=gtilde_i |m_i|^2/(2chi)
        +[delta exp(epsilon omega Z)/(p+1)] B_i
        +delta epsilon omega gtilde_i K_s
        -epsilon K0 |omega_s'|gtilde_i,              (P9)

where

    B_i=(p(p+1)/2)g_i|a_i|^2

is the true original arithmetic-height convex curvature per ds.
All weights in P9 are predictable on this actual bridge, conditional
on the frozen permitted future clock. In particular P9 is stronger
than multiplying BIE's unweighted integrated estimate by an arbitrary
posterior after the fact.

## P4. Observed Hellinger action and the intrinsic reserve

Observe gtilde through the ORIGINAL PMG current and Gaussian kernel
with covariance `Sigma_0+2bq DD^T`. Let ntilde_i be its output density,
etilde=sqrt(ntilde_0 ntilde_1), and Ttilde_i=etilde/(2ntilde_i).
Every source term below is the observation of P9 tested by THIS
actual first variation. For example the intrinsic reserve is

    K_obs=sum_i int dy Ttilde_i(y)
                  E[gtilde_i K_s K_observer(y-V_s)]. (P10)

It is not an expectation under a passive copy of Ttilde.

Let A_i(y)=E[gtilde_i sigma_s sigma_s^T K_observer]/ntilde_i,
where `sigma_s=sqrt(theta_j)J_s`, and put

    d=D log(ntilde_1/ntilde_0),
    I_A=int etilde d^T[(A_0+A_1)/2]d,
    I=int etilde|d|^2.

Define R_A to be the EXACT signed matrix-divergence remainder in
the diffusion action after its principal `I_A/8` term. Equivalently,

    R_A=(1/2)sum_i int (ntilde_i A_i):D^2 Ttilde_i-I_A/8.

The density equation, P9, and the same matrix Cauchy completion used
in the already checked Gaussian source action give

    d_s Etilde
      >=(1-chi)I_A/8-bQ I/4+R_A
        +delta/(p+1) S_orig,tilde
        +delta epsilon omega_s K_obs
        -epsilon K0 |omega_s'|Etilde,                (P11)

where S_orig,tilde is the observed actual B_i weighted additionally by
`exp(epsilon omega Z)` and by Ttilde. To verify the completion without
assuming a gradient formula for a new height, use P7's martingale
coefficient m_i. The first source in P9 has observed action S_m and
the associated current pairing is bounded by
`sqrt(chi S_m I_A/2)`. Minimizing `S_m-sqrt(chi S_m I_A/2)` yields
`-chi I_A/8`, exactly as displayed.

If `sigma sigma^T>=lambda_* Q I` and
`b<=(1-chi)lambda_*/4`, then the first two terms leave at least
`(1-chi)lambda_* Q I/16`. The old centered-variance estimate applies
algebraically to R_A with these new positive populations, but it must
remain if no sharper signed estimate is proved. P11 does not discard
that matrix-divergence remainder.

Since both colour densities satisfy P6, their first variations differ
from the original ones by at most exp(epsilon K0). Thus the weighted
original source in P11 is comparable, with explicit factors
exp(plus/minus 2epsilon K0), to the original actual tested source.
The new intrinsic reserve is likewise on the SAME original parent.

In particular, after bounding the fixed theta_j/Q ratios, P10 retains
the critical weighted square discrepancy from the frozen incoming
scalar covariance:

    omega_s K_s >=omega_s ||J_s-I||^2/(1-s)
                          =Q||J_s-I||^2/(q+c0).     (P12)

The factor `J_s^2-I=(J_s+I)(J_s-I)` has the same bound up to a structural
constant. The frozen scalar theta_j/Q itself is not controlled by P12.

## P5. The added debit has bounded physical-action multiplicity

The only new adverse term in P11 is

    epsilon K0 Q c0/(q+c0)^2 Etilde ds.              (P13)

For one original mark its scalar fraction weight integrates to
`Q/(Q+c0)<=1`. More importantly its actual population can be transferred
by RGT34, preserving the original common-Gaussian finite action.
P6 and RGT18 give

    Etilde<=exp(epsilon K0) C_*
                       [(p+1)E_base+A_G(m(s)Q)],    (P14)

on exactly the same physical parent and base observer. Under the
original change Q'=m(s)Q, the action weight from P13 is

    w_new(Q',c0)=int_0^1
       [m(s)^(a+1) Q' c0/
             (Q'(1-s)+m(s)c0)^2]ds
       <=m_max^(a+1)/m_min.                         (P15)

The last inequality follows by replacing m in the denominator by
m_min and integrating the derivative of
`1/(Q'(1-s)+m_min c0)`. It is UNIFORM in Q' and c0. Unlike the original
RGT history weight, it has no logarithmic multiplicity.

The base term is the exact finite scalar weight

    int nu_a(dQ) Q/(Q+c0)
           =[c_a pi/sin(pi a)]c0^(-a).              (P16)

Thus P13 costs at most a structural multiple of

    epsilon K0 exp(epsilon K0) C_*
        [(p+1)c0^(-a)E_base+int nu_a(dQ')A_G(Q')].   (P17)

The physical Gaussian action in P17 carries its actual branch rate c
in FCH's ledger. Taking epsilon small allows its portion of P17 to
use a prescribed small fraction of that SAME favorable action. The
base critical term remains, and all constants C_* from RGT are kept.
No coefficient energy is charged to a second source copy.

## P6. What is established and what still needs a signed argument

This constructs a bounded mark-interior potential with zero physical
faces, actual posterior-weighted intrinsic coefficient production, and
an added debit whose finite Gaussian-action carrier has bounded
multiplicity. It gives a rigorous route to using BIE inside the native
nonlinear source ledger, rather than assuming raw BIE energy survives
an output posterior.

The coefficient remainder is still linear and signed before estimating
it. A square reserve alone does not turn
`int |J-I|/(1-s)` into a uniform bound; a naive Cauchy estimate retains
a square root of a logarithm. The incoming scalar variance theta_j/Q
also remains arbitrary across histories. The next step is to combine
P11--12 with that exact signed matrix remainder or the full FCH channel
gap. No unrestricted history absorption or Holder theorem is claimed.
