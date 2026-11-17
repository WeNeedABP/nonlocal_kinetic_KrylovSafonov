# The joint current is small throughout the ordinary damping-separation profile range

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **RJF27**, version 1.
Status: complete auxiliary proof; separate audit requested.

This extends RJC27's direct-current test to the ENTIRE Student-profile
range in ORD26. The new ingredient is an explicit weighted spatial-density
upper bound for the fixed q=1 law. No statement for arbitrary adaptive
rows or a uniform zero-noise limit is claimed.

## 1. Exact same-family conclusion

Keep OAF26 v2 and ORD26 v1 exactly: d=1, `3/2<sigma<2`,

    m_g=1+sigma,  P=1+2sigma=2m_g-1,
    g(v)=c_g<v>^(-m_g), eta=g^2/int g^2,

the actual full q=1 natural law from compact initial X and independent
eta initial V, observed at time one. The positive Student width epsilon_0
is fixed. Its tail exponent now ranges over ALL of ORD's interval:

    1<beta<P-2=2sigma-1.                           (RJF1)

Use OAF's same smooth remote spatial cutoff Phi and either

    H_D=Phi(X_2/D),

or

    H_D=10 int_2^(2.1)Phi(X_s/D)ds,

with the actual harmonic field `U_D=E[H_D|F_1]`. Retain the exact
current affine regression, residual, and risk from RJC:

    A=V_1-E_y V_1, Sigma=E_y A^2,
    u_D=E_y U_D, b_D=Sigma^(-1)E_y[U_D A],
    e_D=U_D-u_D-b_D A,
    R_D=E e_D^2,
    T_D=2 int m_Y(y) E_y[e_D A^2] partial_y b_D(y)dy.

Put

    q=P-beta>2,
    p=q+1=P+1-beta>3,
    delta=q(q-2)/(q+1)>0.                          (RJF2)

Then

    2 int m_Y(y)|E_y[e_D A^2] partial_y b_D(y)|dy
                         <=C D^(-P-delta),         (RJF3)

and hence

    |T_D|/R_D <=C D^(-delta) ->0.                   (RJF4)

The risk lower bound is OAF's `R_D>=cD^(-P)`. ORD simultaneously gives
`M_D/(R_D+J_D)>=cD^2` for this SAME family and fixed profile. Thus its
complete allowed profile range does not furnish a large signed-current
counterexample: the absolute joint contraction is already o(R_D).

All constants may depend on the fixed profile and width. The field is
live U_D and the immutable label in the calibration is I=0. This remains
a one-color method test, with no nondegenerate native coarse face.

## 2. Weighted spatial density of the actual q=1 natural law

We prove an explicit lemma. For every

    m_g<p<P,

the positive weighted spatial measure at time one has a density satisfying

    E^g[<V_1>^p; X_1 in dx]/dx
                         <=C_p <x>^(-(P+1-p)).     (RJF5)

The initial spatial law can be any probability on the fixed compact set;
no initial position density is needed.

### 2.1 Exact original-to-natural domination

Start the original additive symmetric stable law with
`r(v)=g(v)/int g` and the same initial X. OAF/NML's exact product-born
ground likelihood at time one is

    [g(V_1)/a_g] exp(-int_0^1 (L_1g/g)(V_s)ds),
    a_g=(int g^2)/(int g).

The potential is bounded. Put `a=p-m_g`, so `0<a<sigma`, and
`gamma=m_g-a=2m_g-p=P+1-p>1`. Consequently

    E^g[<V_1>^p; X_1 in dx]
       <=C E_orig[<V_1>^a; X_1 in dx].             (RJF6)

No endpoint factor is discarded in this reduction: multiplication by
g(V_1) changes precisely the exponent p to a.

### 2.2 Actual additive decomposition and one-mark densities

Under the original law write the stable velocity increment as its
compensated marks |w|<=1, denoted S_s, and independent Poisson marks
|w|>1. The latter have rate `lambda_1=2/sigma`. With ages
`r_j=1-t_j in (0,1)`,

    V_1=V_0+S_1+sum_j w_j,
    X_1=X_0+V_0+I_S+sum_j r_j w_j,
    I_S=int_0^1 S_s ds.                            (RJF7)

