# A native relative-entropy sector ledger with logarithmic fidelity cost

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **NRE**, version 1.
Status: new exact native identity and conditional reduction;
independent audit requested. The signed row current remains open.

QSD's quadratic cancellation extends to a JOINTLY convex function of
the original Bellman value and the sheared harmonic value. For the
Bernoulli relative entropy in the correct orientation, differentiation
in the native Bellman coordinate costs only log(1/eta). Its complete
joint jump Bregman remainder has the positive original q_e row after
the signed row-difference remainder cancels. No inverse eta loss is
needed for any native error in this identity.

A fixed bounded auxiliary shear permits a genuine, bounded-density
change of ground for the SAME original q. This removes the zero-order
reaction from the ledger. The changed occupation is retained explicitly;
it is not identified with QSD's e-independent occupation.

## 1. The actual bounded change of ground

Keep GSL/QSD's source B_i, common q, F, U, original Student g, and
anchor strip J. Use DPR17's fixed auxiliary subdensity

    pi(e)=p_a(e)1_(|e|<=R),

where R is chosen once large enough to preserve GSL's compact common
source kernel. Its positive source constant is denoted c_src.
All physical jump marks and complete post-source paths remain present.

At a fixed anchor T and shear e let

    S_e^T(r)(x,v)=(x-(T-r)e,v+e),
    g_e(v)=g(v+e),         rho_e(v)=g_e(v)/g(v),
    q_e(r,z,w)=q(r,S_e^T(r)z,w),       b_e=q-q_e,
    H_e(r,z)=U(r,S_e^T(r)z),
    R_e^q=L_qg_e/g_e-L_qg/g.                         (NRE1)

For |e|<=R, the full Student comparisons give

    C_R^(-1)<=rho_e<=C_R,      |R_e^q|<=C,
    Gamma_Q(rho_e)<=C_R.                             (NRE2)

The last bound includes all marks: use bounded logarithmic derivatives
at small marks and bounded rho_e with the uniformly bounded full
natural large-mark rate.

From a source state (s,z), let P_e be the genuine ground transform of
the SAME original q using g_e. Its generator is L_q^(g_e), with the
canonical drift retained. Relative to the original natural q^g law,
its complete prefix density is exactly

    D_(e,t)=rho_e(V_t)/rho_e(v)
                     exp[-int_s^t R_e^q(r,Z_r)dr].    (NRE3)

It is a true martingale, bounded above and below on the fixed horizon
by positive constants depending only on R and structural data.
One can verify it by composing the two original-q ground transforms,
or by the canonical jump product formula and bounded localization.
Thus this law change is fully paid. It does not perturb the original
row q, discard tails, renew a control radius, or replace a projection.

Use the literal initial source measure rho_e(v)B_i(ds,dx,dv) for this
law. Denote its finite full continuation by M_(i,e,s)(r,dz).
All source times s remain observed; every cohort is followed completely
to its own anchor T. Every later product event is part of its generator,
not a deleted event or a new independently sampled path.

For every nonnegative path functional A,

    int rho_e(v)B_i(ds,dz) E_e[A]
        <=C_R int B_i(ds,dz) E_Q[A].                 (NRE4)

Consequently the actual full A_gF work, Gamma_Q F work, and the
complete continuous Doob--Meyer loss K of QSD2 have their original
C_R d_src or C_R sqrt(M_src d_src) budgets under these weighted laws.

## 2. The two common fields and the exact native error

Under P_e, the original Bellman field has decomposition

    dF = dM^e-dK
            +rho_e^(-1)Gamma_q^g(rho_e,F)dr.          (NRE5)

This is the bounded change-of-measure formula for the QSD martingale.
The jump covariation with the density gives precisely the displayed
cross term; K is the SAME continuous increasing path functional.
No physical-time density of K is assumed.

The sheared harmonic field satisfies

    D_q^(g_e)H_e=L_b^(g_e)H_e,

