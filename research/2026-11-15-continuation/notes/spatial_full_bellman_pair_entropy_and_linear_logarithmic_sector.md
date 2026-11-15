# The full Bellman pair has finite entropy and a longer legal log scale

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **BPE**, version 1.
Status: new native entropy estimate, exact sector ledger and posterior
extension; independent audit requested. The grouped refit sign is open.

Using both complementary UPPER Bellman costs avoids treating the
complement of one supermartingale as another supermartingale. Their
sum is at least one. This permits a direct, unregularized coordinate
entropy budget. Affine clipping of both costs preserves that budget;
the correct comparison functional is generalized relative entropy,
which does not require their clipped sum to equal one. No quotient
drift or new Doob transform is needed.

## 1. Actual e-ground pair and source convention

Use EGB's actual q^(g_e) law, |e|<=R fixed, and its pair

    P_0=F^e,       P_1=1-(F^e)^-,
    S=P_0+P_1=1+G,       0<=P_i<=1,       0<=G<=P_i.

The superscript e is suppressed only in this note's formulas. The
same original control radius, full physical row, original future
reward and exact source coordinates are retained. Before reward,

    dP_i=dM_i-dK_i,

with continuous predictable increasing K_i. Write
Q=q g_e(v+w)/g_e(v) for the actual physical jump row. EGB gives
pointwise P_i<=C_R times the original g-ground own-bit cost.

All source averages below are against the literal original B_I,
weighted by rho_e(v_s), followed by the complete actual q^(g_e)
law. Auxiliary pi(e)=p_a(e)1_(|e|<=R) and anchor dT/|J| averages
are retained. Let d=d_src and M=M_src be the ORIGINAL GSL source
cost and mass. Define

    ell(d)=d log(e^2 M/d),     ell(0)=0.              (BPE1)

The original 0<=d<=M convention makes this nonnegative. Fixed
bounded-ground and source-mass constants are absorbed in C_R.

## 2. Direct entropy of the two upper costs

From EVERY deterministic pre-reward state and immutable bit I,

    E int_s^T int Q sum_i d(P_(i,+)|P_i) nu(dw)dr
       +E sum_i int_s^T (-log P_i)dK_i

       <= G_s-sum_i P_i(s)log P_i(s)
       <= P_I(s) log(e^2/P_I(s)),                   (BPE2)

where d(a|b)=a log(a/b)-a+b has its usual extended zero values.
Here and below a subscript + means the ACTUAL receiving mark.

For a direct proof let

    phi_delta(x)=(x+delta)log((x+delta)/(1+delta))-(x+delta).

It is convex and decreasing on [0,1], with derivative
log((x+delta)/(1+delta))<=0. Apply the full jump chain rule to
Phi_delta(P)=phi_delta(P_0)+phi_delta(P_1). Its jump remainder is
sum_i d(P_(i,+)+delta | P_i+delta), and both loss terms have
favorable sign. On the triangle

    0<=P_i<=1,       P_0+P_1>=1,

the convex function Phi_delta attains its maximum at a vertex.
The vertices are (0,1),(1,0),(1,1); monotonicity shows that the
maximum is phi_delta(0)+phi_delta(1). Hence its expected increase
is at most that maximum minus Phi_delta(P_s). Let delta decrease
to zero and apply Fatou to the nonnegative full-mark and loss
measures. The right side tends to G_s-sum_i P_i log P_i.

If a=P_I and b is the other coordinate, then b>=1-a,
G<=a, and -b log b<=1-b<=a. Thus the last expression is at most
a log(1/a)+2a, proving BPE2. Positive regularization fixes the
meaning at zero; no zero-cost receiver set is silently deleted.

At every fixed positive delta the already established full bracket
bounds justify the chain rule. Removal of localization uses its
nonnegative terms. This proof needs neither a classical equation
for the limit nor a physical-time density for K_i.

The function a log(e^2/a) is increasing and concave on [0,1]. EGB's
pointwise cost comparison, source integration and Jensen yield

    E_sources int Q sum_i d(P_(i,+)|P_i)
       +E_sources sum_i int (-log P_i)dK_i
                                      <=C_R ell(d). (BPE3)

