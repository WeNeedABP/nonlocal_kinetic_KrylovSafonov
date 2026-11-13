# One kinetic encoding cohort and one harmonic field across a horizon strip

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **KEH**, version 1.
Status: proved auxiliary strengthening of KEC; independent audit requested.

Exact input: KEC v2 6ed6d26b89f73dc75b5c90474d4dc2bba45447f2.
This note removes a possible unnecessary limitation of that calibration:
its positive current survives integration over a fixed range of
observation horizons while the actual source, physical row and harmonic
field remain the SAME. The shrinking reward horizon and absence of
the native selected-profile/fixed future reward premises are unchanged.

## 1. Freeze the actual experiment before varying the observation horizon

Fix T_0>0 and use exactly KEC's original full row
q_e(v)=q_0[1+delta cos(v/e)], fixed Student initial velocity eta,
and a single product cohort
\[
 X_0=\pi T_0 e\,I,\qquad P(I=0)=P(I=1)=1/2.
\]
The source no longer depends on the varying observation horizon.
Let
\[
 {\cal T}=[3T_0/4,\,5T_0/4].
\]
For each T in this fixed interval observe the SAME actual trajectory
through
\[
 F_t^T=X_t+(T-t)V_t+e^2Z,\qquad D_t=V_t-Y,
\]
with the SAME auxiliary laws and fixed width e^2. Weight by
G_t^T=g(V_t)h(F_t^T), and let R_e^T(t) be its actual binary Brier risk.
Neither T nor the Gaussian is a new physical source or a row switch.

Set a_T(v)=g(v)h(Tv). On this fixed compact horizon interval,
all first and second envelope derivatives used in KEC9 are uniformly
bounded, and
\[
 \inf_{T\in{\cal T}}\int\eta(v)a_T(v)dv>0.
\]
Riemann--Lebesgue convergence in KEC10 is uniform here; for example
the first derivatives of eta a_T have uniformly bounded L1 norm.
The finite Fourier-mode generator estimate is uniform as well.
Thus one fixed small k>0 works for every T, and with t_e=k e^sigma,
\[
 \sup_{T\in{\cal T}}
 E[a_T(V_{t_e})\cos(V_{t_e}/e)]\le-c_*<0.               \tag{KEH1}
\]
The mass changes between 0 and t_e are o(1) uniformly in T.

Initially the colored observation kernels differ by the spatial shift
pi T_0 e. Changing the velocity integration variable by
pi T_0 e/T and using bounded logarithmic derivatives of eta g and rho
again gives posterior 1/2+O(e), uniformly in (F,D,T).
Hence R_e^T(0)=M_0^T/4+O(e^2), uniformly.

## 2. A shared-law observable detects the bit for every horizon

Put
\[
 \phi_T={\pi T_0\over T},\qquad
 S_e^T=\sin\!\left({F_{t_e}^T\over T e}-{\phi_T\over2}\right).
\]
This is a bounded function of the actual observation and its fixed
known horizon. Because
F_t^T=X_0+TV_t-J_t+e^2Z, the two colors give phases
A-\phi_T/2 and A+\phi_T/2, where
A=V_t/e-J_t/(T e)+eZ/T.

The two ground factors h differ by a spatial shift O(e). Replacing
them by h(TV_t), and using the SAME full-row J moment from KEC,
therefore yields
\[
 E[G_{t_e}^T(1-2I)S_e^T]
   =-\sin(\phi_T/2)\,
       E[a_T(V_{t_e})\cos(V_{t_e}/e)]+o(1),              \tag{KEH2}
\]
uniformly in T. On the chosen interval,
phi_T/2 belongs to [2pi/5,2pi/3], so its sine is bounded below
by a positive constant. KEC's conditional Cauchy--Schwarz argument
now gives
\[
 \inf_{T\in{\cal T}}
    [R_e^T(0)-R_e^T(t_e)]\ge c_0>0.                    \tag{KEH3}
\]
In particular integrating over this fixed horizon strip preserves
a fixed positive risk gap. It is not obtained by changing the
initial colors separately for each T.

## 3. The harmonic field is also fixed across the horizon strip

Use the SAME Student-natural row from KEC and choose once
\[
 \Theta_e(x,v)
   ={1-\cos((x-t_e v)/(T_0 e))\over2}.
\]
Its conditional value U_e on [0,t_e] is one deterministic SAME-row
harmonic field. It does not depend on T. Since its source positions
are exactly 0 and pi T_0 e, KEC19--21 apply unchanged:
\[
 \int_0^{t_e}E[G_t^T\Gamma_{Q_e^S}U_e]dt
   +\sup_{t<=t_e}E[G_t^T|U_e-I|]
       \le C e^{\sigma p}                              \tag{KEH4}
\]
uniformly in T. The domination is uniform because h<=1 and g/s is
bounded; the source and natural law are identical for every T.

For sigma>1 the spatial integrated-reward variant KEC6a may likewise
use theta_e(x)=(1-cos(x/(T_0e)))/2 and one weight supported in
[2t_e,3t_e]. It gives one shared U_e with error
C e^{p(sigma-1)}, independently of T.

Therefore averaging the local proposed bounded-clock-plus-harmonic-
energy inequality over a fixed observation-horizon strip does not
repair the contradiction in KEC22. The gap in KEH3 and the vanishing
right-side budgets KEH4 use one cohort, one coefficient row and one
harmonic field throughout.

## Exact limit of the conclusion

This is still a short physical interval after a single product birth.
Its reward time/window shrinks with e. It is not the complete native
first-source strip to fine face, and it does not impose the original
sharp normalized profile or GSM's selected-row relation. KEF's
separate fixed-future calculation shows why one cannot simply replace
this reward by the same sinusoidal decoder with a uniformly bounded
future averaging weight.

The useful additional conclusion is narrowly stated: a fixed
observation-horizon average, by itself, does not remove KEC's genuine
local covariance mechanism. Any native estimate must use additional
chronology, reward, selected-profile or source structure.