because D_(q_e)^(g_e)H_e=0. Define the signed native error density

    G_e=L_b^g F-rho_e^(-1)Gamma_(q_e)^g(rho_e,F).      (NRE6)

The changed-ground identity
L_b^(g_e)F=L_b^gF+rho_e^(-1)Gamma_b^g(rho_e,F)
then gives

    dF - L_b^(g_e)F dr = dM^e-G_e dr-dK.             (NRE7)

All relevant martingale generators and products are understood with
the SAME physical kinetic transport. The Galilean shear commutes
with that transport.

Original increment-evenness of b and the actual full curvature give
|L_b^gF|<=C A_gF. NRE2 and full-mark Cauchy--Schwarz give

    |rho_e^(-1)Gamma_(q_e)^g(rho_e,F)|
                                  <=C_R sqrt(Gamma_QF).

After all original sources, physical times and anchors are integrated,

    int |G_e| + int dK
                    <=C_R[d_src+sqrt(M_src d_src)],              (NRE8)

where the left means the corresponding expectations under NRE4.
The bound is uniform in every later entropy regularizer. Its use
does not require A_gU or a curvature trace at a sheared state.

## 3. A jointly convex divergence with only a logarithmic native score

Fix 0<eta<=1/4, BEFORE removing the native approximation errors.
Set

    k=1-2eta,       f=eta+k F,       h=eta+k H_e,
    D_eta(F,H_e)=D_Bern(f||h)
      =f log(f/h)+(1-f)log((1-f)/(1-h)).              (NRE9)

This orientation is essential. The native Bellman derivative is

    partial_F D_eta
       =k[logit(f)-logit(h)],
    |partial_F D_eta|<=2 log((1-eta)/eta)
                                      <=C log(1/eta).          (NRE10)

The derivative in H_e may be much larger; it will NOT be estimated
as a native error coefficient.

D_eta is jointly convex. A direct proof also identifies the complete
joint jump remainder. For positive probability vectors
p=(f,1-f), q=(h,1-h), and receiver p',q', put r_i=p_i/q_i. Then

    B_D((p',q')|(p,q))
      :=D(p'||q')-D(p||q)
        -D_p D(p||q).(p'-p)-D_q D(p||q).(q'-q)

      =sum_i q_i'[
            r_i' log(r_i'/r_i)-r_i'+r_i] >=0.        (NRE11)

Each bracket is the scalar relative-entropy remainder. This proves
joint convexity without using a formal Hessian at a boundary.
Here all coordinates are between eta and 1-eta, so all expressions
are finite and smooth at the fixed regularizer.

For any original-even signed row c define the COMPLETE joint form

    B_(c,g_e)^D(F,H)
       =int c(r,z,w)g_e(v+w)/g_e(v)
          [D_eta(F_+,H_+)-D_eta(F,H)
           -D_F Delta_w F-D_H Delta_w H]nu(dw).     (NRE12)

It is nonnegative when c>=0. The receiving ground and all physical
marks are explicit. In the formal exactly classified limit F=0,
the H-only remainder is
Psi((1-H_+)/(1-H)), Psi(u)=u-1-log u; for F=1 it is
Psi(H_+/H). These formal limits explain the stronger relative cost
but are not needed for the regularized proof.

## 4. Complete sector cancellation

Apply the joint semimartingale chain rule to
D_eta(F(r,Z_r),H_e(r,Z_r)) under P_e. The continuous loss contributes
-D_F dK, and the full physical jump remainder is B_(q,g_e)^D dr.
Using NRE7 and the harmonic equation gives

    d D_eta |_(finite variation)
       ={D_F L_b^(g_e)F+D_H L_b^(g_e)H_e
                                      +B_(q,g_e)^D-D_F G_e}dr
                                                   -D_F dK.

The exact same joint chain rule for the signed operator L_b gives

    D_F L_b^(g_e)F+D_H L_b^(g_e)H_e
                     =L_b^(g_e)D_eta-B_(b,g_e)^D.

