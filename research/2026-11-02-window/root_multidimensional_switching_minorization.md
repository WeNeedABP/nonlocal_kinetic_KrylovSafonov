# Switching-time minorization in every dimension without velocity regularity

Date: 2026-11-02. Author: /root.
Status: complete auxiliary candidate; independent audit requested.
This extends the three-mark scalar mechanism of direct_three_mark_switching_time_component.md. The original arbitrary state-dependent target remains unresolved.

## MSM1. Statement and proper coefficient class

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. Let V_t=v+L_t, where L is the additive pure-jump process with deterministic, measurable, time-dependent Levy rows
nu_t(dw)=k(t,w)|w|^(-d-sigma)dw,
lambda<=k(t,w)=k(t,-w)<=Lambda.
There is zero symmetric-truncation drift. The process is constructed from the Poisson random measure with intensity dt nu_t(dw); the remaining arguments do not require time homogeneity or a radial coefficient.

Let g:[0,T] times R^d -> R^d be any deterministic Borel field satisfying
|g(t,v)-v|<=r.
Define X_t=x+integral_0^t g(s,V_s)ds. No spatial, velocity or temporal derivative of g is assumed. For every compact starting-phase set S and compact target rectangle Q=Q_x times Q_v in R^(2d), with positive volume, there exists c_Q>0, depending only on
d,sigma,lambda,Lambda,T,r,S,Q,
such that for every (x,v) in S,
Law(X_T,V_T)>=c_Q 1_Q(y,z)dy dz.                                      (MSM1)

This is a lower density COMPONENT, not full absolute continuity, a scale-invariant altered-transport estimate, or a theorem for state-dependent residual rows.

## MSM2. An independent finite channel and a uniform residual event

For a mark radius Q0 define
a0=(lambda/2)Q0^(-d-sigma),
j(dw)=a0 1_(|w|<=Q0)dw,
lambda0=a0 omega_d Q0^d,
where omega_d is unit-ball volume. Then j<=nu_t for every t. Construct the finite channel and the additive residual with rows nu_t-j independently.

There is C=C(d,sigma,Lambda) with
P(sup_(t<=T)|L_t^res|>M)<=C T M^(-sigma),                              (MSM2)
uniformly in Q0. Indeed jumps larger than a fixed fraction of M have total probability at most C T M^(-sigma); after excluding them, evenness gives a martingale with quadratic variation at most C T M^(2-sigma), and the L2 maximal inequality gives the same estimate. Adjusting fixed numerical fractions handles the vector norm.

Choose M so that G={sup|L^res|<=M} has probability at least 1/2. Put M0=M+sup_S|v|. On G the entire residual path B_t=v+L_t^res has |B_t|<=M0. Crucially M is chosen before Q0.

## MSM3. Three channels in each coordinate block

Put Delta=T/d and take d disjoint blocks [(i-1)Delta,i Delta], i=1,...,d. In each block require exactly three finite-channel jumps, with times t_i^-, tau_i, t_i^+ in the translated bands
I^-=[Delta/8,Delta/6],
I^0=[Delta/3,2Delta/3],
I^+=[5Delta/6,7Delta/8],
and no other channel jumps before T.

Number these 3d jumps in their chronological order. All marks except the LAST are nuisance variables integrated over Euclidean unit balls centered at
-R e_i, 2R e_i, -R e_i
for block i<d, and at -R e_d, 2R e_d in the last block. Write
z_i^0=2R e_i+epsilon_i, |epsilon_i|<=1
for the middle mark in block i.

For a final velocity z in Q_v, choose the last mark as
z_last=z-B_T-sum_(j<3d) z_j.                                         (MSM3)
The coordinate change from that last mark to z has determinant one. If W=sup_(z in Q_v)|z|+M0 and n=3d-1, the final mark has norm at most R+W+n. The other marks have norm at most 2R+1. Thus, after all preceding choices, taking Q0>max(2R+1,R+W+n) keeps every selected mark inside the extracted channel.

The full unnormalized density of these ordered channel configurations is
exp(-lambda0 T) a0^(3d) product_(i=1)^d dt_i^- d tau_i dt_i^+ product_(j=1)^(3d) dz_j.   (MSM4)
There is no extra factorial: the time bands impose the order.

## MSM4. A vector endpoint map with small nonlinear distortion

Fix the residual path B in G, all nuisance marks, all t_i^-,t_i^+, and final velocity z. Let H(tau) in R^d be X_T as a function of the d middle times. Set
m_i=(t_i^-+t_i^+)/2.
Each m_i is at distance at least 7Delta/48 from both ends of I_i^0. Therefore the Euclidean closed ball |tau-m|<=delta, delta=Delta/8, lies in the allowed time box.

