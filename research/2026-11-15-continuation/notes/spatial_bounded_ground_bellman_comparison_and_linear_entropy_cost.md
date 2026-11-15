# Bounded changes of ground compare the full Bellman costs pointwise

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **EGB**, version 1.
Status: new global pointwise comparison and exact entropy-ledger
improvement; independent audit requested. The signed current remains open.

The limiting NGB envelope is the supremum of unpenalized rewards over
the union of its actual finite-annulus control classes. A bounded
change of ground compares every one of those controlled laws by a
bounded whole-prefix density, uniformly in the starting state. It
therefore compares the limiting Bellman costs POINTWISE, including
at every literal later-reset receiver. No new product-source law or
compact-start estimate is needed for this transfer.

## 1. Same controls and the exact unpenalized value

Keep NGB's fixed native stage, full original row q, original-even
control margin kappa=lambda/8, original Student ground g, and the
same spatial reward

    Y=int a(r) theta_tilde(r,X_r)dr,   0<=Y<=1.

All starts under discussion precede its fixed reward strip, so its
total deterministic time weight is one. Let C_fin be the union of
the predictable, tag-blind controls b supported on some finite
physical annulus and satisfying b(w)=b(-w), |b|<=kappa. A control is
the same predictable functional of the canonical history when a
ground is changed. Every law below has the complete physical row
q+b; only the control is restricted to an annulus.

For i=0,1 put Y_0=Y and Y_1=1-Y. The two NGB upper costs are

    P_0=F,       P_1=1-F^-,       P_0+P_1=1+G,
    0<=G=F-F^-<=P_i<=1.

The exact limiting values satisfy, at EVERY pre-reward state (s,z),

    P_i(s,z)=sup_(b in C_fin) E_(s,z)^(g,b) Y_i.       (EGB1)

To verify this equality, the finite-annulus NGB values are the
suprema of the reward minus a nonnegative penalty c_eps whose full
time integral is at most C eps, uniformly in both annuli. Thus each
approximant is at most the right side of EGB1. Conversely fix ANY
one control in C_fin. For all sufficiently large n its annulus lies
inside the n-th control annulus, so the n-th value is at least its
reward expectation minus C eps_n. Passing n to infinity proves the
reverse inequality. The complementary upper value is treated with
the same argument. This is a pointwise verification; it does not
exchange an expectation over colored sources with a supremum.

## 2. Every controlled whole-prefix density is uniformly bounded

Fix the same bounded auxiliary shear range |e|<=R as NRE, and set

    g_e(v)=g(v+e),       rho_e(v)=g_e(v)/g(v).

The Student ratio and full original-even potential estimates give

    C_R^-1<=rho_e<=C_R,
    |V_g^b|+|V_(g_e)^b|<=C,
    V_h^b=L_(q+b)h/h,                                  (EGB2)

uniformly over all starting velocities and all b in C_fin. The
potential estimate uses the complete paired small marks and the
complete relative Student tail. It does not differentiate b.

Relative to the actual q+b law with ground g, the law with ground
g_e has the exact canonical prefix density

    D_t^(e,b)=rho_e(V_t)/rho_e(v_s)
       exp[-int_s^t (V_(g_e)^b-V_g^b)(r,Z_r)dr].        (EGB3)

The canonical small-mark drift is included. The jump product formula
shows that this is a local martingale; EGB2 bounds it above and below
on the fixed horizon, so it is a true martingale. Its jump ratios
and compensator give exactly the row

    (q+b)(r,z,w) g_e(v+w)/g_e(v)

with its canonical drift. Equivalently one can compose the two
original-row ground transforms. This works for the same copied
predictable control, not merely for a Markov feedback.

Consequently there is L_R>=1, independent of state, native stage,
control and control annuli, such that every nonnegative path
functional A on the fixed horizon satisfies

    L_R^-1 E^(g,b) A <= E^(g_e,b) A <= L_R E^(g,b) A.  (EGB4)

No likelihood entropy of two unrelated small-mark rows is used.
The fixed e restriction concerns an auxiliary comparison variable;
every physical jump mark and every receiving tail is retained.

## 3. Construct the e-ground pair and compare it globally

