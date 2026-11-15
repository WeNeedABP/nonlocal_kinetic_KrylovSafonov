# The native entropy cost controls complete relative harmonic jump ratios

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **NHC**, version 2.
Status: proved coercivity refinement of NRE; independent audit requested.
The spatial/posterior refit in NPP19 remains open.

The positive joint Bregman form of NRE controls a stronger relative
jump cost of the sheared harmonic field. The only extra debit is the
actual entropy dissipation of F, paid by its same native loss K.
There is a logarithm-squared fidelity cost, but no inverse eta loss.
Version 2 uses the common regularizer floor at both entropy endpoints;
/root observed that this cancels the unnecessary h_bin(eta) mass debit.
Version 1 is preserved in ../versions/ at blob
f7355267bd9eeb8ae2f4957d0fdec7a400ece156.

## 1. A scalar entropy inequality with an explicit logarithmic dependence

Write

    d(a|b)=a log(a/b)-a+b,       a,b>0,
    psi(t)=exp(t)-1-t.

For every epsilon_0>0 there is C_(epsilon_0) such that, for L>=0
and |t|<=L,

    |a-b| |t|
       <=epsilon_0 b psi(t)
            +C_(epsilon_0)(1+L)d(a|b).              (NHC1)

Proof. Divide by b and set x=a/b. If x is outside [1/2,2], the
elementary convex entropy bound

    x log x-x+1 >= (1/4)|x-1|

gives the claim with 4L times that entropy. On x in [1/2,2],

    x log x-x+1 >=(x-1)^2/4.

Also, for every real t,

    psi(t)>=t^2/[2(1+|t|)].

For t>=0 use exp(t)>=1+t+t^2/2. For t=-u<=0,
1-exp(-v)>=v/(1+v), hence
psi(-u)=int_0^u[1-exp(-v)]dv>=u^2/[2(1+u)].
Young's inequality now gives

    |x-1||t|
      <=epsilon_0 t^2/[2(1+L)]
                    +(1+L)(x-1)^2/(2epsilon_0)
      <=epsilon_0 psi(t)
                  +[2(1+L)/epsilon_0](x log x-x+1).

Thus C_(epsilon_0)=max(4,2/epsilon_0) suffices. The bound is uniform
even as a/b tends to zero or infinity.

## 2. Exact jump decomposition of the joint Bernoulli divergence

Use NRE's fields

    p=(f,1-f),       q=(h,1-h),
    f=eta+(1-2eta)F,   h=eta+(1-2eta)H_e,
    0<eta<=1/4.

Primes denote the SAME physical receiving state (x,v+w), and put

    R_i=q_i'/q_i,
    L_eta=log((1-eta)/eta).