All polynomial moments of `sup_(s<=1)|S_s|` are finite. One elementary
justification is to use exponential martingales for the bounded-jump
Levy process: its cumulant
`int_(|w|<=1)(cosh(theta w)-1)|w|^(-m_g)dw` is finite for each fixed
theta, and exponential maximal bounds give every polynomial moment.
Also `|I_S|<=sup|S_s|`.

For `0<=a<sigma`, the unnormalized spatial density of ONE large mark,
weighted by |w|^a, is computed exactly:

    J_a(x)
      =int_0^1 int_(|w|>1)|w|^(a-m_g) delta_(r w)(dx)/dx dw dr
      =1/(m_g-a) times
          1,                         |x|<=1;
          |x|^(-(m_g-a)),             |x|>1.        (RJF8)

Indeed the change w=x/r has Jacobian 1/r and the age range is
`0<r<min(1,|x|)`. Its integral is finite because `m_g-a>1`.
The unweighted density is J_0. Using unordered independent uniform
Poisson times is legitimate for the sums in RJF7; equivalently the
exact finite-count measure is `e^(-lambda_1)/n!` times the product
of n age/mark measures.

### 2.3 Convolution estimate including every number of large marks

Write `rho_gamma(x)=<x>^(-gamma)`. For gamma>1,

    rho_gamma*rho_gamma <=C_gamma rho_gamma.       (RJF9)

To verify this, split the integration into the sets where
`|z|>=|x|/2` and where `|x-z|>=|x|/2`, and integrate the remaining
integrable factor. The bounded-x range is immediate.

The initial spatially transported velocity density is r(v), while its
|V_0|^a-weighted version is bounded by C rho_gamma. Both J_0 and J_a
are also bounded by C rho_gamma. For n large marks,

    <V_0+S_1+sum_j w_j>^a
       <=C_a(n+2)^max(a-1,0)
                 [<V_0>^a+|S_1|^a+sum_j|w_j|^a].  (RJF10)

Condition on X_0 and the entire small path. Each term on the right
corresponds to a convolution of r or its weighted version with n
kernels J_0, with at most one replaced by J_a. Repeated RJF9 bounds
the resulting density by

    C^(n+1)(n+2)^(a+1)(1+|S_1|^a)
                           rho_gamma(x-X_0-I_S).

The elementary shift inequality

    rho_gamma(x-z)<=C<z>^gamma rho_gamma(x)

and the small-path moment bound make its expectation at most
`C^(n+1)(n+2)^(a+1)rho_gamma(x)`. Summing the exact Poisson series
with its factor `e^(-lambda_1)/n!` is finite. This proves an absolutely
continuous original weighted spatial measure bounded by C rho_gamma.
Combining with RJF6 proves RJF5. No large mark, repeated excursion,
or postjump receiving tail has been removed from this upper estimate.

## 3. Uniform conditional p moments on the full ORD profile range

Choose p exactly as in RJF2. Because beta>1,

    3<p=P+1-beta<P,

and since m_g<3 the weighted lemma applies. Its exponent in RJF5 is
`P+1-p=beta`. Therefore

    E^g[<V_1>^p k_epsilon0(y-X_1)]
       <=C (rho_beta*k_epsilon0)(y)
       <=C_epsilon0 k_epsilon0(y).                (RJF11)

The last inequality is the integrable polynomial convolution RJF9:
at a FIXED positive width k_epsilon0 is comparable above and below
to rho_beta. Equality of the two tail exponents is harmless because
beta>1; no borderline nonintegrable convolution is used.

As in ORD, a fixed compact-mass ball of X_1 gives

    m_Y(y)>=c_epsilon0 k_epsilon0(y).

Consequently

    sup_y E_y <V_1>^p <=C_epsilon0,p.              (RJF12)

This is stronger for the fixed q=1 law than the general path-moment
comparison requiring beta+p<P. It uses an actual spatial density
calculation and is NOT asserted for an arbitrary measurable row.
It is also not uniform as epsilon_0 decreases.

MAL supplies the fixed-width every-output covariance floor
`Sigma(y)>=kappa_epsilon0>0`. Thus every coefficient and score identity
used below is legal at this fixed width.

## 4. Both joint-current factors keep their reward dependence

Set

    a_l(y)=E_y[U_D<V_1>^l], l=1,2.