Run NGB's same finite-annulus Hamiltonian construction with g_e in
place of g, retaining the original q, kappa, reward, annuli, and
penalty. Denote its limiting upper and lower fields by F^e,(F^e)^-
and set

    P_0^e=F^e,       P_1^e=1-(F^e)^-,
    G^e=F^e-(F^e)^-,       S^e=1+G^e.

The construction is legitimate: g_e has the same relative small-mark
derivative bounds and full large-mark convolution bound as g.
At fixed annuli the classical construction and derivative induction
are unchanged. The copied-control modulus argument uses these same
bounds, uniform on |e|<=R, and gives the fixed-stage limiting fields.
The finite approximants are continuous in e; their monotone limits
are Borel, so all auxiliary e integrations below are defined.

Applying EGB1 to each ground and then EGB4 gives the GLOBAL comparison

    L_R^-1 P_i(s,z) <= P_i^e(s,z) <= L_R P_i(s,z),
                  i=0,1, |e|<=R.                    (EGB5)

This holds even at large receiving velocities. It is not a modulus
of either field and does not compare q to the Galilean-shifted q_e.
The control radius has been used only once and has not been renewed.

Before reward, each P_i^e is a bounded nonnegative supermartingale
under the actual q^(g_e) law. Its continuous Doob--Meyer loss is
denoted K_i^e. NGB's conditional full-work argument, now at this
ground, gives from every state

    E_e int_s^T (A_(g_e)P_0^e+A_(g_e)P_1^e)dr
          + E_e[K_0^e(T)-K_0^e(s)+K_1^e(T)-K_1^e(s)]
                  <= C G^e(s,z) <= C P_i^e(s,z),     (EGB6)

for T before reward. Here A_hP=int |D_hP| nu, with BOTH receiving
ground ratios. The physical law is full. For the loss sum, use
S^e=1+G^e>=1 in its expectation identity. For the curvature sum,
the two harmonic values are U^e and 1-U^e and the two future-work
potentials sum to G^e. The full brackets have the corresponding
conditional own-bit bound as in GBC/QSD; no classical equation for
the limiting envelopes is required.

## 4. Literal original later-reset sources are still paid

Keep EXACTLY GSL's original source measures

    B_i(ds,dx,dv)=a_* 1_(I_src)(s) ds mu_i^X(s,dx) eta(v)dv,
    d_src=sum_i int P_i(s,z) B_i(ds,dz),
    M_src=sum_i B_i(total).

They are the original q^g population's genuine later-reset receiving
measure with its immutable label. GSL/PSM already prove d_src<=C d_j.
No replacement source is introduced. In particular we do NOT claim
that the old product channel has constant rate under the new ground.

As in NRE, for each e use the initial weight rho_e(v) B_i and then
the actual complete q^(g_e) continuation. EGB5 immediately proves

    sum_i int rho_e(v) P_i^e(s,z) B_i(ds,dz)
                                     <= C_R d_src.  (EGB7)

EGB6, conditional continuation, and Tonelli pay its full future
curvature, loss, and near-bit errors by the same C_R d_src.
The observed source coordinates s,e,T remain fixed per cohort.
All later physical reset events remain in the full continuation.
EGB7 is a direct pointwise source comparison; it uses neither a
changed product-reset compensator nor conditioning on future survival.

## 5. Linear-cost replacement in the full NRE identity

Retain NRE's ORIGINAL harmonic value U and define

    H_e(r,x,v)=U(r,x-(T-r)e,v+e),
    q_e(r,z,w)=q(r,x-(T-r)e,v+e,w),     b_e=q-q_e.

Thus H_e is harmonic for q_e^(g_e). It is not U^e. Use the native
field F^e, its actual q^(g_e) law, and the clipped Bernoulli divergence

    D_eta=D_Bern(eta+(1-2eta)F^e || eta+(1-2eta)H_e).

The exact semimartingale identities are now

    dF^e=dM^e-dK_0^e,
    dH_e|_drift=L_(b_e)^(g_e)H_e dr.

