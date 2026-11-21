# PKH36 — Actual pair-kernel current with its exact normalization

21 November 2026. Author: `/root/contact_current`.
**Auxiliary pair-current theorem; independent audit requested.**
This is the current counterpart of PMR36. It is a linear observable on
one actual independent pair law, not a Hellinger overlap of convolutions.
Its normalized kernel weight has a useful pointwise entropy budget and
bounded exit secants. The actual relative-velocity rate loss and the
native observation-noise cap remain; no target resolution is claimed.

## 1. The exact pair law and the receiving source interface

Use precisely PMR36's independent product of two conservative actual
native HSP laws on [a,T]. Write

    Z=(D,W)=(X_0-X_1,V_0-V_1),
    D'=W,        S=H_0+H_1,
    k_rel(w)=k_0(w)+k_1(-w),
    k_rel(w)=k_rel(-w),        2lambda<=k_rel<=2Lambda.   (K1)

Let mu be the actual product path/history measure, of finite mass M>0.
Which parent jumped and its complete actual post-height are retained in
the relative receiving kernel. Only after retaining those marks may the
two physical rows be added as in K1. The construction is not a new
Markov coupling and does not alter either marginal future.

Let U=S+eta P be one actual terminal-potential completion on this same
product law, with

    U>=S,       U_T=S_T,
    dU<=(2A-eta B_t)dt+dM_t,       B_t>=0.              (K2)

The real decreasing compensator, all vertical variation, and all actual
post-potential values are included. The source decomposition is used on
integrable initial components or in its justified bounded-coordinate
form. The pair potential must be fixed for the entire terminal interval;
separate slab completions require their real reset faces.

For PMR's logarithmic sender the proved positive source is

    B_t=j_t/(1+S_-)
       [S_-+int rho_t(u)E(Y_0+Y_1|pair past,u)du],
    j_t=c[h^(1/sigma)+|W_-|]^(-sigma),       h=T-t.      (K3)

The receiving Y_i are the original respective parent heights, not U's
post-height. The companion baseline S comes from the unchanged parent
in each of the two actual receiving events. Its proof must not be
replaced by a statement about an arbitrary scalar pair-height process.

On the declared legal common-velocity native receiving carrier,

    B_t>=j_t [S_-+L_native(t,X_0,X_1)]/(1+S_-).         (K4)

In particular B_t>=j_t when L_native>=1. For PMR's separately proved
power sender, the corresponding bound is
B_t>=a_0 j_t(1+S_-)^a_0 on that region, 0<a_0<1.
Those are different actual potentials; one does not exchange their
sources after constructing U.

## 2. A pointwise hard-cap density tail

Let K_h be the same fixed-amplitude positive hard-cap CBF32 density for
the relative phase. Its ordinary kinetic scaling is

    K_h(D,W)=h^(-q_kin) p(Z_h),
    Z_h=(h^(-1-1/sigma)D,h^(-1/sigma)W),
    q_kin=d(1+2/sigma).                                (K5)

Besides the HLS/HHD logarithmic score estimates, one has the pointwise
upper density bound

    0<p(z)<=C exp[-c |z|log(2+|z|)].                    (K6)

Here is a direct check, since a probability tail alone is insufficient
for the later pointwise entropy argument. The fixed normalized Lévy
measure has bounded jumps and finite second moment. Its exponential
cumulant is at most C|theta|^2 exp(C|theta|). A logarithmic tilt gives
the usual Chernoff tail
P(|Z|>R)<=C exp[-c R log(2+R)], also at half intensity.

The half-intensity law has a bounded density. Indeed restrict the CBF
birth parameter to r in [1/4,3/4] and marks to a fixed small ball. The
truncated stable exponent is bounded below by

    c int_(1/4)^(3/4) |eta+(r-1)xi|^sigma dr-C
       >=c'|(xi,eta)|^sigma-C'.

