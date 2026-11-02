# A shared-data past resolvent reduces the log comparison to one mixed current

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: exact finite-past construction and conditional contact reduction,
self-checked; independent review requested. The final mixed-current
inequality and a fully localized contact construction remain open.

This construction is motivated by CTO4's unpaid initial curvature layer
and SLE's obstruction to a data-independent supersolution majorant.
It retains the SAME evolving complementary data inside the reference
operator. A velocity soft minimum supplies a structural contact
curvature; the resulting averaged source loss is paid by actual negative
collision. The price is an explicit mixed transport current.

## PRC1. Data, reference operator, and finite-past resolvent

Let 0<delta=exp(-L)<=exp(-1), so L>=1. For one bounded function
-1<=f<=1 define at each original phase point

    U_0=1-f+delta, U_1=1+f+delta,
    F_i=-log U_i,       -log 3<=F_i<=L.

Write Z=(x_0,v_0,x_1,v_1),
J(t,Z)=F_0(t,x_0,v_0)+F_1(t,x_1,v_1), and

    D_ref=partial_t+v_0.grad_(x_0)+v_1.grad_(x_1)
                    -(lambda/2)(L_nu^(v_0)+L_nu^(v_1)),
    nu(dw)=|w|^(-d-sigma)dw.

Let S_s be the constant backward kinetic semigroup with this transport
sign and velocity amplitude lambda/2 in each coordinate. For r,T>0
define

    Q(t,Z)=integral_0^T r exp(-rs) S_s J(t-s,.) (Z) ds
                                           +2L exp(-rT). (PRC1.1)

Only the displayed finite past of f is used. For smooth data with the
needed differentiation/integrability, integration by parts in s gives

    D_ref Q=r(J-Q)
                  +r exp(-rT)[2L-S_T J(t-T)]
             >=r(J-Q).                                 (PRC1.2)

The terminal cap has the favorable sign because J<=2L. This is not
a replacement of the zero-jump branch; the entire finite-past integral
and its actual endpoint term have been differentiated.

The reference acts independently on the two particles and J is a sum,
so Q=Q_0(t,x_0,v_0)+Q_1(t,x_1,v_1), with each Q_i carrying cap
L exp(-rT). In particular -log3<=Q_i<=L.

## PRC2. Shared-data height gain survives the past average

Fix a compact family of starting phase pairs and an age interval
[s_0,s_1] contained in (0,T). CTO1--3 give a uniform theta_0>0 for
the overlap of the two constant physical marginals on this family.
At each age s, BOTH terms use f at the same physical time t-s.
The complementary identity therefore gives

    S_s J(t-s)<= (2-theta_0)L,       s_0<=s<=s_1.

Consequently, on that compact starting family,

    Q<=(2-theta_Q)L,
    theta_Q=theta_0(exp(-rs_0)-exp(-rs_1))>0.            (PRC2.1)

Elsewhere Q<=2L remains valid. The constants can be fixed before
choosing L. For example, after choosing r one can use ages of order
1/r and T of order 3/r, enlarging the fixed past/phase buffer as
needed. The original solution must actually be available there.

## PRC3. A velocity soft minimum with controlled curvature

Let gamma_B be the normalized d-dimensional Gaussian
(B/pi)^(d/2) exp(-B|w|^2), B>0. Fix K0>0, set kappa=K0/L, and
define, at fixed physical positions,

    P_i(t,x,v)=-(1/kappa)log integral gamma_B(w-v)
                                         exp(-kappa Q_i(t,x,w))dw,
    P=P_0+P_1.                                         (PRC3.1)

Let rho_i be the corresponding probability density in w. Since
osc Q_i<=L+log3,

    rho_i(w)<=C_rho gamma_B(w-v),
    C_rho=exp(K0(1+log3)),                              (PRC3.2)

uniformly for L>=1. Direct center differentiation gives

    grad_v P_i=(2B/kappa)(v-E_(rho_i) W),
    D_vv P_i=(2B/kappa)I-(4B^2/kappa)Cov_(rho_i)(W)
                                              <=(2B/kappa)I. (PRC3.3)

These center derivatives require only bounded Q_i. Time/position
derivatives used below require the ordinary dominated passage; this
holds for a fixed smooth bounded-derivative regularization. No bound
for those derivatives is claimed from the height alone.

The soft minimum also retains a strict shared-data height gain on a
fixed compact phase family. Enlarge its velocity box so that the
Gaussian product has probability at least m_B>0 in a region where
(PRC2.1) holds. Then

    -2log3<=P<=(2-theta)L,
    theta=(1/K0)log[1+m_B(exp(K0 theta_Q)-1)]>0.         (PRC3.4)

This uses Q<=2L on the rest of the Gaussian integral. It does not
assert separate height gains for each P_i.

## PRC4. Exact soft transport and nonnegative Jensen debt

At each fixed (t,x_i,v_i), put

    T_i=E_(rho_i)[(v_i-W).grad_(x_i) Q_i(t,x_i,W)],
    T_mix=T_0+T_1.

Velocity translation inside the Gaussian integral and Jensen give

    P_i(v+ell)-P_i(v)
             <=E_(rho_i)[Q_i(W+ell)-Q_i(W)].             (PRC4.1)

The difference is nonnegative after moving the left side to the
right. Integrating it against (lambda/2)nu defines a nonnegative
quantity J_soft,i; use paired increments and the actual smooth
regularization to justify the integral. Write J_soft=sum_i J_soft,i.

The exact transport differentiation and (PRC1.2) now yield

    D_ref P >= r(E_rho J-P)
                 +(r/kappa)sum_i KL(rho_i||gamma_B)
                 +T_mix+J_soft.                         (PRC4.2)

