# A decision-uniform native Bregman budget and a Gaussian comparison with no extra age factor

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **GBC30**, version 1.
Status: proposed complete auxiliary current estimate; independent audit requested.
A complete conditional consequence is stated only when its frozen Gaussian
clock exponent is strictly below one. That inequality is not established
for the unrestricted structural tuple.

Fixed research window: 2026-11-18 14:15:50--22:15:50 UTC.
This source is preserved directly through GitHub because the execution
filesystem is unavailable.

## 1. Native setting and a fixed power

Use the one original CPB/RHI folded classical law and its immutable bit,
first-own-gray stop, and true box stop. All limits retain actual receivers.
Write

    H=min(W,1-W),       O=(-H)_+,
    dH=dM-dK+e_j dt,
    K continuous increasing,       0<=e_j<=h_j+C alpha². (GBC1)

The actual stopped native bounds on a fixed strip are

    limsup_j E K_T<=C alpha,
    limsup_j E O_*^k<=(C alpha k)^k
                         for k alpha<=beta/2.          (GBC2)

Fix an integer q>=2. Unlike FGH's first schedule, q is FIXED
structurally in this note. Let

    delta>=alpha,       eta/delta=R_eta fixed,
    g=2(delta+eta),     g+delta+eta<1/2.

At every alive sender H<=g. For a in [-eta,delta+eta], the two immutable
color losses are

    ell_(i,a)(h)=2^(q-1) [(a_i-h)_+/delta]^q,
    a_0=a, a_1=delta-a.                              (GBC3)

They agree with the original two-sided interval loss on the alive bands.
At true opposite receivers use the folded extension (GBC3) and pay its
actual discrepancy as in FGH/SAC. No full raw value is clipped.

## 2. One convex test dominates every decision's jump curvature

Put C0=1+R_eta. Define a C1 convex function Psi_delta by

    Psi_delta(0)=Psi_delta'(0)=0,

    Psi_delta''(h)
       =2^(q-1)q(q-1) delta^(-2)
            [C0+(-h)_+/delta]^(q-2) 1_(h<g)          (GBC4)

in the almost-everywhere sense. The derivative is continuous at g;
only its second derivative changes there. Smooth convex approximations
may be used in the classical formula.

For EVERY allowed decision and either color,

    0<=ell_(i,a)''(h)<=Psi_delta''(h)                 (GBC5)

for almost every real h. Indeed ell'' vanishes above a_i<=C0 delta<g;
below zero its power is bounded by [C0+(-h)/delta]^(q-2), and between
zero and a_i it is bounded by C0^(q-2).

For a convex function f define its full true-receiver Bregman remainder

    B_f(h,h')=f(h')-f(h)-f'(h)(h'-h).

Then GBC5 implies the pointwise, decision-independent domination

    0<=B_ell(h,h')<=B_Psi(h,h')                      (GBC6)

for every real h,h'. This follows because Psi-ell is convex.
In particular the same B_Psi works simultaneously for every output,
horizon and current optimizing decision.

