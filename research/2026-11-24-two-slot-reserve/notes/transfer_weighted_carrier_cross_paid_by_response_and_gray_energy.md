# The weighted-carrier amplitude cross has a paid full-tail bound

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **WCC38**.
Status: proved auxiliary receiving-current allocation; independent
audit requested. The remaining rough source-carrier current and its
comparison to the single covariance copy are not resolved.

## 1. Exact same-law inputs

Use WCM38,
transfer_weighted_carrier_moreau_exact_current_and_law.md,
exact blob 907571e07a7901c9c772233e6f7481659d82c686, and GEL38,
transfer_gray_slot_entropy_energy_and_partition_law.md,
exact blob 65997730d16853fb949f4a887fbfaeafab1b2467. Both complete
texts were read. The present note uses GEL's original-native entropy
lemma, not its three-slot objective or its covariance copy. WCM's
physical law remains the one optimizing WCM's own raw objective.

At a fixed positive Gaussian covariance, write

    a_i=v_i^2, a=a_0+a_1<=1, g=1-a,
    nu_i=a_i mu, P=K(a mu), m=2/p,
    0<p<=1/4, k>=1, c=(k+1)/k,
    R_i=K(a_i t_i^m mu)/P,
    B_i=K(R_i^(p-1)), J=K(R_0^p+R_1^p),
    C_i=t_i^m B_i=k t_i(1-t_i),
    t_i+(B_i/k)t_i^(m-1)=1.

Here t_i are WCM's actual canonical source values, including their
extension to phases outside color i's support. In particular
0<=t_i<=1 and 0<=J<=2. Let

    H(t)=k[1-(2-p)t+(1-p)t^2],
    Phi_i=c[(1-p)J+H(t_i)], h_i=Phi_i-1>=0.           (C1)

The exact complete gap current for one true receiving mark is

    P_Z=sum_i a_i Delta Phi_i
           +2sum_i v_i Delta v_i Delta Phi_i
           +sum_i h_i'(Delta v_i)^2.                 (C2)

All fields and arrays in this note belong to the same original
prior and covariance. No posterior measure is given a native action.

## 2. Retain the exact source-carrier receiving squares

For eps_p=p/(2-p)=1/(m-1), put

    T_i=(B_i/B_i')^eps_p,
    S_i=(1-p)Delta J+(2-p)C_i(1-T_i),
    E_i=p B_i' D_m(t_i',t_i T_i)>=0,
    D_m(x,y)=x^m-y^m-m y^(m-1)(x-y).

QSE's exact receiving decomposition on the tagged carrier gives

    sum_i a_i Delta Phi_i
       =c sum_i a_i(S_i+E_i)+E_M,
    E_M=c k sum_i a_i(Delta t_i)^2>=0.               (C3)

The other tag in each source's one-hot target has zero optimized
source value and contributes only its observed J increment. That
is why the common J in S_i is the SUM of both observed powers.
In C3 the source target is held one-hot when defining its algebraic
carrier current; the actual native current is C2 and includes the
amplitude cross. No passive physical carrier law has been inserted.

Fix any declared 0<theta<1. Only theta E_M will be allocated to
the response part of the amplitude cross. Every E_i and the other
(1-theta) E_M remain explicit.

## 3. The nonlinear response cross costs only native energy

The derivative of the scalar function in C1 is

    H'(t)=k[-(2-p)+2(1-p)t],
    |H'(t)|<=2k, 0<=t<=1.

Consequently its part of the cross in C2 obeys the pointwise bound

    |2c sum_i v_i Delta v_i Delta H(t_i)|
       <=4c k sum_i |v_i Delta v_i Delta t_i|
       <=theta E_M+(4c k/theta)sum_i(Delta v_i)^2.     (C4)

This is the elementary inequality 4|xy|<=theta x^2+4y^2/theta,
with x=v_i Delta t_i and y=Delta v_i. It uses the ACTUAL full
Moreau receiving square, not a local Hessian approximation. No
regularity or Lipschitz bound on Phi_i is assumed.

## 4. The common observed-power cross is gray-weighted

Let E_v=sum_i(Delta v_i)^2. The exact square identity gives

    2sum_i v_i Delta v_i=Delta a-E_v=-Delta g-E_v.

Thus the remaining common-J part of the cross is

    2c(1-p)sum_i v_i Delta v_i Delta J
                      =-c(1-p)(Delta g+E_v)Delta J.   (C5)

Fix 0<epsilon<=1 and use the smooth auxiliary scalar
w_epsilon=sqrt(g+epsilon). It is NOT a new objective slot.
Since Delta g=2w_epsilon Delta w_epsilon+(Delta w_epsilon)^2
and |Delta J|<=2,

    |Delta g| |Delta J|
       <=(k+2)(Delta w_epsilon)^2
                    +(g+epsilon)(Delta J)^2/k.       (C6)

Indeed Young's inequality bounds
2w_epsilon |Delta w_epsilon| |Delta J| by
k(Delta w_epsilon)^2+(g+epsilon)(Delta J)^2/k; the remaining
square contributes at most 2(Delta w_epsilon)^2. Equations C5-C6
give the lower bound

    common-J cross >=-2c(1-p)E_v
         -c(1-p)(k+2)(Delta w_epsilon)^2
         -[c(1-p)/k](g+epsilon)(Delta J)^2.           (C7)