Therefore the COMPLETE identity is

    d D_eta |_(finite variation)
       ={L_b^(g_e)D_eta+B_(q_e,g_e)^D-D_F G_e}dr
                                                    -D_F dK.  (NRE13)

The entire row-difference Bregman form has canceled. The remainder
uses the POSITIVE original row q_e, with its original lower bound.
There is no small-contrast hypothesis and no discarded signed square.
The argument is the joint-convex extension of QSD8.

NRE10 and NRE8 pay every error in NRE13 by

    C_R log(1/eta)[d_src+sqrt(M_src d_src)].          (NRE14)

There is NO 1/eta factor in this bound. In particular, neither a
native curvature multiplied by D_FF nor an instantaneous receiver
curvature has been introduced.

At the fixed eta and classical stage, all paired integrals are
legitimate. The derivatives of D_eta are bounded by constants
depending on eta; H_e is the fixed-stage smooth harmonic field.
The joint remainder is bounded by a finite eta-dependent constant
times the full jump squares of F and H_e. The signed L_b action
uses the actual A_gF integrability, the H_e smoothness, and those
squares. Localization may thus be removed. Only NRE14's constants
are asserted to be logarithmic and native-uniform; no uniform
second-derivative norm of D_eta is claimed.

## 5. The same complete source and fine faces

Let B_(eta) and E_(eta) denote the initial and terminal expectations
of D_eta, respectively, averaged over all B_i, pi(e), and dT/|J|,
using the initial weight rho_e and the full P_e continuation.

At the initial face, NRE10 gives

    D_eta(F,H_e)>=D_Bern(i_eta||h)
                            -C log(1/eta)|F-i|,
    i_eta=eta+k i.

For every h in [eta,1-eta],

    D_Bern(eta||h)+D_Bern(1-eta||h)
       >=2[log 2-h_bin(eta)]
       >=2[log 2-h_bin(1/4)]=:c_ent>0.              (NRE15)

The first inequality follows from h(1-h)<=1/4; the binary entropy
h_bin is increasing on (0,1/2). GSL's SAME full source kernel,
restricted to the chosen compact shears, therefore gives

    B_(eta)>=c_ent c_src-C_R log(1/eta)d_src.        (NRE16)

At the terminal anchor r=T the shear has zero spatial displacement.
For each bit i, convexity in the second Bernoulli parameter and its
two endpoint values give

    D_Bern(i_eta||h)
                        <=C log(1/eta)|H_e-i|.

Together with NRE10,

    D_eta(F,H_e)
       <=C log(1/eta)(|F-i|+|H_e-i|).                (NRE17)

Return to the ORIGINAL natural law BEFORE averaging the auxiliary
shear: by NRE3, the weighted terminal expectation equals

    int B_i E_Q[
       rho_e(V_T) exp(-int_s^T R_e^q dr)D_eta(F_T,H_(e,T))].

The exponential is structurally bounded. The remaining full stable
velocity smoothing is exactly GSL's fine face, and the truncated
positive pi is dominated by p_a. Its time-averaged native curvature
and value estimates consequently prove

    E_(eta)<=C_R log(1/eta)d_src.                    (NRE18)

This step is a bounded same-path likelihood comparison. It does not
treat the e-dependent continuation as an e-independent occupation.

## 6. The new exact remaining current

Define

    Z_(eta)=sum_i int rho_e(v)B_i(ds,dz) pi(e)de dT/|J|
          E_e int_s^T
              L_(q-q_e)^(g_e)D_eta(F,H_e)(r,Z_r)dr,

    S_(eta)=sum_i int rho_e(v)B_i(ds,dz) pi(e)de dT/|J|
          E_e int_s^T
              B_(q_e,g_e)^D(F,H_e)(r,Z_r)dr >=0.    (NRE19)