There are constants depending only on q,R_eta such that

    Psi_delta(h)
       <=C_q [h_+/delta
          +(O/delta)^2(C0+O/delta)^(q-2)],
    (Psi_delta')_+<=C_q/delta,
    (-Psi_delta')_+
       <=C_q delta^(-1)(1+O/delta)^(q-1).             (GBC7)

For h>=0, integrate the bounded second derivative only up to g~delta;
the continuation after g is exactly affine. For h<0, integrate GBC4
twice from zero. These statements include all negative overshoots.

## 3. The entire native Bregman measure has mass O(alpha/delta)

Define the actual nonnegative jump-curvature measure on the original
stopped occupation by

    dB_native(t)
      =sum_i E[1_(live,I=i)
          int B_Psi(H_t,H_t') crow(t,Z_t,w)nu(dw)]dt. (GBC8)

Every physical mark and every true receiving height is retained.
There is no receiving law refit and no decision in this definition.

Its total expected mass satisfies

    limsup_j B_native([0,T])<=C_q alpha/delta.        (GBC9)

Proof: the semimartingale GBC1 gives, at bounded classical localizations,

    E Psi(H_T)-E Psi(H_0)
      =-E int Psi'(H)dK
         +E int Psi'(H)e_j dt+B_native([0,T]).        (GBC10)

First, E H_T<=E H_0+T(h_j+C alpha²), while H_+=H+O. Initial near-bit
fidelity and GBC2 consequently give limsup_j E H_T^+<=C alpha.
Together with the finite raw moments, GBC7 implies

    limsup_j E Psi(H_T)
       <=C_q[alpha/delta+(alpha/delta)^2]
       <=C_q' alpha/delta.

The initial Psi value is nonnegative and can be dropped in an upper
bound. The positive part of Psi' under dK is at most C_q/delta, so
its contribution is at most C_q alpha/delta. The adverse source has
at most C_q delta^(-1)(h_j+C alpha²) E(1+O_*/delta)^(q-1).
Its first term vanishes at fixed alpha; its second is at most
C_q alpha²/delta. This proves GBC9.

All localizations can be removed using the nonnegative Bregman
remainder and the displayed endpoint bounds. At a true box exit the
test has growth at most C_(q,delta)(1+|H|^q); q alpha<beta removes the
true-box term first. A true positive middle overshoot is paid by the
AFFINE positive continuation in GBC7, rather than by an unjustified
small bound on the full stopped bracket.

GBC9 is a budget for a genuine finite measure on the native path law.
It does not claim that its density in physical time is bounded.

## 4. Exact square-root identity for a powered hinge

Let ell be any loss in GBC3 and let A(h)=sqrt(ell(h)).
Since q/2>=1, A is nonnegative and convex. Hence

    B_ell(h,h')
      =[A(h')-A(h)]²+2A(h)B_A(h,h')
      >=[A(h')-A(h)]².                              (GBC11)

This is the true-receiver version of the useful amplitude identity
already isolated in EQT28. Combining it with GBC6 gives

    [A(h')-A(h)]²<=B_Psi(h,h').                     (GBC12)

The new input here is the small decision-UNIFORM budget GBC9 for these
interval hinges at fixed q and delta/alpha tending to infinity.

## 5. A one-mark product inequality with an integrable native error

Let G,G'>0 be any sender and true-receiver observation values.
For any 0<epsilon<1, write

    J(G,G')=(G'-G)²/(G+G').

The EXACT product current at a held-fixed decision obeys

    G'ell(h')-Gell(h)-Gell'(h)(h'-h)

       >=ell(h)(G'-G)
          -epsilon ell(h)J(G,G')
          -epsilon^(-1)(G+G')B_Psi(h,h').            (GBC13)

Proof: put a=A(h), da=A(h')-A(h), and dG=G'-G.
The left side equals

    ell(h)dG+2a dG da+G' da²+2G a B_A(h,h').

The last two terms are nonnegative. Young's inequality gives

    2a dG da
       >=-epsilon a²(dG)²/(G+G')
          -epsilon^(-1)(G+G')da².

Insert GBC12. No receiver is optimized, no gradient of the field is
evaluated at a copied state, and no small-mark truncation is used.

The error in GBC13 includes BOTH G and G'. This matters: replacing it
by a sender-only factor would be false when G'/G is large and the
true receiving hinge vanishes.

## 6. An exact paired Gaussian contrast identity

Take a Gaussian observation

    G_r(Y)=(2pi)^(-n/2)det(Sigma_r)^(-1/2)
               exp[-Y^T Sigma_r^(-1)Y/2],

with n=2d and Sigma_r=a0 Gamma_r for a fixed a0>0. Here

    Gamma_r=int_0^r s^(2/sigma-1)D_sD_s^T ds,
    D_s=(sI,I)^T.

A true velocity mark shifts Y by D_r w. Put

    b=w^T D_r^T Sigma_r^(-1)D_r w,
    xi=Y^T Sigma_r^(-1)D_r w.

The opposite Gaussian ratios are R_+=exp(-b/2+xi),
R_-=exp(-b/2-xi). Their product is exp(-b).
For j(R)=(R-1)²/(R+1), direct algebra gives

    j(R_+)+j(R_-)
      =R_++R_--2
          +4(1-exp(-b))/(1+R_++R_-+exp(-b)).          (GBC14)

For example, use j(R)=R+1-4R/(1+R) and

    R_+/(1+R_+)+R_-/(1+R_-)
      =1-(1-exp(-b))/(1+R_++R_-+exp(-b)).

Thus the correction in GBC14 is nonnegative and at most
4 min(b,1). The ACTUAL increment-even row can be paired without
assuming sender/receiver symmetry. Consequently

    int J(G,G') crow nu
       <=L_crow G
          +2G int min(b,1)crow nu.                  (GBC15)

Both sides are finite at each positive age. The right side is not
declared nonnegative term by term; the exact equality before the
last upper bound ensures consistency with J>=0.

The compatible Gramian identity gives

    b=(2+4/sigma)a0^(-1)r^(-2/sigma)|w|².

The stable integral in GBC15 is therefore at most C_(d,sigma,a0)c_+/r.
Applying GBC15 to the first two terms in GBC13 retains a fixed
fraction of the full frozen Gaussian receiving generator:

    ell L_crow G
        -epsilon ell int J(G,G')crow nu

      >=(1-epsilon)ell L_crow G
           -(C epsilon/r)Gell.                     (GBC16)

This is an all-mark identity/estimate. It does not use an invalid
Gaussian inverse-power tail integral.

## 7. Why the native error has NO additional age singularity at p=1

Use the one actual current minimizing interval decision a_y, outer
power one, and the future-free center Xi_t=(X_t+rV_t,V_t), r=T-t.
The common kernel is normalized at every sender AND every true
receiver:

    int G_r(y-Xi_t)dy=1,
    int G_r(y-Xi_t')dy=1.

Although the decision varies with y, B_Psi in GBC13 is independent
of that decision. Hence its output-integrated debit is exactly bounded
by

    epsilon^(-1) int dy
       E int (G+G')B_Psi(H,H')crow nu
                 <=2epsilon^(-1) dB_native(t).      (GBC17)

In particular there is no r^(-1/2), r^(-1), inverse output density,
or hidden noise moment multiplying this finite native measure.

The p=1 optimized envelope has the complete lower current

    dE^T(t)
      >=int dy sum_i E[1_live ell_(i,a_y)(H)
                {(1-epsilon)L_crow G_r-partial_rG_r}]dt
         -(C epsilon/r)E^T(t)dt
         -2epsilon^(-1)dB_native(t)
         -dSource^T(t)-dRemoval^T(t)
         +dNativeClock^T(t),                        (GBC18)

where the native clock is nonnegative, since -ell'(H)>=0 under dK.
The adverse source is the true integral of -ell'(H)G e_j.
The true removal is the actual finite secant of this ONE envelope.
All middle-zero, opposite, and true-box receiving conventions are
the original ones, retained as in FGH/SAC.

The Gaussian future-free chart gives the sign -partial_rG exactly.
The active decision derivative cancels by the envelope theorem for
this one functional. Finite annuli, bounded clock localization and
output cutoffs can be removed using GBC9 and the fixed-positive-age
Gaussian L1 generator bounds. No field derivative uniform in j is
required.

## 8. A precise conditional closure when the frozen clock is integrable

Suppose, for the selected fixed Gaussian amplitude and epsilon, a
pointwise frozen-label comparison holds for EVERY relevant original row:

    (1-epsilon)L_crow G_r-partial_rG_r
                  >=-(gamma0/r)G_r.                 (GBC19)

The PKC28 all-mark Gaussian calculation gives such a finite structural
gamma0 for an appropriate amplitude; its known rough bound need not
be less than one. Include the contrast penalty in GBC16 and write

    gamma=gamma0+C epsilon.

The substantive extra hypothesis for this section is

    gamma<1.                                       (GBC20)

Then the native Bregman debit is genuinely paid after horizon averaging:

    int_(T1)^(T2) int_0^(T-r_f)
             (T-t)^(-gamma)dB_native(t)dT
       <=C_(gamma,T2) B_native([0,T2])
       <=C_q alpha/delta.                          (GBC21)

The first inequality is Fubini against the positive finite native
measure and int_0^T2 r^(-gamma)dr<infinity. It uses the SAME law and
stop for all horizons. No density bound for B_native is needed.

For completeness, all other contradiction faces can use fixed q.
Choose A=A(alpha)->infinity with A=o(log(1/alpha)), and put

    delta=alpha A, eta=C_M alpha A,
    r_f=exp(-sigma K A), K>2.

The native Bregman error is C_q/A->0. The compact coarse good submasses
give a positive normalized q-power face because q alpha/delta=q/A->0.

For the fine face restrict actual phase to R_kin<=exp(M A) and
Gaussian noise to |N|<=exp((K-2)A). Their common-output kinetic
distance is at most C exp(-2A), whose alpha-th power is below
1-delta for small alpha. The sharp range puts every good raw
input in one admissible decision interval, so all good losses
vanish exactly.

The phase tail and fixed finite q-th raw moments give a fine error
at most C_(q,M)exp(-M beta A/2); the Gaussian noise error is smaller
than every exp(-B A). Choose the fixed M so that the weighted fine
face r_f^(-gamma)E(fine) tends to zero.

The actual source is O_q(alpha²/delta), and the true nonzero opposite
receiver is O_q(sqrt(alpha)), with fixed factors depending on M.
Their payments still vanish after the crude maximum weight
exp(sigma K gamma A), because A=o(log(1/alpha)).
True box errors vanish first at fixed alpha,q and age floor.
Middle receivers have exactly zero loss.

Multiplying GBC18 by r^(-gamma), integrating physical time, retaining
both endpoints and then averaging horizons therefore gives a
contradiction to the original sharp-failure setup IF GBC20 holds.
No assertion that GBC20 holds for every structural tuple is made.

## 9. The unresolved all-parameter issue is now explicit

GBC18 supplies a complete p=1 Gaussian comparison with a native error
measure of mass O(alpha/delta), without any extra age singularity.
This is stronger than an absolute kernel-gradient Cauchy bound with
r^(-1/2).

For the unrestricted tuple, the known frozen Gaussian clock may have
gamma>=1. Then GBC21 is false with a uniform constant for arbitrary
finite native measures, and a crude age-floor bound overwhelms
1/A. The source does not hide this failure.

Taking an outer p<1 reduces some frozen clocks by homogeneity, but
it also multiplies the true error in GBC17 by the actual output
factor beta_y. The normalization of G and G' alone no longer
proves a native O(alpha/delta) debit. A valid weighted estimate,
a different exact potential, or another clock mechanism is needed.
It would be invalid simply to carry GBC17 into outer p<1.

Likewise a large Gaussian noise amplitude does not automatically make
the FULL frozen comparison GBC19 cheap: the auxiliary dilation must
still be paid. A small inverse-kernel mark constant from a different
observation is not a proof of GBC20.

## 10. Exact source and novelty record

Inputs read at use points:

- CPB v2: 9c264371414cff9e6206dfe9c9abb6c36147c00d.
- RHI28: 7b8cb6108da54d0dbe763823c233e2c02f381f58.
- FGH30: e61dc208dbad20ff12859e70775cae676b2cba4b.
- FKG30: c8b280815e3e4b819260dc09a2addd6345481ed4.
- FLG30 v2: 9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a.
- SAC30: a6c7255273ce317e5358d7fc85952b039c59ecef.
- EQT28 amplitude/Bregman identity:
  c684a95b39398b361f545001e32f50c3ea6afc6c.
- PKC28 v2 frozen Gaussian comparison:
  1a2f08e4b985937f2b112bac7dd6f3323ccc9841.
- WFC30 finite-power native weights:
  609928baa2f39b5307d6e4d15a1f5f7ae8c82a90.

The new derivations are the decision-uniform small Bregman measure
GBC4--9, the exact product/paired-Gaussian comparison GBC13--16,
and its no-extra-age-factor native debit GBC17--18. The stated
conditional closure retains its real gamma<1 premise.