The last integral is an equivalent homogeneous norm on finite-dimensional
phase frequency space. The resulting Fourier transform is integrable,
which bounds the half-intensity density p_(1/2). Now p=p_(1/2)*p_(1/2).
For every z either |u|>=|z|/2 or |z-u|>=|z|/2. Splitting that convolution
and using ||p_(1/2)||_infinity proves K6 from the half-intensity tail.
No density of the ACTUAL physical pair law is used in this calculation.

Fix C_*>0 large enough that p/C_*<=1 and that K6 implies

    F(z):=1+|z|log(2+|z|)
         <=C[1+log(C_*/p(z))].                         (K7)

All constants retain the actual fixed CBF amplitude and cap.

## 3. The normalized pair risk and its entropy budget

For any 0<g<=1 set

    F_pair(t)=int g(U_t)K_h(Z_t)dmu,
    D_pair(t)=h^(q_kin)F_pair(t)/C_*
             =int omega_h dmu,
    omega_h=g(U_t)p(Z_h)/C_* in (0,1],
    dPi_h=omega_h dmu/D_pair,
    L=1+log(M/D_pair)>=1.                              (K8)

The symbol omega_h here is a scalar weight, not a new path or law.
Pi_h is an algebraic normalized carrier and is never differentiated as
though it obeyed the original physical generator. Positivity of p and
finite actual U give D_pair>0 for every positive age.

Concavity of x log(1/x) gives the exact elementary bound

    E_(Pi_h)[-log omega_h]<=log(M/D_pair).               (K9)

More explicitly, relative to the normalized raw pair law mu/M,

    KL(Pi_h||mu/M)+E_(Pi_h)[-log omega_h]
                              =log(M/D_pair).           (K10)

Both summands are finite and nonnegative. Finiteness follows directly
from omega_h<=1 and M<infinity; x log(1/x) is bounded on [0,1].
The entropy here includes BOTH the real height and the pointwise kernel:

    -log omega_h=-log g(U)+log(C_*/p(Z_h)).              (K11)

Thus K7 and K9 imply

    E_(Pi_h) F(Z_h)<=C L,
    E_(Pi_h)[1+log(2+|Z_h|)]^j
                  <=C_j[1+log(1+L)]^j,  j>0.          (K12)

For the second estimate use the global concave majorant of a power of
the logarithm, after observing that log(2+|z|)<=C log(2+F(z)).
No independent observation noise or actual physical density has been
inserted. This is the pointwise replacement for BHC's two bridge laws.

## 4. The exact physical diagonal and its normalization term

The CBF identity in relative coordinates is

    partial_h K_h(D,W)-W.grad_D K_h(D,W)=B_hK_h(D,W),   (K13)

where B_h is the vertical boundary generator, with measure b(h,w)nu(dw).
Consequently physical transport plus the diagonal h=T-t leaves exactly
-B_hK_h. There is no output transport integration or hidden shear term.

