# Exact kinetic plane waves leave an infinite small-mark synchronization gap

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **KPG**, version 2.
Version 1 is preserved at
`versions/kinetic_plane_wave_row_gap_and_synchronous_coupling_obstruction_v1.md`
with exact blob `5361cb8cb6d42daac61218b2e717b27681f9f5b9`.
This version replaces its shrinking late-time test interval by an
exact diagonal with fixed positive remaining time and future buffer.
Status: exact original-PDE coupling-stage diagnostic; independent audit
requested. This is a single-bit example, not a target counterexample.

RRP permits a controlled family of actual rows around the folded
selector, and PFA permits finite concatenation with one global budget.
Neither statement implies that two close phase states have close
rows. The example below retains the original pointwise equation on
a fixed interval and has arbitrarily small native field work, while
two states with IDENTICAL velocity and arbitrarily close positions
have a structural mismatch at every sufficiently small mark.

This rules out a synchronous constant-velocity-difference flight leg
for coadapted couplings in those neighborhoods. It does not rule out
other couplings or the desired native communication theorem.

## 1. An exact bounded original solution with a fixed future buffer

Fix d=1, \(0<\sigma<2\), and structural times
\[
 0<t_0<T<T_* .
\]
Normalize
\[
 L_1\cos(\eta v)=-\kappa|\eta|^\sigma\cos(\eta v),
 \qquad \kappa>0 .
\]
Choose original bounds \((\lambda,\Lambda)=(1,4)\), so k*=1 is
admissible. For N>=1 put
\[
 \eta_N(t)=N(1+T_*-t),\qquad
 \phi_N(t,x,v)=Nx+\eta_N(t)v,
\]
\[
 C_*=\kappa\int_{t_0}^{T_*}(1+T_*-s)^\sigma\,ds>0,\qquad
 \alpha_N=\exp(-2C_*N^\sigma),
\]
\[
 A_N(t)={\alpha_N^2\over N^2}
       \exp\!\left[\kappa\int_{t_0}^{t}|\eta_N(s)|^\sigma\,ds\right],
 \qquad
 A_{\max,N}={\alpha_N^{3/2}\over N^2},
\]
\[
 W_N(t,x,v)=2A_{\max,N}-A_N(t)\cos\phi_N(t,x,v).
 \tag{KPG1}
\]
Here \(A_N(T_*)=A_{\max,N}\), since
\(\exp(C_*N^\sigma)=\alpha_N^{-1/2}\); in particular
\(0<A_N(t)\le A_{\max,N}\) on the WHOLE interval [0,T_*].

