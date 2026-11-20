# One coherent stable forecast gives the full-height contact dual

Date: 20 November 2026. Author: /root/duality_bridge.
Identifier: CSF34.
Status: exact finite-classical auxiliary-law reduction. It replaces
FHC34's age wedge by one ordinary kinetic stable semigroup forecast.
The positive dual residual is O(U^-1), with all true killing faces
paid. No favorable sign or contact-to-transport theorem is proved.

Inputs read completely: FHC34 4e89321a2d1c99c9826a5cf43dd8fa05b2bf1a82
and its independent audit f0a5dc1009c06dc1fda0e1deab75eeaa0c3a7249;
FUC34 c50776d3fe1dff006b6444cd5a4b4e6f7cd96149; GST34
fc831c5ac8fd45a437d35f9509c3c75beb07c7dd; SMD30
f785b53c6602cded9a718a571480e821da1c9ba2. The last source's
p=1 boundary term is retained here: the observer is the ordinary
sigma-stable kinetic semigroup, not its subcritical p>1 variant.

The external input used only for this constant observer is Hou--Zhang,
Heat kernel estimates for nonlocal kinetic operators, arXiv:2410.18614v2,
Theorem 1.1, checked directly on 20 November 2026:
https://arxiv.org/html/2410.18614v2 .
Its positive density and fixed-order derivative/profile estimates
give the relative derivatives below. No base-dependent heat-kernel
estimate is imported.

## 1. The semigroup and the exact transport cancellation

Let L_1 f(v)=(1/2)int delta_w^2 f(v)nu(dw), with
nu(dw)=|w|^(-d-sigma)dw. Fix 0<b<ell=lambda/2.
Let P_h be the Markov semigroup with generator

    A_b=v.grad_x+b L_1.

Writing Theta_h(x,v)=(x+hv,v), its kernel is

    P_h f(z)=int g_h(y-Theta_h z)f(y)dy,
    g_hat_h(xi)=exp[-b int_0^h psi_1(s xi_x+xi_v)ds],          (C1)

where psi_1 is the characteristic exponent of L_1.
The physical original mark w shifts its output centre by
D_h w=(hw,w).

Fix a physical horizon T and a positive terminal observation
floor epsilon. Put h(t)=T-t+epsilon, 0<=t<=T. For the ACTUAL
live passive cohorts mu_i(t), observe

    n_i(t)=P_h(t)^* mu_i(t),   n=n_0+n_1,
    pi=n_1/n,  E(t)=int n pi(1-pi),
    T_0=pi^2, T_1=(1-pi)^2,
    phi_i(t,z)=P_h(t) T_i(t,.)(z).                           (C2)

Thus phi_i is the derivative of E with respect to mu_i.
In particular 0<=phi_i<=1 and sum_i int phi_i dmu_i=E.

Suppose first the flow is conservative with actual row q(t,z,w).
For an output test f frozen at time t,

    d_t <mu_i,P_h f>
       =<mu_i,[(v.grad_x+L_q)P_h - A_b P_h]f>
       =<mu_i,L_(q-b) P_h f>.                               (C3)

Here partial_h P_h=A_b P_h at its INPUT variable. This is
the full kinetic generator identity, not a commutation of
L_1 alone with the kinetic semigroup. It is exactly why
the physical direction D_h matches the removed noise-clock
endpoint. No future physical coefficient has been conditioned on.

The homogeneous quadratic chain rule therefore gives

    d_t E(t)=sum_i int mu_i L_(q-b)phi_i.                     (C4)

At finite epsilon the complete paired integrals are legitimate.
The same flight-frame/distributional approximation used in FUC
proves C3 without a first-velocity-moment assumption. In the
height-killed application below the live source region is
compact, which also makes the transport pairing immediate.

## 2. The same relative-current estimates hold

The ordinary constant kinetic stable density is positive.
Its relative derivative bounds and polynomial shift ratios,
after the kinetic scaling, imply

    |D_v^2 phi_i(z)|<=C h^(-2/sigma)phi_i(z),
    |delta_w^2 phi_i(z)|
       <=C h^(-2/sigma)|w|^2 phi_i(z)
                      when |w|<=h^(1/sigma).                (C5)

The input derivative is h.grad_x+grad_v on g_h; both terms
have scale h^(-1/sigma). This retains the centre shear in C1.

For any even 0<=r<=C_r, the original FUC argument gives

    C_r(t):=sum_i int mu_i L_r phi_i >=-C C_r E(t)/h(t).       (C6)

The large-mark gain is nonnegative, and its negative
outgoing part is at most C_r h^-1 phi_i. No density of mu
or source-receiver symmetry is used.

Let r_i=dmu_i/dmu and c(t,z,w)=sum_i r_i delta_w^2 phi_i.
The full UNIT COMMON action

    A_0(t)=sum_i int mu_i L_1 phi_i >=0                       (C7)

is the quadratic risk gain under common output convolution
in the direction D_h. FUC's absolute paired coefficient
bound remains exact:

    (1/2)int mu int |c|nu <=A_0(t)+C E(t)/h(t).                (C8)

These are the original stable physical marks, not an
auxiliary finite jump measure.

## 3. Full-height killing and its literal source constraint

Use FHC's F_i=H_i+P>=0, where P is the common coercive
flight-frame function, zero on the two initial supports,
with bounded ORIGINAL-k source. Thus

    (T+L_k)F_i<=A_hat+epsilon_j/alpha,  k in [lambda,Lambda].