The same joint chain rule as NRE therefore gives

    dD_eta|_fv=
      [L_(b_e)^(g_e)D_eta+B_(q_e,g_e)^D
          -D_F L_(b_e)^(g_e)F^e]dr -D_F dK_0^e.     (EGB8)

The positive joint Bregman coefficient is still the complete original
q_e row, not a controlled approximation to it. Because b_e is even,

    |L_(b_e)^(g_e)F^e|<=C A_(g_e)F^e.

Since |D_F|<=C log(1/eta), EGB7 pays the entire native error in EGB8
by C_R log(1/eta)d_src. There is no cross-ground square-root term:
the Bellman envelope was constructed on the law used for this ledger.

The source proof of NRE16 is unchanged after replacing F by F^e:
EGB7 pays its own-bit error, and the common harmonic H_e/source
kernel is identical. Thus the same strictly positive compact-source
floor c_ent c_src survives. At the terminal anchor r=T, EGB7 and
the supermartingale costs pay |F^e-I| linearly. The |H_e-I| fine face
is unchanged: return by EGB3 with b=0 to the original q^g law, retain
rho_e(V_T), and use GSL's complete stable velocity smoothing and
time-averaged original work. This proves

    B_eta^e >= c_ent c_src-C_R log(1/eta)d_src,
    E_eta^e <= C_R log(1/eta)d_src.                  (EGB9)

All quantities are averaged against rho_e B_i, the same fixed
pi(e)=p_a(e)1_(|e|<=R), and dT/|J|. Write Z_eta^e for the full
signed L_(b_e)^(g_e)D_eta integral and S_eta^e>=0 for the positive
joint Bregman integral on this ACTUAL e-dependent occupation.
Then EGB8--9 yield

    c_ent c_src+S_eta^e
              <=C_R log(1/eta)d_src-Z_eta^e.         (EGB10)

For fixed eta, paired generator integrability follows exactly as
in NRE from the full paid A_(g_e)F^e, native jump squares and fixed
stage smooth H_e. No uniform native derivative bound is presumed.

## 6. What changes in the posterior problem

NPP's posterior projection may use F^e in each revealed (s,e,T)
cohort. Its physical law, source, hidden immutable bit and observation
kernel are unchanged. EGB7 provides its native fidelity. The exact
paired projected current has the same algebra, with F^e replacing F;
its native error is now O(log(1/eta)d_src), uniformly in the positive
observation scale. The LFB source-risk argument still uses the
original sharp decoder and the same literal source prior, not a
modulus of F^e.

Thus for d_src=C alpha+o_j(1), the logarithmic native-error order
alone allows log(1/eta)=alpha^(-p) for every p<1, with positive
regularizers fixed before the native classical passage. Additional
estimates carrying extra logarithms must retain their own costs.
Neither EGB10 nor this change of envelope signs the actual current
Z, identifies an incoming posterior prior with an outgoing one, or
pays NPP's sheared-field conditional refit. That remains the next gate.

## Exact sources and provenance

- NGB v2, `../../2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
  `2c07b3240b5265ba83bfe59e03f373e114d57ef8`: actual control values,
  uniformly vanishing penalty, limiting fields and full conditional work.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`:
  full natural ground construction and reward.
- GSL v1, `03a0b2b480ae49193e12665f8cb1baeb61fc7044`,
  root audit `d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c`:
  literal later-reset B_i, paid source cost and common source/fine faces.
- PSM v1, `a587239eee669bbd9123bab553df0b750a4c59f7`:
  original full receiving-source cost, used through GSL.
- NRE v1, `8d185f432e44d26ada0ae25adb15f09420c35fca`,
  root audit `28c9ce1908c6c93b5990b3c16ff3c1ca325e63fc`:
  bounded auxiliary ground, full relative-entropy sector algebra and faces.
- NPP v1, `7e18164e52b2ae92a06a9efd957d61b02a9c0297`,
  root audit `d7034d0933d3595af38e0caac4be0c2387bab11e`:
  literal-cohort posterior projection and remaining grouped refit.

The e-ground construction and its source interface were discussed with
/root before this derivation. EGB1--7's global value comparison is the
new transfer; it avoids a proposed unnecessary compact/receiver-tail
argument. The unrestricted target remains unresolved.

Fixed authorized window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