Here E_rho J is the sum of the two actual posterior averages at the
SAME respective physical positions. The entropy identity used is

    P_i=E_(rho_i)Q_i+(1/kappa)KL(rho_i||gamma_B).

The unresolved transport term has the exact differential form

    T_mix=sum_i [
       (kappa/(2B)) grad_(v_i)P_i.grad_(x_i)P_i
                         -(1/(2B))tr(D_(x_i v_i)P_i)].   (PRC4.3)

It is retained with its sign. The velocity curvature bound in PRC3
does not bound this term.

## PRC5. A small scaling places an actual contact near the ceiling

Choose 0<a<=theta/16. Suppose J-aP has a global receiving upper
contact at (t_hat,Z_hat), with the appropriate past-time derivative
sign, and both this contact and a comparison point Z_* lie in the
compact family of (PRC3.4). Assume

    J(t_*,Z_*)>=2L-epsilon_0

and the contact value is at least that comparison value of J-aP.
This is a contact hypothesis; existence/localization is not inferred
from the height bounds alone.

At the contact, put eta=2L-J. Since P>=-2log3,

    eta<=a(2-theta)L+epsilon_0+2a log3.                 (PRC5.1)

For sufficiently large structural L and sufficiently small
epsilon_0/L, this gives

    J-P-eta>=theta L/2.                                (PRC5.2)

The scaling a is essential: a maximum of J-P without it need not
have its two original values near their common upper ceilings.

## PRC6. Averaged receiving-source loss is paid by actual negative collision

At the actual contact define

    N_i(w)=[2F_i(v_i)-F_i(v_i+w)-F_i(v_i-w)]_+,
    N_i=integral N_i(w)nu(dw),       N=N_0+N_1.

The global ceiling F_i<=L gives, pointwise in w,

    F_i(v_i)-F_i(v_i+w)<=N_i(w)+(L-F_i(v_i)).           (PRC6.1)

This uses the ACTUAL mirror receiver; no derivative estimate or
absolute first-moment integral is needed. The Gaussian density bound
and the finite constant

    C_gamma=sup_w gamma_B(w)|w|^(d+sigma)<infinity

therefore imply

    E_rho J >= J-C_rho C_gamma N-eta.                   (PRC6.2)

The sum eta is exactly the sum of the two original ceiling deficits.
Combining with PRC4--5 gives

    D_ref(aP)>= ar theta L/2-ar C_rho C_gamma N
          +(ar/kappa)sum_i KL(rho_i||gamma_B)
          +a T_mix+a J_soft.                            (PRC6.3)

This pays the velocity averaging of the reference source at the
same physical positions. It does not average in physical x.

## PRC7. The original even rows yield the opposing contact inequality

At the same contact, the actual classical equations for F_i give
T_pair J=sum_i N_(K_i)F_i-sum_i h_i/U_i. If the original source
norm is at most H0, the source sum has absolute value at most
2H0 exp(L).

Split EACH actual row as

    K_i=(lambda/2)nu+R_i,       lambda/2<=R_i/nu<=Lambda.

The constant part obeys N_nu F_i<=L_nu F_i<=L_nu(aP_i)
by log convexity and the actual receiving contact comparison.
The residual row is still increment-even.

The global velocity upper curvature in PRC3 implies at the contact

    F_i(v_i+w)-F_i(v_i)<=p_i.w+M|w|^2,
    M=aB/kappa=aBL/K0.

Pairing w and -w in the nonlinear logarithmic collision gives

    1-[exp(-Delta_+F_i)+exp(-Delta_-F_i)]/2
                 <=1-exp(-delta_w^2 F_i/2).

On positive centered differences this is at most min(M|w|^2,1);
on negative centered differences it is at most -N_i(w)/2. Thus

    D_ref(aP)<=C(d,sigma)Lambda M^(sigma/2)
                                      -(lambda/4)N+2H0 exp(L). (PRC7.1)

Only the actual selected rows are used. The cap by 1 in the positive
LOG collision is what keeps this cost sublinear in L for sigma<2.

Choose the structural rate r (and a) so that
ar C_rho C_gamma<=lambda/8. Comparing (PRC6.3) and (PRC7.1) gives

    ar theta L/2+(lambda/8)N+a J_soft
        +(ar/kappa)sum_i KL(rho_i||gamma_B)+a T_mix
       <=C Lambda (aBL/K0)^(sigma/2)+2H0 exp(L).         (PRC7.2)

The left side contains the actual negative collision, the actual
soft Jensen debt, and posterior entropy with favorable signs.

## PRC8. Exact remaining gate

The construction removes the need to compare arbitrary rough initial
data to a universal supersolution. The finite-past cap has a checked
sign, the shared-function height gain is kept inside the construction,
the contact velocity curvature is uniform, and its averaged velocity
source loss is absorbed by the actual remaining rows.

It does NOT pay T_mix. A sufficient next step is a bound at the actual
contact of the form

    T_mix+J_soft+(r/kappa)sum KL
          >=-r theta L/4-C L^beta,       beta<1,         (PRC8.1)

with structural constants, together with a fully checked localization
and contact construction. Then (PRC7.2), large fixed L, and a
sufficiently small normalized source would contradict the near-extreme
pair. The point of the formula is to identify a concrete signed
quantity, not to assume its payment.

A full-phase Gaussian would commute with characteristic transport if
its covariance were transported correctly, but it would also average
J in physical position. PRC6 pays only the actual velocity receiver
loss, so that substitution would introduce a new unpaid spatial
source comparison. Likewise omitting the mixed derivative in PRC4.3
would change the reference equation. The original Holder target
remains unresolved at this explicit interface.