At an actual relative physical jump w, write U' for its true post-height
and K'=K_h(Z+(0,w)), K=K_h(Z). The full receiving remainder is

    C(U,Z;w,U')=g(U')K'-g(U)K-g'(U)K(U'-U).            (K14)

It retains the original row K1 and its joint receiving mark. The complete
finite-localization product formula, followed by the K2 source upper
bound, gives the lower measure inequality

    dF_pair >=[-2A int b_g(U)g(U)K dmu
                  +eta int b_g(U)g(U)K B_t dmu
                  +C_phys-int g(U)B_hK_h(Z)dmu]dt
                      +dV+true signed faces,            (K15)

where b_g=-g'/g, C_phys is the full K14 integral, and dV contains all
genuine favorable decreasing-compensator and vertical convexity terms.
The pre-compensator drift and the compensator are not counted twice.
The observable is linear in the path law; at a purely vertical positive
source atom its exact expectation increment is used, with no nonlinear
Hellinger first-variation convention needed.

Multiplying by h^q_kin/C_* yields the essential extra term

    dD_pair >=[-(q_kin/h)D_pair
                 -2A D_pair E_(Pi_h)b_g(U)
                 +eta D_pair E_(Pi_h)[b_g(U)B_t]
                 +C_phys,norm-C_copy,norm]dt
                       +dV_norm+true normalized faces,
    C_copy,norm=D_pair E_(Pi_h)[B_hK_h/K_h].            (K16)

The normalization drift is NEGATIVE because dh/dt=-1. It cannot be
omitted by treating p(Z_h) as a fixed physical test. The copy term has
no general sign on one pair and is not a Hellinger carré du champ.

## 5. DHC gives a complete scalar negative budget on this carrier

Take exactly the DHC36 weight

    g(U)=T(1+epsilon U)/T(1),
    T(u)=int_u^infinity exp[-exp(r)]dr,
    Q=exp(1+epsilon U),       b_g=epsilon kappa(Q).

As in DHC,

    Q<=C[1-log g(U)],        b_g<=C epsilon[1-log g(U)]. (K17)

K9--K12 therefore give, for 0<a<=1,

    E_(Pi_h)Q^a<=C_a L^a,
    E_(Pi_h)b_g<=C epsilon L.                          (K18)

For every true receiver,

    C(U,Z;w,U')>=g(U)K f_U(log(K'/K)),                 (K19)

with the nonnegative actual excess retained. HHD's lower log-kernel
remainder and logarithmic vertical score apply at the actual Z_h.
For max(1,sigma)<r<2 the full original even-row DHC estimate, followed
by K12/K18 and the same explicit Holder exponents as BHC, gives

    C_phys,norm>=-(C/h)D_pair L^theta+R_norm,
    theta=1-sigma/(2r)<1,       R_norm>=0.             (K20)

All true receiving tails and both original parent marks remain. There
is no subtracted non-even channel inside this original-row estimate.
Also, kinetic scaling and the HLS score bound give

    |B_hK_h|/K_h<=C F(Z_h)/h,
    |C_copy,norm|<=C D_pair L/h.                       (K21)

Combining these identities yields

    dD_pair >=[-q_kin D_pair/h-C epsilon A D_pair L
                    -(C/h)D_pair L^theta-C_copy,norm]dt
                 +eta D_pair E_(Pi_h)[b_g(U)B_t]dt
                 +R_norm dt+dV_norm+true faces.         (K22)

All constants in K20/K21 are independent of epsilon. As for BHC,
the finite localized identity and explicit integrable negative majorants
justify the lower measure passage on a positive-age band; favorable
terms pass by Fatou. No uniform integrability of original heights is
assumed to obtain these negative budgets.

## 6. The PMR positive source has no two-colour tangent imbalance

Put z_v=W/h^(1/sigma). From the literal K3/K4 rate,

    eta D_pair E_(Pi_h)[b_g(U)B_t]
      >=(c eta/h)D_pair E_(Pi_h)[
          b_g(U)(1+|z_v|)^(-sigma)
                     (S+L_native)/(1+S)].              (K23)

On L_native>=1, the last factor is at least one. The power-reservoir
version has its own proved factor a_0(1+S)^a_0 there. K23 uses one scalar
b_g(U), so the low/high-colour tangent mismatch of a two-posterior
coupling is absent. It still contains the genuine far-velocity loss
(1+|z_v|)^(-sigma), and its relation to the actual copy expression
in K16 has not been established.

This source contains more information than just an arbitrary scalar
pair supermartingale. The original separable heights H_0,H_1 produce
the common-receiver sum AND unchanged-companion baseline in K3. A
generic supermartingale that merely dominates log inverse pair distance
can coexist with a polar phase diagonal; that observation would not
prove or disprove communication of the actual two coloured populations.
The K3 receiving identity is therefore retained in every application.

## 7. Fine face and the same genuine observation-noise cap

Suppose the actual compatible native trace gives, on the pair law,

    S>=c_0 log_+(rho_*/d_kin(Z))-C_0,                 (K24)