Since \(\eta_N'=-N\), the kinetic transport of phi_N is zero.
Also \(A_N'=\kappa|\eta_N|^\sigma A_N\). Direct substitution gives
\[
 TW_N+L_1W_N=0
       \quad\hbox{at EVERY phase point, for }0\le t\le T_*.
 \tag{KPG2}
\]
For large N,
\[
 A_{\max,N}\le W_N\le3A_{\max,N}<1/2 .
 \tag{KPG3}
\]
Thus H=min(W,1-W)=W and the immutable native bit can be I=0.

The full velocity second differences are
\[
 \delta_w^2W_N=2A_N\cos\phi_N\,(1-\cos(\eta_Nw)).
\]
Consequently
\[
 {\cal A}_{W_N}+|TW_N|
       \le C_{T_*}\alpha_N^{3/2}N^{\sigma-2}=o(\alpha_N),
\]
\[
 \int|\Delta_wW_N|^2q\,d\nu
       \le C_{T_*}\alpha_N^3N^{\sigma-4}
       =o(\alpha_N^2) .                            \tag{KPG4}
\]
These estimates hold for every uniformly upper-bounded original
row q. The full stable tail is included in both integrals; scaling
\(\int(1-\cos(\eta w))\,d\nu=\kappa|\eta|^\sigma\)
and the corresponding squared-increment bound prove them.
Because sigma<2, the displayed powers of N do not spoil either
smallness statement. All phase and receiver bit errors are at
most \(3\alpha_N^{3/2}/N^2=o(\alpha_N)\), pointwise.

The original pointwise equation and these bounds hold on a
fixed PDE interval with strict future buffer T_*-T>0 beyond
the coupling interval [t_0,T]. The small parameter alpha_N is
chosen diagonally with N; it is the SAME parameter used in
the folded regularization below. No estimate assumes N fixed
as alpha_N tends to zero.

A compact-classical-prelimit version is obtained by cutting
W_N off outside growing phase boxes while leaving it unchanged
on twice the original box. For each fixed N, the residual
inside is only the full velocity-tail error
\(O(A_{\max,N}R_j^{-\sigma})\to0\); the transport cutoff is
constant there. Take the classical limit j first, and then N.
All local computations below survive.

## 2. A uniform row gap throughout a fixed coupling interval

The exact CPB folded selector for this W is
\[
 q^{fold}
 ={5\over2}-2\psi\!\left(
    {\delta_w^2W_N\over \alpha_N^2(1+t)^{-2}\min(w^2,1)}
                \right),\qquad
 \psi(a)={a\over\sqrt{1+a^2}} .
 \tag{KPG5}
\]
It is one common continuous-phase, increment-even row with
\(1/2\le q^{fold}\le9/2\), independent of the initial bit.

For EVERY \(t\in[t_0,T]\),
\[
 {A_N(t)\eta_N(t)^2\over\alpha_N^2}
  =(1+T_*-t)^2
       \exp\!\left[\kappa\int_{t_0}^t|\eta_N(s)|^\sigma\,ds\right]
  \ge1 .                                             \tag{KPG6}
\]
This is a structural positive-length interval, with structural
positive time remaining and a strict future PDE buffer.

Let epsilon_0>0 be fixed and small enough that
\(2\epsilon_0\le\pi/6\). Define two fixed open phase boxes
\[
 {\cal O}_{i,N}
 =\{\,|Nx-i\pi|<\epsilon_0,\
                |Nv|<\epsilon_0/(1+T_*)\,\},\qquad i=0,1.
 \tag{KPG7}
\]
For z in O_0,N, cos(phi_N)>=sqrt(3)/2; for z in O_1,N,
cos(phi_N)<=-sqrt(3)/2 throughout [t_0,T].

Set \(r_N=[N(1+T_*)]^{-1}\). For \(0<|w|\le r_N\),
\(|\eta_Nw|\le1\) and
\(2(1-\cos z)/z^2\ge11/12\) for |z|<=1.
Combining with KPG6 gives absolute selector arguments at least
1/4 (in fact a larger structural constant), with opposite signs
in the two boxes. Therefore
\[
 q^{fold}(t,z_1,w)-q^{fold}(t,z_0,w)
                         \ge {4\over\sqrt{17}},
 \quad z_i\in{\cal O}_{i,N},\quad0<|w|\le r_N,
 \quad t\in[t_0,T].                                  \tag{KPG8}
\]

Allow each component an arbitrary predictable RRP perturbation
\(b_i\), \(|b_i|\le\lambda/4=1/4\), for which an actual coupling
realization is supplied. The perturbed marginal rows still obey
\[
 q^1(t,w)-q^0(t,w)\ge
 \gamma:={4\over\sqrt{17}}-{1\over2}>0                \tag{KPG9}
\]
while their states lie in the two boxes. The center states
\[
 z_0=(0,0),\qquad z_1=(\pi/N,0)
\]
have equal velocities and position distance pi/N tending to zero.
Thus no uniform phase modulus of the folded row follows from
the original equation, near-bit error, KPG4, or the presence
of a fixed future PDE interval.

## 3. What a successful synchronous leg would require

If two instantaneous original even rows differ by at most lambda/2
uniformly in w, the algebraic controls
\[
 b_0=(q^1-q^0)/2,\qquad b_1=(q^0-q^1)/2
\]
are within RRP's lambda/4 radius and equalize the two rows.
This is the legitimate coefficient condition for a synchronous
increment stage. An actual pair construction and persistence of
that condition must still be proved.

KPG9 instead leaves a strictly positive small-mark gap after
EVERY admissible such perturbation. Switching controls more
often cannot change KPG9: it is an instantaneous bound on their
total values, not a per-switch allowance.

## 4. Infinite unmatched intensity forbids a constant-difference flight

Here “coadapted” means that, in the common coupling filtration,
the two marginal jump compensators are the specified
\(q^i_t(w)\nu(dw)dt\). No claim is made for arbitrary anticipative
couplings whose individual compensators change in that filtration.

Start at the two center states at the fixed time t_0.
The remaining time T-t_0>0 and the future PDE buffer T_*-T>0
are independent of N. Let tau_loc be the first exit of either
state from its box, capped by T-t_0. Right continuity gives
tau_loc>0 almost surely; no uniform lower bound on this
state-neighborhood exit time is asserted.

For \(0<r<r_N\), consider joint jumps whose component-1 increment
lies in \(r<|w|\le r_N\) and whose two increments are unequal.
The common diagonal jump measure is bounded above by EACH
marginal measure. KPG9 therefore forces the predictable rate
of these non-diagonal jumps to be at least
\[
 \gamma\int_{r<|w|\le r_N}\nu(dw)
             =:c_r\longrightarrow\infty
                    \quad\hbox{as }r\downarrow0              \tag{KPG10}
\]
while both states remain in their boxes. This truncated count
has finite rate for each r, since its component-1 marginal
annulus has finite mass.

A bounded-clock localization or the usual no-event survival
inequality gives, for every fixed h>0 within the remaining
time window,
\[
 P(\hbox{no such non-diagonal jump up to }h,\
                         \tau_{loc}>h)\le e^{-c_rh}.
 \tag{KPG11}
\]
Indeed the killing hazard is at least c_r before tau_loc;
dropping paths that have exited can only decrease survival.

If \(V^1-V^0\) were constant throughout [t_0,t_0+h], there
could be no non-diagonal jump in that interval. Send r to
zero in KPG11. It follows that
\[
 P(V^1-V^0\hbox{ is constant on }[t_0,t_0+h],\
                                   \tau_{loc}>h)=0 .
 \tag{KPG12}
\]
Taking a countable sequence of positive h tending to zero,
and using tau_loc>0, excludes even a random positive initial
flight duration on which the velocity difference stays
constant. The same reasoning excludes any prescribed
continuous velocity-difference path on such an interval,
because a non-diagonal jump breaks it.

This conclusion retains every original small jump. Removing
the infinite residual activity, or conditioning on its absence,
would invalidate the argument and would not be an admissible
coupling step. The obstruction does not say that the two
velocities cannot coincide at a single random instant.

## 5. Scope and consequence for native controlled coupling

The example has:

- the full exact original pointwise kinetic equation on a fixed interval;
- bounded smooth fields with one near-zero bit and vanishing full work;
- one common folded row and every structural RRP perturbation;
- arbitrarily close phase centers with equal velocities;
- a structural positive remaining physical-time window and strict future PDE buffer.

It does NOT have the nontrivial two-anchor oscillation. It is
therefore not a counterexample to the authoritative Holder
estimate or to a coupling argument using that missing premise.

What it rules out is the particular inference that cheap native
field work plus the pointwise equation supplies coefficient
synchronization for nearby reset descendants. A controlled
coupling must either prove its row-closeness condition on the
states it actually uses, or retain and analyze the unmatched
infinite small-jump activity. RRP's finite concatenation and
PFA's paid filtered controls do not by themselves supply that
missing condition.

Exact research sources:
CPB9c264371414cff9e6206dfe9c9abb6c36147c00d;
RRPv2af4902ae2fb3a7182a5275638cf8fa503bb8298c and audit
2bc2ff726f8528f99720c5a74737627548100c76;
PFAv2 36da1038718b26d65ff5dad1977973196bf6fbf5 and audit
86d374c3cfbb9d0d9a2f898f46af47c1a2add81b.

Written through the functioning GitHub connector. No local
numerical computation, successful coupling, or target closure
is claimed.