The same conclusion also follows from NGE's normalized-pair entropy
and the identity

    sum_i d(P_i'|P_i)=d(S'|S)+S'D_Bern(P'/S' || P/S),

but BPE2 gives the bound directly without a separate sum-bracket
calculation. It uses the same favorable two-upper-cost structure
identified in NGE.

## 3. Affine clipping contracts this native entropy

Fix 0<eta<=1/4 before removing native errors and set k=1-2eta.
Define the TWO native coordinates and harmonic coordinates by

    p_i=eta+k P_i,
    h_0=eta+k H_e,       h_1=eta+k(1-H_e),
    H_e(r,z)=U(r,x-(T-r)e,v+e).                      (BPE4)

Here U is the ORIGINAL g-ground harmonic reward value, exactly as
in GSL/NRE/EGB. It is not the e-ground harmonic value. All p_i,h_i
are in [eta,1-eta], while

    h_0+h_1=1,       p_0+p_1=1+kG>=1.

We keep this actual mass discrepancy. No normalization of p is
performed. The elementary scalar entropy contraction is

    d(eta+k a | eta+k b)<=k d(a|b).                 (BPE5)

For positive a,b, adding the same positive constant to both arguments
decreases d: its derivative in that constant is log r+1-r<=0.
Homogeneity then proves BPE5; boundary values follow by a limit.

Let q_e be the same Galilean-shifted original row and put
Q_e=q_e g_e(v+w)/g_e(v). Its ratio to the ACTUAL Q is structurally
bounded, because both original rows have the same ellipticity
bounds. Therefore BPE3 gives

    E_sources int Q_e sum_i d(p_(i,+)|p_i)
                                      <=C_R ell(d), (BPE6)

uniformly in eta. This replaces the O(log(1/eta)d) native entropy
bound for a single upper field and its non-upper complement.

## 4. Generalized relative entropy and the exact sector identity

Use the jointly convex function

    D(p,h)=sum_i d(p_i|h_i).

Its native scores satisfy

    partial_(p_i)D=log(p_i/h_i),
    |partial_(p_i)D|<=L_eta=log((1-eta)/eta).         (BPE7)

Its full joint jump Bregman remainder is nonnegative. More explicitly,
with r_i=p_i/h_i and receiving r_i'=p_i'/h_i',

    B_D((p',h')|(p,h))
       =sum_i h_i'[r_i'log(r_i'/r_i)-r_i'+r_i]>=0.   (BPE8)

This is scalar joint convexity summed over coordinates. Equal masses
are not a hypothesis. The harmonic vector h is harmonic for Q_e,
whereas the native coordinates have finite-variation parts -k dK_i
under Q. Let b=q-q_e, an original-even signed row. The same complete
chain rule as NRE gives

    dD|_fv=
      [L_b^(g_e)D+B_(q_e,g_e)^D
           -sum_i log(p_i/h_i)L_b^(g_e)p_i]dr
           -k sum_i log(p_i/h_i)dK_i.              (BPE9)

The positive Bregman row is exactly q_e; the entire signed b
Bregman part has canceled. Since original b is even,

    |L_b^(g_e)p_i|<=C k A_(g_e)P_i.

EGB's full native work/loss bound and BPE7 therefore pay EVERY
native error in BPE9 by

    C_R L_eta d.                                   (BPE10)

At fixed eta the functional is smooth with bounded derivatives on
the attained coordinate range. The full brackets, native curvature,
and fixed-stage harmonic derivatives justify all paired generator
integrals exactly as in NRE. No output generator or alternate
occupation is substituted.

## 5. The same positive source and paid fine faces

For a bit I use its clipped probability vector

    beta_I=(eta+k I, eta+k(1-I)).

The two native upper costs satisfy

    sum_i |p_i-(beta_I)_i|<=2k P_I.                 (BPE11)

For example I=0 gives P_0=P_I and 1-P_1<=P_I; the other case is
identical. Moving along the segment from beta_I to p remains inside
[eta,1-eta]^2. BPE7 and BPE11 thus give

    |D(p,h)-D_Bern((beta_I)_0 || h_0)|
                                      <=2 L_eta P_I. (BPE12)