The exact fixed-width residual-score identity is

    partial_y b_D=Sigma^(-1)E_y[e_D A s_y],
    |s_y|<=C_epsilon0.

Uniform conditional second/third moments from RJF12 give the bounds
already reconstructed in RJC:

    |b_D|<=C a_1,
    |partial_y b_D|<=C a_1,
    |E_y[e_D A^2]|<=C a_2.                        (RJF13)

For clarity, the derivative expansion is
`E_y[e_D A s]=E_y[U_D A s]-u_D E_y[A s]-b_D E_y[A^2 s]`;
the pressure expansion is
`E_y[U_D A^2]-u_D Sigma-b_D E_y A^3`.
Each term is controlled using the SAME posterior moments, the same
nonnegative U_D, and the fixed covariance floor. No field derivative
in x or derivative of the physical row occurs.

Conditional Holder with the nonnegative measure U_D dP_y and RJF12
now gives

    a_1<=C u_D^(1-1/p),
    a_2<=C u_D^(1-2/p),
    a_1 a_2<=C u_D^(2-3/p).                       (RJF14)

The exponent `2-3/p` is strictly above one on the full range RJF1.
Thus the exact joint contraction has an extra small reward factor,
even where the weighted residual square M_D is large.

## 5. Actual reward tails and final rate

Let `S_t=1+sup_(s<=t)|V_s|` and T_*=2.1. A positive H_D requires
`S_T*>=cD`, because the initial X is compact and X'=V. NML's full
product-born tail `P(S_T*>L)<=CL^(-P)` gives, for every h<P,

    E[U_D S_1^h]
       =E[H_D S_1^h]
       <=C_h D^(h-P).                             (RJF15)

In particular `E U_D<=CD^(-P)`. The fixed-width Student ratio and the
same compact-mass denominator give

    u_D(y)<=C E[U_D<X_1>^beta]
           <=C D^(beta-P),                        (RJF16)

uniformly in y. This uses beta<P and the actual future conditional
expectation, not a posterior conditioned on future reward.

Let `eta=1-3/p>0`. Combining RJF13--16 yields

    2 int m_Y |E_y[e_D A^2] partial_y b_D|
       <=C int m_Y u_D^(1+eta)
       <=C (sup_y u_D)^eta E U_D
       <=C D^(-P-(P-beta)eta).

Since `(P-beta)eta=q(q-2)/(q+1)=delta`, this proves RJF3.
OAF's risk lower bound proves RJF4. The absolute integral is finite;
no sign cancellation of undefined quantities is invoked.

## 6. Exact advance and limitations

RJC27 v1 established decay on the narrower interval beta<P-3 by a
general conditional third-moment comparison. RJF removes precisely
that profile restriction for the fixed q=1 ORD family, using the explicit
one-mark spatial density and complete Poisson summation.

The unsigned ORD comparison remains valid throughout its original
range. Its full-range signed-current test is now favorable: the actual
joint current is o(R_D), even before adding the nonnegative J_D to
the comparison denominator. A large M_D alone cannot diagnose failure
of the signed physical ledger for this family.

This is still a remote live-field one-color calibration. The immutable
I=0 pressure current is identically zero. It provides neither arbitrary-
row spatial density control nor genuine native two-color communication.
The exact kinetic Holder problem is unchanged.

## Frozen sources and provenance

- OAF26 v2, `276cefb0132555929a2162d4cd1ed17e960a2e15`: actual fixed-gap family and finite-D affine-risk lower bound.
- ORD26 v1, `3e06d21687b49c4e3a911c4e287428366727c9b3`: full allowed fixed Student profile range and M_D/(R_D+J_D) separation.
- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`: exact product-born ground likelihood, bounded potential, and actual full path tails.
- MAL26 v2, `339fb2fb8f461747a991a78c011f0af2b1660066`: fixed-positive-width covariance floor.
- ARS26 v2, `1d6a1b228045c2575974a15936762c43e79e1c7d`: exact affine residual-score identity.

All complete sources were read. The weighted spatial-density proof is
derived here from the original additive process. RJC27 v1 remains
unchanged at `audit_pressure_remote_reward_joint_current_decay.md` and
has its own separate audit. This extension requires a separate audit.