Then |log R_i|<=L_eta. The complete joint Bregman remainder in NRE11
has the exact alternate decomposition

    B_D((p',q')|(p,q))
       =D_Bern(p'||p)
         +sum_i p_i [R_i-1-log R_i]
                         -sum_i(p_i'-p_i)log R_i.    (NHC2)

Here D_Bern(p'||p)=sum_i d(p_i'|p_i). Expansion proves NHC2:
the two linear mass terms vanish because both probability vectors
have total mass one. This identity retains the sender weights p_i,
the receiving harmonic ratios R_i, and both Bernoulli components.

Apply NHC1 to a=p_i', b=p_i, t=log R_i, and sum. For any
0<epsilon_0<1,

    B_D >=(1-epsilon_0) sum_i p_i Psi(R_i)
                -C_(epsilon_0)(1+L_eta)D_Bern(p'||p),
    Psi(R)=R-1-log R>=0.                             (NHC3)

This is a full-jump pointwise inequality. In particular it does not
replace a logarithmic ratio by a first-order Taylor term or delete
large marks. The harmless positive D_Bern(p'||p) in NHC2 was dropped
when writing the final upper debit.

A simpler uniform but weaker consequence also follows directly from
NRE11 and the scalar Hellinger lower bound for d(a|b):

    sum_i p_i [sqrt(R_i)-1]^2
       <=2 B_D+2 D_Bern(p'||p).                     (NHC4)

Indeed insert sqrt(p_i') between sqrt(p_i) and
sqrt(p_i R_i), then use the square triangle inequality. NHC3 gives
the full relative-entropy ratio cost, at the displayed logarithmic
extra payment.

## 3. The extra F entropy is actually native and linearly paid

Under the ORIGINAL natural q^g continuation, F has QSD2's full
decomposition dF=dM-dK. Let

    phi_eta(F)=f log f+(1-f)log(1-f).

This convex function is at most -h_bin(eta) and has
|phi_eta'(F)|<=L_eta. Its full jump Bregman remainder is precisely
D_Bern(p'||p). The continuous loss K contributes
-phi_eta'(F)dK, without any physical-time density assumption.

From a source state (s,z) with bit I,

    E_Q int_s^T int Q(r,Z_r,w)D_Bern(p'||p)nu(dw)dr
       =E_Q phi_eta(F_T)-phi_eta(F_s)
                             +E_Q int_s^T phi_eta'(F)dK
       <=2L_eta H_I(s,z).                          (NHC5)

For the last line, phi_eta(F_T)<=-h_bin(eta),
phi_eta(F_s)>=-h_bin(eta)-L_eta|F_s-I|, and QSD3 pays E K by H_I.
Also |F_s-I|<=H_I(s,z). This is an actual conditional estimate from
every original source, not a bound on arbitrary changed measures.

Let d=q_e g_e(v+w)/g_e(v) be NRE/NPP's positive sheared row, evaluated
on the actual q^(g_e) continuation with source rho_e B_i. For the
fixed bounded auxiliary shear,

    d/Q <= (Lambda/lambda) rho_e(v+w)/rho_e(v)<=C_R.

The source-weighted path likelihood NRE3 is bounded as well.
Therefore NHC5 transfers to that precise row and occupation:

    E_F,eta :=
      sum_i int rho_e(v)B_i pi(e)de dT/|J|
         E_e int_s^T int d(r,Z_r,w)D_Bern(p'||p)nu(dw)dr

       <=C_R L_eta d_src.                           (NHC6)

Every mark, source, ground ratio and physical continuation is kept.
The estimate is linear in d_src; no square-root loss is needed for
this nonnegative entropy quantity.

## 4. The stronger positive cost and its admissible native order

Define the actual full relative harmonic cost

    J_H,eta :=
      sum_i int rho_e(v)B_i pi(e)de dT/|J|
         E_e int_s^T int d(r,Z_r,w)
                    sum_l p_l Psi(q_l'/q_l)nu(dw)dr >=0.        (NHC7)

The outer i is the immutable source label; the inner l ranges over
the two common Bernoulli field components. The sender p_l is a common
function of F, so the integrand is still tag independent.

Multiplying NHC3 by the positive d row and integrating with the
EXACT NRE occupation yields

    S_eta >=(1-epsilon_0)J_H,eta
       -C_(R,epsilon_0)(1+L_eta)L_eta d_src.          (NHC8)

Thus NRE20 also implies

    c_ent c_src+(1-epsilon_0)J_H,eta
       <=-Z_eta
         +C_R L_eta[d_src+sqrt(M_src d_src)]
         +C_(R,epsilon_0)(1+L_eta)L_eta d_src.        (NHC9)

Choose eta=exp(-alpha^(-p)), 0<p<1/2, and keep each positive eta
fixed before removing the classical errors. If d_src=C alpha+o_j(1),
all displayed debits tend to zero: L_eta sqrt(alpha)->0,
and L_eta^2 alpha->0. There is no separate regularizer-mass debit.
The same holds over NPP's fixed finite logarithmic interval at each
alpha. No inverse eta factor appears in the native budget.

This supplies a real additional resource against the remaining
current. It does not by itself estimate Z_eta or the posterior
receiving refit. NHC7 controls ratios of the ACTUAL H_e at physical
velocity marks on the NRE occupation. Replacing them by output
posterior ratios uses different receiving conditional priors, exactly
as exposed in NPP16. No Jensen passage across that refit is made.

## Exact sources

- NRE v1, spatial_native_relative_entropy_sector_with_logarithmic_fidelity_cost.md,
  8d185f432e44d26ada0ae25adb15f09420c35fca;
  root audit 28c9ce1908c6c93b5990b3c16ff3c1ca325e63fc.
- QSD v1, b2a3a73f191efa766fc21411a36ad74e2e478f8c;
  root audit 0b62b8ea3c2f2ae01c5835f5b5494e276e2f3976.
- NPP v1, spatial_native_posterior_entropy_source_floor_and_paired_refit.md,
  7e18164e52b2ae92a06a9efd957d61b02a9c0297;
  root audit d7034d0933d3595af38e0caac4be0c2387bab11e.

The scalar estimate and full relative-cost coercivity were derived
here. The sharper endpoint cancellation in the native entropy budget
was proposed by /root and checked directly against QSD3 above.
The unrestricted target and NPP19
remain unresolved. Fixed window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