Consequently GSL's unchanged compact common source kernel and NRE's
two-bit inequality give the same positive initial face

    B_eta>=c_ent c_src-C_R L_eta d,
    c_ent=2[log 2-h_bin(1/4)]>0.                    (BPE13)

At the terminal anchor r=T, the shear is purely in velocity.
Convexity of the Bernoulli divergence in h gives

    D_Bern((beta_I)_0 || h_0)<=k L_eta |H_e-I|.

The native P_I is paid by EGB's source supermartingale bound. The
terminal H_e error is exactly the original GSL/NRE full stable
velocity smoothing face, after the explicit bounded-ground prefix
change. Thus

    E_eta<=C_R L_eta d.                             (BPE14)

There is no additional constant-mass entropy floor: p and h agree
exactly at a perfect common bit, despite p's possible intermediate
mass excess. Every literal source and every full future is retained.

Let Z_eta be the full L_b^(g_e)D current and S_eta>=0 its positive
Q_e joint Bregman integral, with the same source/e/anchor averages.
The complete ledger is

    c_ent c_src+S_eta<=C_R L_eta d-Z_eta.            (BPE15)

## 6. Strong harmonic relative jump cost at the improved scale

For R_i=h_i'/h_i and Psi(R)=R-1-log R, exact algebra gives

    B_D=sum_i [d(p_i'|p_i)+p_i Psi(R_i)
                              -(p_i'-p_i)log R_i]. (BPE16)

The NHC scalar inequality applies coordinate by coordinate without
any equal-mass premise. For every fixed 0<epsilon_0<1,

    |a-b||t|<=epsilon_0 b(e^t-1-t)
                     +C_(epsilon_0)(1+L)d(a|b),   |t|<=L.

One direct check sets x=a/b. Outside [1/2,2], x log x-x+1
dominates a fixed multiple of |x-1|. Inside that interval it
dominates (x-1)^2/4; use
e^t-1-t>=t^2/[2(1+|t|)] and Young's inequality. Hence BPE16 yields

    B_D >= (1-epsilon_0)sum_i p_i Psi(R_i)
                  -C_(epsilon_0)(1+L_eta)sum_i d(p_i'|p_i).

Define the COMPLETE harmonic relative jump cost on the actual
occupation by

    J_eta=E_sources int Q_e sum_i p_i
                         Psi(h_(i,+)/h_i) nu(dw)dr>=0.

BPE6 then proves

    S_eta >= (1-epsilon_0)J_eta
                              -C_(R,epsilon_0)(1+L_eta)ell(d).
                                                           (BPE17)

Combining BPE15--17 gives

    c_ent c_src+(1-epsilon_0)J_eta
                 <=C_(R,epsilon_0)(1+L_eta)ell(d)-Z_eta.       (BPE18)

All incoming harmonic values and the receiving ground ratio are
literal. At this stage no posterior-prior refit has been estimated.

For d=C alpha+o_j(1), choose L_eta of order alpha^(-p) for ANY
fixed p<1. Then after the prescribed fixed-alpha classical passage,

    (1+L_eta)ell(d)=O(alpha^(1-p)log(1/alpha)) ->0.   (BPE19)

The earlier single-cost estimate carried L_eta^2 d and only allowed
p<1/2. This improvement follows from the actual two-cost entropy
budget, not from a change of control radius or a false posterior
contraction. A sufficient signed-current lower bound is still
missing from BPE15 or BPE18.

## 7. Exact extension to the same posterior observation

For each revealed source cohort (s,e,T), use NPP's unchanged actual
free-coordinate observation and positive Student kernel. Write the
latent vector as V=(p_0,p_1,h_0), its conditional mean as u, and

    Phi(p_0,p_1,h)=d(p_0|h)+d(p_1|1-h).

Phi is jointly convex. Its two native derivatives are bounded by
L_eta. The derivative in h may be large and is retained inside the
EXACT current, as in NPP; it is not treated as a native error.
Consequently the projected K and native L_b p terms still have cost
C_R L_eta d, uniformly in the observation scale.

For clarity, let c=Q, d_row=Q_e, b_row=c-d_row, let their posterior
averages be barred, and let ell_rw=(-rw,w) be the full physical
mark shift in free coordinates. With u_+=u(o+ell_rw),
e_0=V-u(o), e_+=V_+-u_+, the exact projected current is

    Z_proj=int P(o) int bar_b_row [Phi(u_+)-Phi(u)]nu,
    S_proj=int P(o) int bar_d_row B_Phi(u_+|u)nu>=0,

    R_proj=int M(dy)K(o-y)do int {
       c[grad Phi(u_+)-grad Phi(u)].e_+
       +b_row grad Phi(u).(e_+-e_0)}nu.             (BPE20)

These are the same NPP perspective identities in three coordinates.
R_proj remains ONE grouped paired full-mark current; its individual
constant-rate fragments need not be integrable. The complete native
law, posterior prior, receiving values and source faces are unchanged.

The projected source floor also persists. Since p_0,h are in [0,1],
scalar convexity gives d(p_0|h)>=(p_0-h)^2/2. Let A be the source
integral of |H_e-I|, d_F the integral of |P_0-I|, M_c its mass,
and R_I the same-prior binary Bayes risk. NPP's source projection
lemma therefore gives

    int P(o)Phi(u(o))do
       >=k^2 [A-d_F-4R_I]_+^2/(2M_c).             (BPE21)

Here d_F<=C_R d. The original source/common-field geometry gives a
fixed positive A. The original sharp decoder, on the SAME source
prior, gives LFB's integrated bound for R_I; no modulus of the new
Bellman fields is assigned. Jensen and BPE14 pay the terminal
projected face. The same scale selection on
z in [alpha^(-p),2alpha^(-p)], eta=epsilon=exp(-z), now permits
every p<1 for these native and source errors.

The remaining inequality is still the actual grouped gate

    <Z_proj+R_proj> >= -epsilon_1 <S_proj>-o(1),
                     epsilon_1<1.                 (BPE22)

It is UNPROVED. In particular BPE6 is an entropy bound on native
physical receivers. It cannot be substituted for an entropy of
u(o+ell_rw) under a different incoming conditional prior. The
retained positive raw cost BPE17 does not automatically become a
second output dissipation. Proving that transfer, or bounding the
grouped refit directly, remains the concrete research obligation.

## Sources and collaborative provenance

- EGB v1, `spatial_bounded_ground_bellman_comparison_and_linear_entropy_cost.md`,
  `a02cad54e21abbcb7efa8b671d65d4f724f5f842`: global Bellman comparison,
  exact original later-source transfer, actual e-ground law and linear
  native error. Its independent review was requested before this note.
- NGE v1, `spatial_native_gap_entropy_pays_logarithmic_bellman_work.md`,
  `fa9b71519c264f56d6206990bc5db9434f018dae`: full two-upper-cost
  structure, positive entropy/loss passage and normalized-pair entropy.
  Parent has read its proof; its audit is being completed separately.
- NRE v1 `8d185f432e44d26ada0ae25adb15f09420c35fca`, root audit
  `28c9ce1908c6c93b5990b3c16ff3c1ca325e63fc`: exact joint sector algebra.
- NHC v2 `4f7a5da76af683eb3959ffb61adc3c0e83a65302`:
  scalar entropy coercivity, re-proved at the needed scope in Section 6.
- NPP v1 `7e18164e52b2ae92a06a9efd957d61b02a9c0297`, root audit
  `d7034d0933d3595af38e0caac4be0c2387bab11e`: complete posterior current
  and immutable-label source projection, with its existing refit gap.
- NGB v2 `2c07b3240b5265ba83bfe59e03f373e114d57ef8`, NLA v2
  `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, and GSL v1
  `03a0b2b480ae49193e12665f8cb1baeb61fc7044` retain their exact scopes.

Parent proposed using NGE's normalized pair to replace the old
L_eta^2 d cost and checked its quotient bracket mechanism. This note
uses the related, simpler unnormalized two-coordinate implementation:
the direct BPE2 proof, affine clipping, generalized entropy ledger,
and complete source/posterior interfaces were derived here. No target
resolution is claimed. Fixed authorized window ends 2026-11-16
00:37:22 UTC, from the original start 2026-11-15 14:37:22 UTC.
