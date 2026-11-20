# The exact two-carrier colour balance and a zero-source mismatch test

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **TCM34**.
Status: exact smooth-observation entropy identity and a functional
obstruction to cancelling the mass/potential mismatch by the native
velocity source alone. This is not a target counterexample and does
not obstruct a payment using physical transport or a retained common
Gaussian action.

Sources read fully: SFG34 **b715ed6c7c674e64fbdeef3a071d94cff10c7f6d**,
RGC34 **a47ba4fd2251f5514fc4b9310dd16af008b35851**, VCC
**73692896ea51051c34296cea82fb197c2dc4f5b7**, and the prior
relative-Fisher carrier obstruction **669138f08cfec423d9d9f3421389d2abe2863165**.
The primary local Aleksandrov paper, arXiv:2610.13921v1, Section 7,
was reopened for the exact Gaussian transport commutator. The
identities here are directly derived below; no local theorem is
applied to the nonlocal equation.

## T1. The same physical populations and their two observed carriers

Let mu_0,mu_1 be two actual passive populations with total mu, satisfying
the same original kinetic jump equation, with any retained source or
true removal terms. Write F_i for their SFG finite matrix fluxes and
rho_i=J_R*_v mu_i for the corresponding finite scalar potentials.
Thus before any additional phase observation,

    T mu_i=(1/2)div_v div_v F_i+tail_i+source_i,
    c rho_i I<=F_i<=C rho_i I,
    T=partial_t+v.grad_x.                          (T1)

The tail is the genuine positive finite-rate physical channel from
SFG, not an omitted error. Let S be a common fixed positive Gaussian
phase convolution, with actual covariance Sigma and no time smoothing.
Set

    a_i=S mu_i,       a=a_0+a_1,
    m_i=S rho_i,      m=m_0+m_1,
    B_i=S F_i,        B=B_0+B_1,
    pi=a_1/a,        theta=m_1/m.                  (T2)

The letters a and m deliberately denote DIFFERENT carriers. The
scalar-potential convolution commutes with S in phase, so
m_i=J_R*_v a_i. These formulas can first be used at positive floors
and with finite cutoffs; all statements below concern their exact
finite smooth versions.

Define the potential-based matrix covariance and the full physical
colour covariance by

    R_pot=B_1-theta B,
    R_phys=B_1-pi B
                 =R_pot+(theta-pi)B.              (T3)

The second term is the mass/potential colour mismatch. It is not a
derivative of a source row and is present even for a constant row.

## T2. Exact quadratic colour entropy identity

For a fixed observation let

    M(t)=int a pi(1-pi) dx dv.

Ignoring only notation for explicitly retained source/face terms,
the physical finite matrix contribution to its derivative is

    (dM/dt)_matrix
       =int B:(grad_v pi tensor grad_v pi)
                              -int R_phys:D_v^2 pi.           (T4)

To verify T4, the tag-one mass is fixed, so differentiate
M=int a_1-int a_1^2/a. The two first variations of the second term
give the standard perspective identity. Alternatively use

    2B_1:D_v^2 pi-B:D_v^2(pi^2)
       =2R_phys:D_v^2 pi-2B:(grad_v pi tensor grad_v pi)

and the one-half in T1. Inserting T3 keeps the exact two-carrier form

    (dM/dt)_matrix
       =int B:(grad_v pi tensor grad_v pi)
           -int R_pot:D_v^2 pi
           -int (theta-pi) B:D_v^2 pi.            (T5)

If the physical and potential colour ratios really coincide, the
last term vanishes. This statement needs equality of the RATIOS,
not equality of the uncoloured masses. For example, if before a
smooth observation both physical and flux populations have a common
smooth ratio r, then the usual Euler identity for a degree-one colour
entropy cancels all derivatives of the common matrix coefficient.
It does not follow that the two ratios still coincide AFTER a phase
observation.

For completeness the fixed Gaussian transport commutator is explicit.
Let Sigma_vx and Sigma_vv be its velocity/spatial and velocity blocks.
The horizontal observation current is

    H_i=S[(v-v_source)mu_i]
                    =-Sigma_vx grad_x a_i-Sigma_vv grad_v a_i.

Consequently

    T a_i=(1/2)div_v div_v B_i+S(tail_i+source_i)
                                                 +div_x H_i, (T6)

and its quadratic entropy contribution is

    (dM/dt)_horizontal
      =-2int a[grad_x pi.Sigma_vx grad_x pi
                          +grad_x pi.Sigma_vv grad_v pi].    (T7)

Appropriate negative Sigma_vx is the source of the favorable spatial
term in the local hypocoercive Gaussian construction. In T5--7 the
velocity matrix is carried by m and the horizontal term by a. Neither
this distinction nor the term (theta-pi)B has been erased.

## T3. Why the receiving gradient estimate does not itself remove T5

