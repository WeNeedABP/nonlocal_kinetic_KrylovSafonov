# Natural mark increments of the explicit Student future potential

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **PMI37**.
Status: **proved auxiliary potential regularity and physical product bound;
independent audit requested**. The complete weighted entropy/covariance-copy
identity is not asserted here.

## 1. Formula, sources and scope

The potential work in this window uses TPD26's explicit Student barrier
rather than an unproved regularity statement for a variable-row transition
kernel. This note supplies its full physical-mark regularity, uniformly
over the terminal cutoff. That proves the additional premises A14 and A18
in ACP37 for this explicit potential and its fixed-parameter exponential.

The complete TPD26 proof, blob
`6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, and its complete matching audit,
`721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`, were read. The exact source is
`../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`.
The fixed-covariance score geometry is GSC37,
`potential_gaussian_negative_kernel_score_clock.md`,
`ce1767a307c609feac6bdcec4697eb7304b337fa`, with audit
`d8ad894ad275ba2a946f26cacf4f71138077be3b`.
The full RTO/CFC moment statements are used at the fixed structural
observer intensity, never in an intensity tending to zero. ACP37 is
`repair_affine_cap_contrast_and_product_energy.md`, frozen blob
`b05326efae305434232da62cc60ed8a8ceca355e`.

Fix one terminal T and the independent future observer realization N.
For each u<T put h_u=T-u. GSC's scalar blocks give

    kappa_u=h_u^(-1/sigma) sqrt(g_u),
    c_u=S_(1,u)/S_(2,u)>=1,
    g_u=S_(2,u)/(S_(0,u)S_(2,u)-S_(1,u)^2)>0.             (M1)

The normalized covariance at every u has the same distribution. Its
positive and inverse matrix moments imply

    sup_u E_N[g_u^p+g_u^(-p)+c_u^p]<infinity,
                                           every finite p>0. (M2)

For example g_u is a diagonal block of the inverse covariance, g_u^(-1)
is its Schur complement and is bounded by S_(0,u), and
c_u<=S_(1,u) S_(2,u)^(-1). Positive/inverse matrix moments pay all these
quantities by Holder. Independence of the covariance at different times
is neither true nor used below.

Work in the common free-transport chart, with physical mark map
L_t w=(-t w,w). For phase displacement e define

    A_u=c_u/h_u,
    Pi_u e=A_u e_x+(1+A_u u)e_v,
    b_u(t)=1+A_u(u-t),
    ell_(t,u)=int_t^u b_u(s)^sigma ds.                    (M3)

In particular Pi_u L_t w=b_u(t)w. This is the literal simultaneous
source/receiver increment; the potential is not frozen at its source.

Let W_rho(s,z) be TPD26's full-row Student barrier. Constants absorb the
fixed upper row endpoint in its time argument. In explicit form,

    W_rho(s,z)=C rho^beta (a_*s+rho^sigma)^(-beta/sigma)
        [1+|z|^2/(R_*^2(a_*s+rho^sigma)^(2/sigma))]^(-theta), (M4)

where beta,theta,a_*,R_*>0 are fixed structural constants from TPD.
The proof below needs this explicit formula, not a separate semigroup
derivative estimate. Choose

    0<r<min(1,sigma),   0<eta<min(r,beta).

Set

    B_u(t,e)=C_r sum_(j>=0) 2^(-rj)
             W_(2^j/kappa_u)(ell_(t,u),Pi_u e),

    P_N^epsilon(t,e)=C int_t^(T-epsilon)
                                  kappa_u^sigma B_u(t,e)du, (M5)

with P=0 when t>=T-epsilon. This is exactly the dyadic Student future
potential formula under consideration. Its universal superpotential
sign and its use in a complete functional are separate questions; this
note proves the regularity and moment bounds directly for M5.

## 2. A projection clock inequality removes the large slope

Write s=u-t, A=A_u>=0 and b=b_u(t)=1+As. Reversing the integration
variable in M3 gives

    ell_(t,u)=int_0^s (1+Av)^sigma dv
                 >= s b^sigma/(1+sigma).                 (M6)

For A=0 equality in the integral is immediate. For A>0, multiply by
A(1+sigma) and use

    (1+As)^(1+sigma)-1
      >= As(1+As)^sigma,

which is equivalent to (1+As)^sigma>=1. Consequently

    b ell_(t,u)^(-1/sigma)<=C s^(-1/sigma).              (M7)

This bound is uniform in the possibly large random regression slope
c_u. Simply replacing ell by s before differentiating would lose this
cancellation and introduce an unnecessarily singular late-time bound.

## 3. Full spatial and physical-mark derivative bounds

Formula M4 gives, uniformly in z,

    |W_rho(s,z)|<=C m_rho(s),
    |grad_z W_rho(s,z)|
             <=C (s+rho^sigma)^(-1/sigma)m_rho(s),
    m_rho(s)=min(1,(rho/s^(1/sigma))^beta).               (M8)

At s=0 use the continuous value m=1. The gradient bound follows by
differentiating the displayed Student factor; its normalized derivative
is uniformly bounded. All fixed row rescalings are absorbed in C.

The elementary dyadic sum, with the strict eta chosen above, satisfies

    sum_(j>=0)2^(-rj)m_(2^j/kappa)(ell)
        <=C min(1,(kappa ell^(1/sigma))^(-eta)).          (M9)

To check it when kappa ell^(1/sigma)>1, split the sum where
2^j crosses this number. The lower part is bounded by its geometric
sum (with a possible logarithm at r=beta), and the upper part by its
geometric tail. Any strict eta<min(r,beta) absorbs the possible
logarithm. For kappa ell^(1/sigma)<=1 the entire sum is bounded.

Let D_(L_t) denote derivative in the physical mark direction, namely
the linear map w to d/ds at zero of P(t,e+s L_t w). From M3, M8 and M9,

    sup_e |D_(L_t) B_u(t,e)|<=C b_u(t) kappa_u,           (M10)

and, when u>t,

    sup_e |D_(L_t) B_u(t,e)|
       <=C (u-t)^(-1/sigma)
           min(1,(kappa_u ell_(t,u)^(1/sigma))^(-eta)).   (M11)

For M10, bound the j-th derivative by
C b_u(t) kappa_u 2^(-j) and sum 2^(-(r+1)j).
For M11, use (ell+rho^sigma)^(-1/sigma)<=ell^(-1/sigma)
before applying M9, then use M7. Neither estimate discards any
physical mark: the derivative controls small marks, and the bounded
value below will control every large mark.

## 4. Uniform observer moments of the natural gradient

Fix t<T, put h=T-t, and split the u integral at t+h/2. The upper limit
T-epsilon may shorten either part, which only improves every estimate.

On t<u<=t+h/2, h_u>=h/2 and

    b_u(t)<=1+c_u,
    h^(1/sigma) kappa_u^(sigma+1)b_u(t)
                        <=C h^(-1)g_u^((sigma+1)/2)(1+c_u). (M12)

M10, Minkowski and M2 therefore give every finite L^p(N) bound for
h^(1/sigma) times this part of the gradient integral.

On t+h/2<u<T, put s=u-t>=h/2. Since ell>=s, M11 gives

    h^(1/sigma) kappa_u^sigma sup|D_(L_t)B_u|
       <= C h_u^(-1) g_u^(sigma/2)
                 (h_u/h)^(eta/sigma)g_u^(-eta/2).       (M13)

Here min(1,x)<=x was used; the resulting power of g is harmless by
M2. Thus the L^p(N) norm of the late integrand is bounded by

    C_p h^(-eta/sigma)h_u^(-1+eta/sigma),

whose u integral is finite and bounded independently of h and epsilon.
Minkowski does not require independence across u. We have proved

    M_N^epsilon(t):=h^(1/sigma)
                      sup_e |D_(L_t)P_N^epsilon(t,e)|,

    sup_(t,epsilon) E_N[M_N^epsilon(t)^p]<=C_p
                                            for every finite p>=1. (M14)

The same near/late split without the derivative proves a uniform bound
for the actual supremum

    K_N^epsilon(t):=sup_e P_N^epsilon(t,e),
    sup_(t,epsilon) E_N[K_N^epsilon(t)^p]<=C_p.           (M15)

For completeness, the near part uses kappa_u^sigma<=C h^(-1)g_u^(sigma/2),
and the late part uses M9 with ell>=u-t, producing exactly the
integrable power h_u^(-1+eta/sigma). The potential is nonnegative.
All these bounds remain valid as epsilon decreases to zero wherever
the monotone potential and its derivative limit are defined. The
finite-cutoff bounds alone suffice for the following honest estimate.

## 5. The complete receiving increment and ACP's weighted moment

Combine the mean value theorem and the uniform value bound:

    |P(t,e+L_t w)-P(t,e)|
         <=min(h^(-1/sigma)M_N(t)|w|,2K_N(t)).            (M16)

Since kappa_t=h^(-1/sigma)sqrt(g_t), define

    L_N(t)=g_t^(-1/2)M_N(t)+2K_N(t).

Then for EVERY w, including all large stable receivers,

    |Delta_w P|<=L_N(t)min(kappa_t|w|,1).                (M17)

Holders inequality, M2, M14 and M15 prove

    E_N[(K_N(t)+L_N(t))^2 kappa_t^sigma]<=C/(T-t).       (M18)

This uses joint moments only, not independence between g_t and the
future potential. For a fixed gamma>=0 the same conclusions hold for
w_N=exp(-gamma P_N): its supremum is at most one, and
|Delta w_N|<=gamma|Delta P_N|. Thus its increment constant can be
gamma L_N, with the same finite structural moment bound M18.

## 6. Consequence for the actual affine-cap product

ACP37's actual field

    xi=(H+f_1-f_0)/(2H)

satisfies E int Gamma_q(xi)<=C M/H and its full actual source/action
bound E int |A_q xi|<=C M/H on the SAME actual law. Apply the exact
weighted-kernel increment from ACP, with either P_N^epsilon or
exp(-gamma P_N^epsilon):

    Delta(KP)=K' Delta P+P Delta K.

M17--M18 supply the previously additional regularity premises. For
any uniformly bounded output multiplier psi, the literal full physical
cross term therefore satisfies

    |E int_0^(T-epsilon) int dy psi_t(y)
                          Gamma_q(xi,K_(Gamma_t)P_y)dt|
       <=C ||psi||_infty sqrt((M/H)log(T/epsilon)).      (M19)

The source part is at most C||psi||_infty M/H. These statements retain
the true source/receiver product, every stable mark and the independent
observer correlation. They do not replace a posterior-weighted action
by its unweighted total. The exact Gaussian L1 translation, M17 and
kernel mass one justify that integration.

At the polynomial age floors allowed by SLC37, M19 is an R-independent
O(sqrt(log H/H)) physical error. Such an error would be sufficient in
a COMPLETE closing comparison. It has not yet been shown to be the
whole error of any corrected entropy. The original old-decision first
variation, the signed cap baseline, covariance-removal current, and
coarse/fine values of that corrected functional still need their full
identities. In particular M19 does not by itself pay Gamma_q(K,w)
with an arbitrary order-one entropy weight; its small factor comes
from the actual affine cap field xi in the displayed cross term.