with d_kin homogeneous of degree 1/sigma under the kinetic scaling in
K5. The usual native metric has d_kin(Z_h)<=C(1+|Z_h|) for large Z_h,
after a harmless fixed-dimensional comparison. Thus on |Z_h|<=h^(-k),
0<k<1/sigma,

    U>=S>=c_0(1/sigma-k)log(1/h)-C.

On its complement use the pointwise kernel bound K6. Since
omega_h<=min(g(U),p(Z_h)/C_*), this gives

    D_pair <= C M{
       exp[-c h^(-epsilon c_0(1/sigma-k))]
                  +exp[-c h^(-k)log(1/h)]}.             (K25)

The available exponential fine power is at most

    min(epsilon c_0(1/sigma-k),k)
       <=epsilon c_0/[sigma(1+epsilon c_0)]<1/sigma.    (K26)

This is a conditional native classifier statement on the exact pair
carrier, not a statement about arbitrary histories. The polynomial
density normalization h^(-q_kin) changes neither this exponential cap
nor the fact that F_pair also tends to zero under K25.

Taking epsilon large does not defeat an arbitrary linear log-risk copy
clock in K21. The new PMR source or the actual positive receiving excess
must supply a sharper same-carrier comparison.

## 8. True faces and supported conclusion

At a true raw pair birth/removal face, the normalized observable changes
by the literal linear kernel integral

    Delta D_pair=int [g(U^+)p(Z_h^+)/C_*
                         -g(U^-)p(Z_h^-)/C_*]d(actual face). (K27)

The appropriate single pre/post term is used for a pure birth or death.
Since the normalized weight lies in [0,1], a killed raw pair mass delta
has loss at most delta. This is a bounded absolute face estimate, not
a risk-proportional one. It can still overwhelm a very small coarse
D_pair. A physical pair exit and an artificial potential reset remain
different actual faces and neither is silently removed.

The established result is the complete normalized linear pair current
K22, with pointwise kernel/height entropy K10, the exact dimension drift,
the PMR positive source K23, and the conditional fine face K25. All live
weights and all currents are on one unchanged actual product law.

The remaining quantitative task is to compare the genuine K23 source
and/or K20's actual excess with the complete K16 copy term, retaining
far relative velocities, far spatial offsets, legal receiving tails,
and every true face. No such comparison is implied by K9 or K24 alone.

## Frozen inputs and provenance

- PMR36, `particle_pair_height_midpoint_receiver_source.md`, blob
  `696e3cf6b250f9253415e7c236845b269fcbb450`, supplies K1--K4 and its
  actual conditional-clock/terminal-potential construction.
- CBF32, `../../2026-11-19-morning-continuation/notes/root_nonstable_causal_birth_observer.md`,
  blob `5a96f340370216b76984fd1ae61193d06bb373ba`, supplies exact K5/K13.
- HHD36, `particle_hardcap_hessian_decay_and_holder_score.md`, blob
  `6c2c71442085f65e08840812a61c60ee935cc464`, independent audit
  `3f0015fa819dc5cfb58f058dd3e896d74970be8d`, supplies the full log-score
  and lower remainder, with its exact HLS/NQF antecedents.
- DHC36, `particle_double_exponential_height_conjugate_and_noise_cap.md`,
  blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`, independent audit
  `df59e3823658458ec4c20679d2920fcecbcc605b`, supplies the exact scalar
  conjugate and all-row negative estimate.
- BHC36 v2, `current_balanced_hellinger_physical_current_and_height_ledger.md`,
  blob `3b3dcbb7eef58f0e55df4acb19e052781353b0be`, direct audit
  `dc8c362749598a57c07cd2ca497acc85716fa3b0`, is the contrasting balanced
  posterior current; no convolution or observed-square identity from it
  is imported into this pair-kernel test.

`/root/height_particles` derived the pair source and broad midpoint
channel; `/root` suggested the pair-kernel continuation. The pointwise
density tail proof, normalized entropy/current, and precise fine/face
bookkeeping above were derived here and require independent review.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
