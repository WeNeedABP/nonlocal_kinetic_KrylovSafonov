# A direct logarithmic risk clock for the exponential causal observer

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **ERK32**, version 1. Status: proved full endpoint bound
and exact scalar current comparison. Native fine-face closure is open.

## 1. Exact sources and scope

Use ETO32 at `c9866016b67dfda3a48b3d67e39fb32f3cf51401`, with
full independent audit `6638bdd6c7b40d26703aa4b88d61ba2a2dcb997c`.
Its complete source and the underlying STC32 packet/commutator source
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce` were read in full.
Use the exact actual-row ZDH12 current at
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, independently audited
at `f0bdedf6d0fd5249df991880470d19b92fd414cc`.
The full BCT32 borrowing proof at
`05cbe7f86b3c8ac91f23be57d4ab0b609589c82d` was also inspected.

Fix 1<sigma<2 and take the ETO observer with m=0:

    M_h=b int_0^h exp[-|w|/(c s^(1/sigma))]
                              (D_(s-h))_*nu(dw)ds,
    b_h(w)=b exp[-|w|/(c h^(1/sigma))].                 (ERK1)

The amplitude b>0 and radial scale c>0 are fixed. Write

    S_h=c diag(h^(1+1/sigma)Id_x,h^(1/sigma)Id_v),
    K_h(z)=det(S_h)^(-1)p(S_h^(-1)z).

ETO supplies a bounded full score |grad log p|<=C and a true linear
exponential own-noise moment M_eta=int exp(eta|z|)p(z)dz<infinity
for one fixed eta>0. These are properties of the auxiliary observer,
not densities or moments of the original physical population.

## 2. The actual vertical endpoint equals a clock/shear derivative

At m=0 the positive generators in ETO11 satisfy C_h=A_h. The
convolution commutator has the exact kernel identity

    [v.grad_x,K_h*]F
       =int (v-v').grad_x K_h(z-z') F(z')dz'.

Thus, writing z=(x,v) for the kernel displacement,

    v.grad_x K_h=(C_h-B_h)K_h,
    B_h K_h=partial_h K_h-v.grad_x K_h,                (ERK2)

where B_h=L_(b_h) is the TRUE vertical birth generator. The sign
follows by integrating the convolution of v'.grad_x F by parts;
it is not a choice of observer orientation.

For xi=S_h^(-1)z and Q=d(1+2/sigma), exact differentiation gives

    h (B_h K_h)(S_h xi)/K_h(S_h xi)
      =-Q-(1+1/sigma)xi_x.grad_x log p(xi)
          -(1/sigma)xi_v.grad_v log p(xi)
          -xi_v.grad_x log p(xi).                    (ERK3)

In particular the full relative endpoint obeys

    |B_h K_h(z)| <= (C/h)(1+|S_h^(-1)z|)K_h(z).      (ERK4)

The equality is first an identity against smooth tests. ETO's score
and exponential moment make its right side L1. The left side is
also the genuine full paired Levy action: the small marks use the
L1 second derivative bound of K_h, and the outer endpoint marks
have finite exponential tail. Therefore ERK2--4 concern the actual
endpoint, including all small and large marks, not a formal ratio.

The restriction m=0 matters. At m>0 the identity contains the extra
(m/h)L_(M_h)K_h term. No bound for its relative amplitude generator
is silently assigned to it here.

## 3. True optimized risk pays the noise-weighted endpoint

Let nu_0,nu_1 be arbitrary finite nonnegative source measures on
phase space, with total mass S=nu_0(whole)+nu_1(whole)<infinity.
Set P_i=K_h*nu_i, P=P_0+P_1, and use the TRUE Brier decision

    u=P_1/P, beta_0=u^2, beta_1=(1-u)^2,
    E=int P_0 P_1/P =sum_i int nu_i(dz) K_h(y-z)beta_i(y)dy.
                                                               (ERK5)

Then 0<=E<=S/4. Define the joint source/output/color measure

    Lambda(di,dz,dy)=nu_i(dz)K_h(y-z)dy,
    W=beta_i(y)Lambda.

Lambda has mass S, W has mass E, 0<=W<=Lambda, and the normalized
noise under Lambda has exactly the observer law p. Consequently

    int exp(eta|S_h^(-1)(y-z)|)dLambda=M_eta S.

For E>0, Jensen (or the elementary entropy variational inequality)
gives the exact weighted first-moment estimate

    int |S_h^(-1)(y-z)|dW
                  <=(E/eta) log(M_eta S/E).            (ERK6)

For a direct Jensen proof, use W/E as probability and write eta|xi|
as log(exp(eta|xi|)/beta)+log beta. The first expectation is at
most log(M_eta S/E); the second is nonpositive. Zero beta points
carry no W mass. If E=0 both sides are zero by continuity and
domination. No lower density of the source prior is used.

The actual endpoint decision term is

    E_b=sum_i int nu_i(dz) L_(b_h)^z A_i(z),
    A_i(z)=int K_h(y-z)beta_i(y)dy.

The even generator permits moving its full kernel action inside
the convolution, and the L1 bounds above justify the interchange.
Combining ERK4--6 proves

    |E_b| <=(C/h) E[1+log(M_eta S/E)].                 (ERK7)

For the unpadded optimized Brier functional the endpoint is also
nonnegative by the usual concavity/Markov-noise argument, but the
absolute bound is sufficient and does not need that fact.

This estimate uses ONE actual receiver and the SAME decision for all
outputs. It is not a per-output minimization of a receiving feature,
and it does not borrow any native convex capacity.

## 4. Native mass normalization and explicit padding qualification

For ZDH's actual real source measures nu_i=g_i mu, mu is a probability
population (or its live subpopulation), and

    S<=1+exp(-theta s_alpha/alpha)<=2.

Thus ERK7 has one fixed structural mass bound, independent of theta
and the native index. The source law is still the original fixed
ODP/ZDH law; no new physical coefficient is constructed here.

If the optimizer includes external output padding, use that ACTUAL
beta_i in W. Its real mass E_real=sum beta_i P_i^real is at most
the total padded risk E_total. ERK6--7 first bound only the REAL
source endpoint, with E_real and the real source mass S_real.
For any fixed upper bound S_* on the total real/padded mass, the
function x[1+log(C S_*/x)] is increasing on the relevant risk range
after choosing C large enough. The negative endpoint bound therefore
also holds with E_total and S_*. Separate padding/reference endpoint
and source terms remain in their declared current ledger, unless
the padding itself is represented by actual positive source measures
convolved with the same K_h. They are not erased by that monotonicity
replacement.

## 5. Exact current and propagated lower floor

On every positive-age strip where the declared exit/padding debts
have been retained or removed in the justified original order, ZDH12,
ETO's full physical log clock, ERK7 and Res_q>=0 give, for a fixed
mass upper bound S_* and a sufficiently large fixed K_*>S_*,

    (partial_t-partial_h)E
       >=-c_src E-(Gamma/h) E log(K_*/E)
                                      -actual exit/padding debts. (ERK8)

The constants Gamma and K_* depend only on the fixed observer and
physical row bounds; c_src is the actual physical source clock,
tending to A theta in ZDH's ordered limit. No epsilon-capacity term
has been added, discarded or counted twice. The clock is nonlinear
in the TRUE risk; it is not a constant C(eps) from BCT.

For clarity, suppose on a debt-free diagonal h=H-t the nonnegative
risk satisfies this inequality in its integrated/comparison sense,
with E(0)>0 and constant c_src>=0. Set L(t)=log(K_*/E(t)). Until
any first zero, ERK8 gives

    L'(t)<=c_src+(Gamma/(H-t))L(t).

Multiplying by h^Gamma and integrating proves the explicit floor

    E(t)>=K_* exp[-(H/h)^Gamma L(0)
       -(c_src/(Gamma+1))
                   (H^(Gamma+1)/h^Gamma-h)], h=H-t>0. (ERK9)

Standard positive regularization yields the same comparison for
the integrated inequality and excludes a first zero at any positive
age. Every finite-stage exit/padding debit must be paid before using
this debt-free formula; the inequality alone does not remove one.

The physical source clock enters ADDITIVELY in the equation for
log(K_*/E), as ERK9 displays. It is not omitted. No claim that its
coefficient can be taken zero is made.

## 6. What this does and does not resolve

ERK7 supplies a critical E log(1/E)/h endpoint control for the actual
exponential causal observer at sigma>1, bypassing BCT's generic
epsilon-borrowing upper bound in this m=0 setting. It uses the
exact age/transport identity and the real optimized output integral.

The explicit propagated lower floor is of order exp(-C h^(-Gamma)),
not a polynomial in h. A native fine estimate consisting only of
an arbitrarily fixed power of h is therefore insufficient to
contradict ERK9. A faster fine-face schedule must be compared with
the ACTUAL value and dependencies of Gamma and c_src. No favorable
bound on Gamma relative to the kinetic spatial exponent
1+1/sigma is proved here. A separate coefficient lower calibration
or a sharper retained-native-reserve estimate remains material.

Thus this is a new rigorous current estimate and a concrete scalar
comparison, not a completed native contradiction. The unrestricted
problem, and all orders sigma<=1 for this exponential full log clock,
remain outside the claimed conclusion.