Both integrands are TAG INDEPENDENT. The colored source sum is
uncolored after it is formed. The occupation nevertheless depends
on e through the explicit ground law NRE3. It is not QSD18's
e-independent Omega.

The complete integrated identity NRE13 yields

    E_(eta)-B_(eta)=Z_(eta)+S_(eta)+Err_(eta),

    |Err_(eta)|<=C_R log(1/eta)
                               [d_src+sqrt(M_src d_src)].

Hence

    c_ent c_src+S_(eta)
       <=C_R log(1/eta)[d_src+sqrt(M_src d_src)]
                                                -Z_(eta).      (NRE20)

A sufficient new native gate is

    Z_(eta)>=-epsilon S_(eta)-o_native(1),
    epsilon<1,

in any prescribed regularizer order for which the displayed error
vanishes. For example eta may first be fixed. More generally
log(1/eta)=o(d_src^(-1/2)) is sufficient when M_src is structural.
If d_src=C alpha+o_j(1), a deterministic eta_alpha with
log(1/eta_alpha)=alpha^(-r), 0<r<1/2, is allowed AFTER the positive
regularizer is fixed at each alpha and before j is removed.

This gate is UNPROVED. NRE gives a stronger, entropy-weighted positive
joint cost and honest logarithmic native errors. It does not bound
the signed adjoint action by the cost.

For the degrounded continuation there is one useful bookkeeping fact:
the initial measure is rho_e B/g_e=B/g, independent of e. Its
original-q forward equation has the bounded potential -L_qg_e/g_e.
The e dependence is therefore a real bounded Feynman--Kac weight,
not a new spatial source or a hidden physical truncation. The weight
must remain in any later adjoint or posterior refit argument.

## 7. Relation to posterior and measure entropies

For finite positive densities m,n and Bernoulli parameters F,H,

    H(mF|nH)+H(m(1-F)|n(1-H))
                  =H(m|n)+int m D_Bern(F||H).       (NRE21)

This is the exact unnormalized entropy chain rule, by expansion.
After a common observation kernel is applied, the parameters on
the two sides are conditional averages under their OWN priors.
They must not be replaced by averages under one common prior.

Consequently NRE21 is compatible with, and does not remove,
DPR20--21's posterior-prior refit. If harmonic factors are used to
form actual colored Doob flows, their row ratios and both literal
color-source faces must be retained. In particular the generic
positive mark cost a log(a/b)-a+b may have infinite small-mark
integral. No finite relative entropy of those path laws is asserted.

A separate posterior projection of F does inherit a label-risk
budget, whereas the actual sheared H_e need not have small
conditional variance. Any use of NRE21 must show how NRE19's
retained positive joint Bregman cost pays that difference, or keep
the extra refit term explicitly. Merely invoking data processing
does not give NRE20's missing signed lower bound.

## Exact sources and status

- QSD v1, spatial_native_quadratic_sector_cancellation_and_uncolored_adjoint_gate.md,
  b2a3a73f191efa766fc21411a36ad74e2e478f8c;
  root audit 0b62b8ea3c2f2ae01c5835f5b5494e276e2f3976.
- GSL v1, 03a0b2b480ae49193e12665f8cb1baeb61fc7044;
  root audit d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c.
- DPR v1, spatial_degrounded_forward_comparison_and_posterior_refit.md,
  0ab6fc70c9513878c7310e5d66fcce354c24391e;
  root audit 631669c25680b6cb3d2f23210d1b560a7039db8c.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  exact original and natural ground transforms.
- GBC v1, b863b1154fb866de1d89160579d2e3de07b37fd8:
  full conditional native bracket and changed-ground cross estimates.

The bounded-ground-law implementation, the joint relative-entropy
cancellation NRE13, its logarithmic native cost, and complete source/fine
faces are the new proved statements. Parent suggested testing NRE21
against the actual colored/sheared FP laws; that is the next signed
calculation. The unrestricted target remains unresolved.

Fixed authorized window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
