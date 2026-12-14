# Exact partition does not supply the proposed strengthened local metric

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **PLM38**, version 1.
Status: proved static local-metric obstruction; independent audit requested.
It does not refute the finite-shift two-slot reserve, any native history,
or the original PDE target.

## 1. The precise shortcut excluded

The source-response obstruction of QRH37 survives even if the two
native features partition the original prior exactly, with no gray
mass. The full finite-shift receiving square remains capable of
paying a stronger nonlocal reserve. The calculation below distinguishes
these two statements quantitatively.

Use QSE37, blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`, QRH37,
blob `862284cea9f73b665837f936cc8092a7d61199ae`, and the exact
two-atom calibration MRS37, blob
`63f163affbac696f8a199e5fdafab0bc5359dc3a`. These source files are
in `research/2026-11-23-selected-repair/notes/`. RGCQ37, blob
`1c9ab550fb44ec6a7dcb3c9937390c460f2f4ed1`, proves that this same
family has a positive finite-shift Gaussian completion at the scale
needed by the stronger nonlocal proposal.

Fix a phase displacement a with a nonzero component perpendicular
to the unit physical direction L and delta=a.L nonzero. Let

    Gamma=p I,  k=p^(-a0),  1/2<a0<1,
    epsilon=1/k,  mu=epsilon delta_0+(1-epsilon)delta_a.

The symbol a0 is the fixed growth exponent; a is the phase vector.
Take v_0=1, v_1=0 in a physical neighborhood of the rare source 0,
and v_0=0, v_1=1 in a physical neighborhood of the common source a.
The two physical sheets are separated, so smooth disjoint features
with these plateaus and true far collars exist. In particular

    v_0^2+v_1^2=1   mu-almost everywhere,
    Dv_i=D^2v_i=0 at both source atoms,

where D=L.grad. No exact native temporal history is asserted.

Let H_Q be the second derivative at h=0 of the full integrated
physical completion sum_i int P_(Q,i)(z,hL)mu(dz), using the
actual canonical receiving source s_i(z+hL). The result is

    0<=H_Q<=C[1+1/(pk)],
    V_Q>=c0/p,
    H_Q/(pk V_Q) ->0.                                (1)

Constants depend only on the fixed displacement and not on p,k.

Thus no uniform local inequality

    H_Q+C_E k sum_i int |Dv_i|^2dmu
                   >=c1 pk V_Q-C2 p kappa^2 mu(1)     (2)

can hold on all these exactly partitioned static data, for fixed
c1>0 and finite C_E,C2. Here kappa^2=1/p, so the right-hand
error is only a fixed constant while pk V_Q grows proportionally
to k. This is a local statement; the stable orders in the original
target remain strictly below two.

## 2. Exact two-source formulas

Write w_0=epsilon, w_1=1-epsilon, K_i=K_(pI)(.-z_i),
P=w_0K_0+w_1K_1, and theta_i=w_iK_i/P. Define

    A_i=int P theta_i^p,
    s_i=k w_i/(A_i+k w_i),
    N_i=s_i^2 A_i,
    chi_i=A_i/w_i,
    R_i=s_i^(2/p)theta_i.

The amplitude formula is the exact scalar QSE optimizer because
each color has only one original nonzero source. At the active
source of slot i, its Euler output measure and conditional law are

    M_i(dy)=P(y)R_i(y)^pdy,
    rho_i=M_i/N_i.

For every i,j the elementary bound theta_i^p<=1 gives

    int theta_j dM_i
      =s_i^2 int w_jK_j theta_i^p <=s_i^2 w_j.        (3)

The physical scores are exactly

    g_0=DlogR_0=-(delta/p)theta_1,
    g_1=DlogR_1=(delta/p)theta_0.                     (4)

In particular

    V_i=p(1-p)int g_i^2 dM_i.

The known affinity estimate of MRS gives A_0->D0, where
D0=exp(-|a|^2/2)>0, hence s_0->1/(1+D0) and
N_0->D0/(1+D0)^2. Also (3) gives

    int theta_1^2 dM_0
      >=N_0-2int theta_0 dM_0
      >=N_0-2s_0^2 epsilon.

Therefore V_0>=c0/p for all sufficiently small p. This proves
the needed Fisher lower bound directly once the scalar affinity
limit is known; no new passage through uncontrolled Gaussian tails
is used.

## 3. Exact local variance/response decomposition

Since the native v_i are constant on the receiving plateaus, the
exact canonical response equation is the minimizer in QRH with
receiver penalty K=k. Its local integrated Hessian for slot i is

    H_i=V_i
       -[2chi_i/(k+(m-1)chi_i)]N_i(DlogB_i)^2,
    m=2/p.

Gaussian differentiation gives DlogB_i=(p-1)E_(rho_i)g_i.
Decomposing the second moment into variance plus squared mean and
using m-1=(2-p)/p therefore gives the exact nonnegative identity

    H_i=p(1-p)N_i Var_(rho_i)(g_i)
       +p(1-p)N_i [(k+chi_i)/(k+(m-1)chi_i)]
                                      |E_(rho_i)g_i|^2. (5)

The full QSE Hessian is H_Q=c(H_0+H_1), with c=(k+1)/k<=2.

For the rare slot, Var(theta_1)=Var(theta_0)<=E theta_0.
Equations (3)--(4) imply

    p(1-p)N_0 Var_(rho_0)(g_0)
                         <=delta^2 s_0^2 epsilon/p.  (6)

Its response ratio is chi_0=k A_0. Since A_0 is bounded below
by a fixed positive constant for small p,

    (k+chi_0)/(k+(m-1)chi_0)<=C p.                   (7)

Moreover V_0<=delta^2 N_0/p<=C/p, because N_0<=A_0<=1.
The mean part of (5) is thus at most C, by (7).

For the common slot, its entire nonnegative Hessian is at most V_1.
Again (3)--(4), theta_0^2<=theta_0, and s_1<=1 give

    0<=H_1<=V_1<=delta^2 s_1^2 epsilon/p<=C/(pk).    (8)

Combining (6)--(8) proves H_Q<=C[1+1/(pk)]. Since V_Q=c(V_0+V_1)
is at least c0/p,

    H_Q/(pk V_Q)
                 <=C[1/k+1/(pk^2)] ->0             (9)

when k=p^(-a0) with a0>1/2. This proves (1) and contradicts
the putative local bound (2), whose native derivative term vanishes.

## 4. Why this does not contradict the finite-shift route

RGCQ evaluates the literal two-slot physical completion under
W=T/sqrt(k), with T a fixed centered physical Gaussian. Its limit
is positive, namely delta^2 Var(T)/8 in the stated one-direction
calibration. This is the Gaussian mark variance b/(pk kappa^2)
of the enhanced proposal because kappa^2=1/p.

The local expansion at h=0 is not uniform on this moving scale.
Small amounts of tilted rare mass produce a large positive
complementary receiving response at finite shifts, even though
the integrated Hessian at the exact source point is o(k).
Thus a proof must retain a finite-shift or multiscale argument;
integrating only a pointwise pk-strengthened Hessian cannot supply it.

The same local obstruction applies to any proposed N>=3 feature
theorem that contains these two-slot configurations (a zero additional
slot does not change the formulas). It imposes no obstruction on a
genuinely finite-shift theorem for exactly square-partitioned features.