Write g(t,v)=v+b(t,v), |b|<=r. Varying one middle time changes only which of two FIXED velocity offsets is used on that interval: every other jump time and every cumulative offset is unchanged. Hence
H(tau)=C-A(tau-m)+E(tau),                                            (MSM5)
where A has columns z_i^0, E(tau)=integral_0^T b(t,V_t^(tau))dt, and C is the endpoint at tau=m for the affine transport g=v.

The matrix and error satisfy
s_min(A)>=2R-sqrt(d),   ||A||<=2R+sqrt(d),
|E(tau)|<=rT,
|E(tau)-E(eta)|<=2r sum_i |tau_i-eta_i|
                    <=2r sqrt(d)|tau-eta|.                         (MSM6)

The last estimate uses only the lengths of intervals on which the two schedules differ. It remains valid for merely Borel g and a cadlag residual path; no derivative of g has been taken.

There is a uniform R-INDEPENDENT bound on C. At tau=m the ideal offsets in every block are -R e_i then +R e_i for equal durations, so their integrals cancel exactly. Actual nuisance-mark errors have cumulative norm at most n at every time before the last reset. After the last reset the offset is w=z-B_T, with |w|<=W. Thus
|C|<=C0:=sup_S|x|+T M0+nT+WT.                                      (MSM7)

Let Y=sup_(y in Q_x)|y|. Choose R sufficiently large that
2R-sqrt(d)>4r sqrt(d)+1,
(C0+rT+Y)/(2R-sqrt(d))<=delta.                                      (MSM8)
These choices depend only on the claimed structural data.

For any y in Q_x, the map
Phi_y(tau)=m+A^(-1)[C+E(tau)-y]
maps the closed delta ball into itself and is a contraction with ratio at most 1/2. Its fixed point solves H(tau)=y. Consequently H maps the allowed middle-time box onto a set containing Q_x.

This is actual multidimensional covering. Independent one-coordinate coverage alone would not have sufficed.

## MSM5. Measure distortion and the component constant

From MSM5--6, H is Lipschitz with
L_H=2R+sqrt(d)+2r sqrt(d).
For a Lipschitz map from R^d to R^d, an elementary cube covering gives
|H(A)|^*<=C_d L_H^d |A|                                             (MSM9)
for every Borel A, with a dimension-only C_d. To see this directly, cover A by cubes with total volume arbitrarily close to its outer measure. The image of a cube of side a is contained in a cube of side 2sqrt(d)L_H a. Sum these volumes and take the infimum. The same estimate holds for the restriction to the middle-time box, by a cover inside its ambient domain or by coordinatewise Lipschitz extension.

For any Borel E subset Q_x, its preimage in the middle-time box has image containing E by MSM8. Therefore
|{tau:H(tau) in E}|>=|E|/(C_d L_H^d).                               (MSM10)

For a Borel phase set F subset Q, apply this to the spatial section F_z. Integrate first the d middle times, then z, then the n nuisance-mark unit balls, and the 2d nuisance time bands. All bands have length Delta/24. Finally average over G, whose probability is at least 1/2 and which is independent of the finite channel. MSM4 yields
P((X_T,V_T) in F)
 >= [exp(-lambda0 T) a0^(3d) omega_d^(3d-1) (Delta/24)^(2d)
          /(2 C_d L_H^d)] |F|.                                    (MSM11)
The bracket is a positive structural choice of c_Q and proves MSM1.

For the elementary volume estimate one can take any sufficiently large C_d; its sharp value is irrelevant. There is no inverse random Jacobian or differentiability of the coefficient field in this proof.

## MSM6. Uniform positive-time occupation and limitations

If T ranges over a compact positive interval [T_a,T_b], choose all constants using T_a for band separations and T_b for path and error bounds. Time shifts preserve the deterministic row bounds. Thus the same component gives
integral_(T_a)^(T_b) E A(t,X_t,V_t)dt
 >=c integral_(T_a)^(T_b) integral_Q A(t,y,z)dy dz dt
for every nonnegative Borel A.

In particular the proof handles different deterministic velocity-only transports and different deterministic time/mark dependent even rows with the same parameters, against complementary sources on a common rectangle. It uses their actual separate laws and does not take an uncontrolled spatial-feedback supremum.

The two essential restrictions are explicit:
1. The residual law is independent of the injected channel marks and times. A state- or history-dependent original row does not satisfy that property after a simple floor extraction.
2. The transport is independent of physical position. Spatial dependence changes later transport values when a switching time moves, so MSM5's uniform distortion estimate no longer follows from |g-v|<=r.

The theorem is global. A use in a local PDE must additionally keep the selected paths inside its equation region or pay the stopped boundary. No target resolution is inferred.