Fix M0>=max(1,c0), kill each cohort at its actual first
F_i>=M0, and retain its true crossing receiver. The live
sets are disjoint for alpha small and lie in a fixed phase
compact. This remains a common physical state-only row
with cohort-specific analysis stopping.

Choose any finite U>=Lambda+ell. Declare the single source
constraint with NO time weight:

    C_F(q)=int_0^T sum_i int mu_i L_(q-k)F_i dt <=d,
    d>0 fixed.                                              (C9)

It contains the complete literal height, including P
and all native barrier/cutoff receiving terms. On this
new law stopped Dynkin gives

    E F_I(T wedge tau_I,Z_(T wedge tau_I))
                     <=E F_initial+A_hat T+d+o_stage(1).    (C10)

Nonnegativity therefore pays the true height sink:

    P(tau_I<=T)
           <=[E F_initial+A_hat T+d+o_stage(1)]/M0.           (C11)

At a finite native stage, the enclosing box contains the
entire live compact. Its crossing is already a height
crossing, or can be retained as a separate vanishing box
debt. The full receiving field is not cut off at M0.

For the killed flow, C4 becomes

    E(T)-E(0)=J_q-D_sink,
    J_q=int_0^T C_(q-b)(t)dt,
    0<=D_sink<=P(tau_I<=T).                                  (C12)

At an atomic removal use the exact difference of the
concave risk along the removal segment. Bounded first
variations 0<=T_i<=1 give C12 without a sum of square-root
losses.

## 4. Fine and coarse observations are uniformly controlled

Every live source has H_I<M0. Its opposite cohort is
separated by the fixed native phase gap from FHK/GAP.
Applying Theta_-h to the observation in C1 leaves the
source z plus noise

    (int_0^h L_s ds-h L_h, L_h).

Its velocity tail at any fixed scale is O(h), and its
spatial tail at a fixed scale is O(h^(1+sigma)). A nearest
separated-core classifier therefore proves

    E(t)<=C_M0[h(t)+h(t)^(1+sigma)].                          (C13)

This is an average-risk bound, not a pointwise posterior
bound at every latent source. It is uniform in the
positions and masses of the live cohorts.

At t=T, C13 gives E(T)->0 as epsilon->0. It also gives

    B_epsilon:=int_0^T E(t)/h(t)dt<=B_M0,T,                  (C14)

uniformly for 0<epsilon<=epsilon_0. The unchanged initial
cohorts and the strictly positive fixed-time density give

    E(0)>=c_initial>0                                       (C15)

uniformly in that epsilon range after reducing it if
necessary. Choose M0 once so that the right side of C11
is at most c_initial/4, then epsilon small so E(T)<=c_initial/4.
These choices are independent of U. It follows that

    J_q<=-c_initial/2.                                      (C16)

No age sloping face or physical terminal face has been
dropped: the two endpoints in C12 are both retained.

## 5. The actual constrained dual has a U-independent budget

At fixed epsilon, declare J_q before constructing the law.
The GST/FHK finite penalty and positive compact map apply
to C9 and this bounded positive-age observer. Freeze the
resulting deterministic flow before the Markov realization.
As in FHC, first control marks in a finite symmetric
annulus A, put k_bar=k there and k_bar=ell outside, and
retain the source exterior contribution C_ref=C_F(k_bar).
At each fixed native stage choose the cutoffs so |C_ref|<=d/2.

On the same actual frozen flow set

    b_F(t,z,w)=sum_i r_i(t,z)delta_w^2 F_i(t,z),
    R_tau=c-tau b_F.
    
The exact constrained optimum is

    D=J_ref+inf_(tau>=0){tau(d-C_ref)
       +(1/2)int_0^T int mu int_A
          [(U-k)R_tau,+ +(k-ell)R_tau,-]nu dt},              (C17)

where J_ref=int C_(k_bar-b). Let tau minimize C17 and call
its nonnegative support integral S. The finite penalty
law has J_q>=D-eta_stage. Since k_bar>=ell, C6 gives

    J_ref >=(ell-b) int_0^T A_0 dt-C Lambda B_epsilon.       (C18)

Combining C12 and C17--18 yields

    (ell-b)int A_0 + (d/2)tau+S+E(0)
       <=E(T)+D_sink+C Lambda B_epsilon+eta_stage.           (C19)

Consequently,

    int A_0+tau+S <=C,
    (1/2)int_0^T int mu int |c|nu dt<=C,                    (C20)
    int mu int_A R_tau,+ nu dt<=2C/(U-Lambda),
    int mu int_A R_tau,- nu dt<=4C/lambda.                  (C21)

All constants are independent of U and epsilon. They
depend on the fixed height threshold, allowance and
original structural parameters. The source allowance's
real terminal-height price is already included in C11.

The exterior debt is multiplier-paid uniformly because
tau is bounded. Ordered scalar annulus/native/fine-age
passages are as in FHC; no limiting high-U process or
generic adjoint density is asserted.

## 6. The exact remaining contact question

This version has the bounded primitive phi_I itself,
rather than FHC's age integral of phi_I. On a pure live
source the residual is

    R_tau=delta_w^2[phi_I-tau F_I].                           (C22)

As U grows only its POSITIVE part vanishes on the actual
occupation/mark measure. The negative part stays bounded.
A one-centre Jensen inequality is weaker than membership
in the global affine contact set. True receiving or
binary-martingale closure, with its physical-time source
payment, is still required.

The coherent channel removes age-frame bookkeeping from
that remaining question. It does not remove the need for
hypoelliptic communication or prove the target theorem.