The source weight g+epsilon in the last term is essential. A bound
with the whole mass M at this point gives a much worse age clock.

## 5. Exact allocation with the entire rough row retained

Combining C2-C4 and C7 gives the following pointwise inequality:

    P_Z + C_theta k [E_v+(Delta w_epsilon)^2]
      >=c sum_i a_i S_i+c sum_i a_i E_i
          +(1-theta)E_M+sum_i h_i'(Delta v_i)^2
          -[c(1-p)/k](g+epsilon)(Delta J)^2.          (C8)

One may take C_theta=8/theta+6, independently of p,k,epsilon
and the native classical stage. The bounds c<=2 and k>=1 suffice.

Set kappa^2=tr(L^T Gamma^(-1)L). The function J is the Gaussian
convolution of the actual bounded output field R_0^p+R_1^p in
[0,2]. The Gaussian translation variation therefore gives

    |Delta J(z,Lw)|<=C min(kappa |w|,1).              (C9)

For example the L1 variation of the translated Gaussian is at most
min(2,|Gamma^(-1/2)Lw|), while the range of J also bounds its
increment by 2. Thus C9 holds without any lower source density,
source moment, or bound on the negative-power backprojection B_i.

Let the original full actual row satisfy a_floor<=q<=b_floor.
The full radial stable integral is finite:

    int min(kappa^2|w|^2,1)nu_sigma(dw)=C_(d,sigma)kappa^sigma.

Integrating C8 against this SAME q and original mu yields

    int q P_Z dmu dnu_sigma
       +C_theta k int [sum_i Gamma_q(v_i)
                              +Gamma_q(w_epsilon)]dmu
      >=c int q sum_i a_i S_i dmu dnu_sigma
         +c int q sum_i a_i E_i dmu dnu_sigma
         +(1-theta)int q E_M dmu dnu_sigma
         +int q sum_i h_i'(Delta v_i)^2 dmu dnu_sigma
         -C b_floor kappa^sigma [G+epsilon M]/k,

    G=int g dmu.                                      (C10)

The constant depends only on d,sigma and the displayed allocation
theta, apart from the original row upper bound. Every physical
mark, including the full stable tail, is retained. The signed
rough source-carrier term c int q sum a_i S_i is LEFT EXACTLY AS
WRITTEN. In particular C10 does not replace q by its lower bound
on that signed integrand.

If part of the constant floor is subsequently assigned to BRH,
that assignment uses only the chosen part of the S_i term. The
remaining q-weighted reassignment covariance must still be kept.
The E_i, the fraction (1-theta)E_M, and the receiving native square
in C10 are unspent nonnegative terms. No such term has been used
twice to obtain the error in C10.

## 6. The same actual history pays the added energy

Suppose the original native constraints are those of WCM/GEL,
with honest entrance gray mass G0 and scalar budget
D=M int F. GEL's exact same-law estimates give

    sup_t G(t)<=G0+2D,
    int_dt int sum_i Gamma_q(v_i)dmu<=G0+2D,
    int_dt int Gamma_q(w_epsilon)dmu
                    <=log((1+epsilon)/epsilon)(G0+2D). (C11)

The total added energy debit in C10 is thus at most

    C_theta k[1+log((1+epsilon)/epsilon)](G0+2D).      (C12)

There is no gray material derivative or gray covariance copy in
this construction. Epsilon appears only in the energy comparison.
WCM's own material term already has the lower bound
-2(C_k-1)M F plus its retained positive original curvature and
chain-birth sources. These can be combined with C10 and the one
literal covariance derivative from WCM; none is silently dropped.

## 7. A nonempty vanishing-cost parameter range

This section checks the ERROR in C10, not the missing current/copy
comparison. Let beta=sigma/2 in (0,1), eta=p k, and use the declared
QPW covariance scale, so

    kappa^sigma=C (eta A_scale)^(-beta)/(T-t).

Assume its actual native band has G0+D<=C M/H and take
epsilon<=1/H. If its declared logarithmic age length obeys

    L_age=int dt/(T-t)<=C H log(eH)+C log k,

then the integrated last term in C10 is at most

    C M p^(-beta) k^(-1-beta) log(eH).                (C13)

The coefficient A_scale is fixed structurally in this calculation.
There is no claim that a changed covariance has already been paid.
For k=p^(-a), H=p^(-b), epsilon=p^c_epsilon with c_epsilon>=b,
the added costs in C12 and C13 have orders

    M p^(b-a) log(e/p),
    M p^[a(1+beta)-beta] log(e/p),                    (C14)

respectively. Both vanish when

    beta/(1+beta)<a<b.

In particular one can simultaneously choose

    beta/(1+beta)<a<1/2,
    a<b<1-beta+a beta,                               (C15)

for every fixed beta<1. The interval is nonempty because
beta/(1+beta)<1/2 and
1-beta+a beta-a=(1-beta)(1-a)>0. This verifies compatibility
with the earlier QPW conditional parameter window. It proves no
enhanced reserve and no final contradiction.

The next unresolved comparison has been narrowed: after adding only
paid original/gray entropy energy, the actual weighted-carrier
current retains its complete source-carrier S_i current, all power
receiving surplus, and a fixed fraction of its Moreau square. The
remaining task is to compare those SAME-law terms, including the
signed rough-row covariance, to WCM's single actual copy. The
amplitude/decision cross itself no longer requires an unproved
global derivative bound or an unweighted terminal-age error.
