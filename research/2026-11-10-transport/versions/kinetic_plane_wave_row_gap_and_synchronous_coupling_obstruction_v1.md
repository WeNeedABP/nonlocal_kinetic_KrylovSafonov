# Exact kinetic plane waves leave an infinite small-mark synchronization gap

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **KPG**.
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

## 1. An exact bounded original solution

Fix d=1, \(0<\sigma<2\), a fixed T>0, and normalize
\[
 L_1\cos(\eta v)=-\kappa|\eta|^\sigma\cos(\eta v),
 \qquad \kappa>0 .
\]
Choose original bounds \((\lambda,\Lambda)=(1,4)\), so k*=1 is
admissible. For N>=1 put
\[
 \eta_N(t)=N(1+T-t),\qquad
 \phi_N(t,x,v)=Nx+\eta_N(t)v,
\]
\[
 A_{\alpha,N}(t)={\alpha^2\over N^2}
   \exp\!\left[-\kappa\int_t^T|\eta_N(s)|^\sigma\,ds\right],
\quad
 W_{\alpha,N}(t,x,v)={2\alpha^2\over N^2}
                         -A_{\alpha,N}(t)\cos\phi_N(t,x,v).
 \tag{KPG1}
\]
Since \(\eta_N'=-N\), the kinetic transport of phi_N is zero.
Also \(A'=\kappa|\eta_N|^\sigma A\). Direct substitution gives
\[
 TW_{\alpha,N}+L_1W_{\alpha,N}=0
             \quad\hbox{at EVERY phase point, for }0\le t\le T.
 \tag{KPG2}
\]
For small alpha,
\[
 {\alpha^2\over N^2}\le W_{\alpha,N}
       \le {3\alpha^2\over N^2}<1/2 .
 \tag{KPG3}
\]
Thus H=min(W,1-W)=W and the immutable native bit can be I=0.

The full velocity second differences are
\[
 \delta_w^2W=2A_{\alpha,N}\cos\phi_N\,
                         (1-\cos(\eta_Nw)).
\]
Consequently
\[
 {\cal A}_W+|TW|\le C_T\alpha^2N^{\sigma-2},
 \quad
 \int|\Delta_wW|^2q\,d\nu
          \le C_T\alpha^4N^{\sigma-4}                \tag{KPG4}
\]
for every uniformly upper-bounded original row q.
The full stable tail is included in both integrals; scaling
\(\int(1-\cos(\eta w))\,d\nu=\kappa|\eta|^\sigma\)
and the corresponding squared-increment bound prove them.
Because sigma<2, these bounds are uniformly O(alpha^2) and
O(alpha^4) for N>=1. All phase and receiver bit errors are at
most \(3\alpha^2/N^2\), pointwise.

These assertions hold on a whole fixed PDE interval, not just
at one initial jet. A compact-classical-prelimit version is
obtained by cutting W off outside growing phase boxes while
leaving it unchanged on twice the original box. The residual
inside is only the full velocity-tail error
\(O(\alpha^2N^{-2}R_j^{-\sigma})\to0\); the transport cutoff
is constant there. All local computations below survive.

## 2. A uniform row gap at close positions and equal velocities

The exact CPB folded selector for this W is
\[
 q^{fold}
 ={5\over2}-2\psi\!\left(
    {\delta_w^2W\over \alpha^2(1+t)^{-2}\min(w^2,1)}
                \right),\qquad
 \psi(a)={a\over\sqrt{1+a^2}} .
 \tag{KPG5}
\]
It is one common continuous-phase, increment-even row with
\(1/2\le q^{fold}\le9/2\), independent of the initial bit.

Choose a structural c_T>0 sufficiently small that
\[
 c_T\le T/2,\qquad
 \kappa(1+T)^\sigma c_T\le\log2 .
\]
For
\[
 T-c_TN^{-\sigma}\le t\le T
\]
one has
\[
 {A_{\alpha,N}(t)\eta_N(t)^2\over\alpha^2}\ge1/2 .
 \tag{KPG6}
\]
Let epsilon_0>0 be fixed and small enough that
\(2\epsilon_0\le\pi/6\). Define two fixed open phase boxes
\[
 {\cal O}_{i,N}
 =\{\,|Nx-i\pi|<\epsilon_0,\
                |Nv|<\epsilon_0/(1+T)\,\},\qquad i=0,1.
 \tag{KPG7}
\]
For z in O_0,N, cos(phi_N)>=sqrt(3)/2; for z in O_1,N,
cos(phi_N)<=-sqrt(3)/2 throughout the displayed late interval.

Set \(r_N=[N(1+T)]^{-1}\). For \(0<|w|\le r_N\),
\(|\eta_Nw|\le1\) and
\(2(1-\cos z)/z^2\ge11/12\) for |z|<=1.
Combining with KPG6 gives absolute selector arguments at least
1/4, with opposite signs in the two boxes. Therefore
\[
 q^{fold}(t,z_1,w)-q^{fold}(t,z_0,w)
                         \ge {4\over\sqrt{17}},
 \quad z_i\in{\cal O}_{i,N},\quad0<|w|\le r_N.
 \tag{KPG8}
\]

Allow each component an arbitrary predictable RRP perturbation
\(b_i\), \(|b_i|\le\lambda/4=1/4\), for which an actual coupling
realization is supplied. The perturbed marginal rows still obey
\[
 q^1(t,w)-q^0(t,w)\ge
 \gamma:={4\over\sqrt{17}}-{1\over2}>0
 \tag{KPG9}
\]
while their states lie in the two boxes. The center states
\[
 z_0=(0,0),\qquad z_1=(\pi/N,0)
\]
have equal velocities and position distance pi/N tending to zero.
Thus no uniform phase modulus of the folded row follows from
the original equation, near-bit error, or KPG4.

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

Start at the two center states at a time strictly inside the
late interval, for example
\[
 t_0=T-\tfrac12c_TN^{-\sigma}.
\]
There is a positive remaining time window. Let tau_loc be the
first exit of either state from its box, capped by T-t_0.
Right continuity gives tau_loc>0 almost surely.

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
- a positive remaining physical-time window for the local coupling test.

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