Before phase smoothing, for a classical receiving colour g, SFG gives

    E_g=F_(g mu)-gF_mu,
    C_g=int D_v N_(k_z,R)(v-v_z)[g(v_z)-g(v)]mu(dz),
    D_v E_g=C_g-F_mu D_v g.                        (T8)

Both E_g and C_g are paid in their stated weighted norms by the
original velocity source. But C_g is NOT D_v E_g. Integrating E_g
against a Hessian introduces the second term in T8; it may cancel a
principal gradient term. Treating C_g as the full derivative of the
defect would create a false extra coercivity.

Likewise, the source-paid relation rho_(g mu) approximately equals
g rho_mu is a receiving statement before S. It does not by itself
compare S(g mu)/S mu with S(g rho_mu)/S rho_mu. The next example
shows this failure even when both receiving defects vanish exactly.

## T4. An explicit zero-defect two-carrier diagnostic

Work in one spatial and one velocity dimension. Choose an original
constant isotropic row k, so the exact SFG matrix is a constant
multiple of its universal scalar J_R. Fix A,V>0 and take the incoming
physical probability

    mu=(1/2)delta_(-A,-V)+(1/2)delta_(A,V).          (T9)

Let q(x) be a smooth function with values in [epsilon,1-epsilon],
0<epsilon<1/2, equal to epsilon near -A and 1-epsilon near A.
Use the common physical colour functions

    g_1(x,v)=q(x),        g_0(x,v)=1-q(x),
    mu_i=g_i mu.                                   (T10)

They are independent of velocity. Their original velocity carre
sources are identically zero, for every source row and every mark.
All SFG zeroth and receiving-gradient colour commutators are also
identically zero at each x. In fact
F_i=g_i(x)F and rho_i=g_i(x)rho exactly. If inverse-power fields are
desired at this finite stage, take U_i=g_i^(-1/p); their velocity
Bregman sources vanish as well. These fields are bounded and smooth,
but no native sharp-family premise is claimed.

Choose S as a product of positive spatial and velocity Gaussians;
write its velocity variance as h>0. At observed x=0 the two spatial
weights are equal. Let

    s_+(v)=gamma_h(v-V),    s_-(v)=gamma_h(v+V),
    t_+(v)=(Psi_R*gamma_h)(v-V),
    t_-(v)=(Psi_R*gamma_h)(v+V),
    Psi_R=J_R/Z_R.

The observed colour ratios are exactly

    pi(0,v)=epsilon+(1-2epsilon)s_+(v)/(s_+(v)+s_-(v)),
    theta(0,v)=epsilon+(1-2epsilon)t_+(v)/(t_+(v)+t_-(v)). (T11)

As v tends to positive infinity, the Gaussian likelihood ratio
s_+/s_- tends to infinity. By SFG's polynomial-tail profile, the
convolution Psi_R*gamma_h has the same regularly varying tail as
Psi_R, so t_+/t_- tends to one. Hence

    pi(0,v)->1-epsilon,       theta(0,v)->1/2.      (T12)

The tail assertion follows directly by splitting the Gaussian
convolution into |w|<=v/2 and its Gaussian complement, using the
two-sided polynomial profile and its asymptotic Gaussian-mixture
scaling; the fixed shifts +/-V do not change the leading tail.
Alternatively any fixed nondegenerate Gaussian potential observation
already gives different logistic slopes and yields the same strict
nonidentity, without using a polynomial tail.

Continuity extends the strict mismatch to an open phase set. Both a
and m are positive there. Thus, for some compact phase set K,

    int_K a|theta-pi|^2>0,
    int_K m|theta-pi|^2>0,                         (T13)

while EVERY original velocity source and BOTH SFG receiving defects
are zero. In particular no arbitrary-prior estimate bounding either
norm in T13 solely by those source/defect norms can hold.

This is the same information mechanism as the bounded-parent
diagnostic BPR34, but here the incoming law has not been reweighted:
the two explicit carriers of the finite-flux equation themselves
have different observed colour posteriors. The example does not
claim that the full signed term in T5 is adverse or that a retained
common-Gaussian action is zero. With a constant row the actual
common jump semigroup has favorable data processing; that genuine
action could pay the mismatch. The example only excludes its
deletion or a source-only arbitrary-prior replacement.

## T5. Precise remaining route

The finite-flux regularisation now gives a rigorously smooth receiving
matrix and two source-paid relative defects. A complete kinetic
argument must additionally control T5's SAME observed mass/potential
colour mismatch, together with T7's horizontal term and the positive
finite physical tail. Possible payments may use the actual physical
time evolution, a relative entropy between the two carriers with its
correct ratio weights, or the retained common physical Gaussian
action. The receiving source alone cannot supply that payment for
arbitrary incoming laws, even when the original row is constant.
