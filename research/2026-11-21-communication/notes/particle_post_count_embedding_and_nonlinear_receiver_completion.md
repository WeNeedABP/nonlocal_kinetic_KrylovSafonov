# PCE36 — Post-count embedding and an unthinned nonlinear receiver completion

21 November 2026 UTC. Author: `/root/height_particles`.
**Actual-law auxiliary theorem; independent audit requested.**

A uniform conditional future-count bound pays every sublinear power of
the TRUE post-height without thinning by its sending height. The one
possible count at the first height crossing is essential. This gives a
nonlinear, globally defined true-receiver completion for every fixed
coefficient eta, without a native spatial gate. Its source pays the
power of the completed receiving height; it does not pay its full first
power as NGP does. The two constructions must not be conflated.

## 1. Abstract actual count and height

Let N be a simple adapted counting process on a fixed finite strip
[s0,T], on a usual filtration, and assume for every honest stopping time
S in the strip that

    E[N_T-N_S|F_S]<=K.                               (P1)

The interval excludes a possible mark at S. K is deterministic. Then N
has finitely many points almost surely. The intended N is DCP/PMR's
actual base receiving count, with its independent auxiliary uniforms,
but NO additional height or spatial thinning. The physical laws and
their full rows are unchanged. The required legal receiving scope is
the same as for that base count.

Let H>=0 be the original actual finite cadlag height with source at most
A>=0, and put

    Z_t=1+H_t+A(T-t).

On original finite-mean components Z is a nonnegative supermartingale.
The usual conditional/localized interpretation is used if only an
entrance sublinear moment is assumed. Independent auxiliary marking
preserves this supermartingale and P1 in the marked filtration.

For an original-adapted optional Y>=0 define

    (Kop Y)_t=E_t sum_(t<s<=T, counted)Y_s.           (P2)

Current acceptance coins do not change an original-adapted post-value.
The original-adapted version of Kop is obtained by averaging all
auxiliary marks on the complete original path, as in SRP v2. Every
conditional claim below also holds at marked stopping times in the
enlarged filtration. In particular no receiving-law selection bias is
removed by notation.

## 2. The post-value weak-L1 count estimate

For every honest starting stop S and every level r>0,

    E_S sum_(S<s<=T, counted)1_(Z_s>r)
                    <=(1+K) min(1,Z_S/r).            (P3)

Proof. Let tau_r be the first time on [S,T] at which Z exceeds r,
with the no-hit value infinity. An equivalent standard open-set hitting
construction, followed by thresholds tending to r, gives the same
inequality if the infimum value itself equals r. All counted marks
whose post-height exceeds r lie at or after this first hit. There is
AT MOST ONE counted mark at the hit, since N is simple. Conditional P1
at tau_r bounds the expected subsequent count by K. Consequently the
left side of P3 is at most

    (1+K)P_S(sup_(S<=t<=T) Z_t>r).

Conditional Doob weak-L1 bounds this probability by min(1,Z_S/r).
This includes a true height overshoot at the counted crossing jump.
No equality between pre-height and post-height, nor any finite first
moment of sup Z, is assumed.

For every increasing absolutely continuous phi on [0,infinity) with
phi(0)=0, conditional layer cake now gives

    Kop phi(Z)_S <=(1+K) I_phi(Z_S),
    I_phi(x)=phi(x)+x int_x^infinity phi'(r)/r dr,     (P4)

whenever the right side is finite. For 0<b<1 this is

    Kop Z^b <=C_b Z^b,
    C_b=(1+K)/(1-b).                                 (P5)

The argument is a receiving-count counterpart of DSP's continuous-clock
Carleson estimate, with the additional crossing atom 1. It is valid for
the terminal singular diagonal rate because P1, rather than a pointwise
bounded rate, is the input.

## 3. One nonlinear completion for every eta

Fix 0<b<1 and eta>=0. Seek the ORIGINAL-adapted optional potential

    P=Kop (1+H+eta P)^b.                             (P6)

This is a nonlinear future-receiver equation. Every power is applied to
the actual post-value of the same completed process. We construct it
on the whole terminal strip, with no concatenated resets.

Choose a deterministic C sufficiently large that

    C>=C_b[1+(eta C)^b].                             (P7)

For example it suffices to take C at least both 2C_b and
(2C_b eta^b)^(1/(1-b)). If 0<=P<=C Z^b, concavity and Z>=1 give

    (1+H+eta P)^b
       <=(Z+eta C Z^b)^b
       <=Z^b+(eta C)^b Z^(b^2)
       <=[1+(eta C)^b]Z^b.

By P5 and P7 the right side of P6 is again at most C Z^b.
Start P^(0)=0 and iterate the right side of P6. The iterates increase
and are bounded by C Z^b. Conditional monotone convergence yields a
finite optional limit P satisfying P6 at all bounded stopping times.

Here is the cadlag/class-D passage explicitly. Each iterate is the
ordinary conditional potential of its integrable total counted reward
on bounded initial components. The limiting total reward

    C_T^*=sum_(s0<s<=T, counted)(1+H_s+eta P_s)^b

is integrable by the preceding bound and P5. Its conditional potential
E_t C_T^*-C_t^* has a cadlag version, and conditional monotone convergence
at every bounded stopping time identifies it with the optional limit.
The optional section theorem gives indistinguishability. Thus the
receiving values in the limiting reward are the true post-values of
this cadlag P, including counted jump times.

Assume E Z_(s0)^b<infinity. Conditional Doob weak-L1 gives
E sup Z^b<=E Z_(s0)^b/(1-b), so C Z^b is dominated by an integrable
random variable on this strip. Therefore the limiting P is class D,
and the same construction extends from the initial components with

    0<=P_t<=C Z_t^b,
    P_T=0.                                          (P8)

The conditional potential is first defined through the marked reward;
averaging the independent marks on the original path shows all iterates
and their limit remain original-adapted. Thus P does not depend on a
particular current auxiliary acceptance bit.

## 4. Uniqueness in the deterministic power-growth class

Suppose P and Q solve P6 with deterministic bounds C_P Z^b and C_Q Z^b.
Let P0=Kop(1+H)^b. Positivity gives P,Q>=P0. Since on the fixed strip
Z<=[1+A(T-s0)](1+H), and Z^b<=Z, the growth bound implies

    P=Kop(1+H+eta P)^b<=C'_P P0,
    Q<=C'_Q P0.                                     (P9)

Hence P<=c Q for some finite deterministic c>=1, including the region
P0=0 where both processes vanish. Monotonicity and homogeneity give

    P<=Kop[c(1+H+eta Q)]^b=c^b Q.

Iteration replaces c by c^(b^n), which tends to one. Thus P<=Q;
the reverse comparison proves uniqueness. This argument does not use a
small-norm linear resolvent for the unthinned count.

## 5. Exact completed source and original physical receivers

Let B be the predictable compensator density of the true counted
reward (1+H_post+eta P_post)^b. In the original DCP/PMR channel this is

    B_t=j_t int rho_t(u)
           E[(1+H_post+eta P_post)^b|F_(t-),u]du,    (P10)

summed over channels when there are two. The same source may be stopped
or legally restricted only as in its original base count. With

    U=H+eta P,

P6 and its potential version prove

    dP=dM-B dt,
    U>=H,   U_T=H_T,
    dU<=(A-eta B)dt+d(local martingale),
    B_t=actual receiving rate of (1+U_post)^b.       (P11)

All original decreasing terms, singular vertical terms, and true exit
values remain. The full original physical receiving row is still used
in every subsequent product remainder. In particular P11 is NOT a
subtraction of a non-even physical row, nor a claim that an auxiliary
process has the original law.

The entrance distortion is sublinear:

    H<=U<=H+eta C[1+H+A(T-t)]^b
           <=(1+delta)H+C_(eta,b,delta)              (P12)

for every fixed delta>0. The constants can grow with eta; they cannot
be ignored in a comparison with a coarse weighted value.

## 6. The unthinned pair source preserves the companion baseline

Use PMR's actual pair, so H=S=H_0+H_1 and A is replaced by 2A.
The base count includes its two genuine midpoint receiving channels,
each with rate j and the SAME rho. Let Y_i be the true own post-height
when parent i receives velocity u. The original post-total heights are
Y_0+H_1 and H_0+Y_1. Completed U_post is at least each such original
post-total height. Under a common-u coupling, EGB gives

    Y_0+Y_1>=L_native(D).

For x,y>=0, x^b+y^b>=(x+y)^b. Applying this before expectation proves

    B_t>=j_t E_rho[(1+Y_0+H_1)^b+(1+H_0+Y_1)^b]
         >=j_t [2+S_t+L_native(D_t)]^b
         >=j_t(1+S_t)^b.                             (P13)

There is no sending-height thinning and no native spatial gate in this
construction. The common receivers and original trace still have to be
legal. If the exact source is legally cut off, the same cutoff remains
in P13. The last weaker lower bound uses only the unchanged companion
baseline and positivity, whereas the middle expression retains the
native receiver geometry.

## 7. What this does and does not improve

PCE provides an unthinned all-eta completion of a receiving POWER.
NGP provides a height-thinned, native-gated all-eta completion of the
FULL receiving height. Each retains its own true post-values and has
sublinear entrance distortion. Neither result can be substituted for
the other in a later scalar receiving conjugate without changing that
conjugate explicitly.

The power source floor in P13 can replace the corresponding floor in
TEX without a spatial gate. Its far relative-velocity rate loss remains,
as does the distinction between a small absolute copy tail and the same
normalized current. No spatial-overlap or target regularity conclusion
is claimed.

## Exact antecedents and limited prior check

* DCP36, `particle_fixed_centre_diagonal_receiving_clock_and_potential.md`,
  `0aaec6250a661941ad25659646083c50f81902da`, and PMR36,
  `particle_pair_height_midpoint_receiver_source.md`,
  `696e3cf6b250f9253415e7c236845b269fcbb450`, supply the conditional
  base-count bound and actual channel legality.
* DSP36, `particle_diagonal_clock_sublinear_height_potential.md`,
  `297d6fd67064cc6734f4d5273e20cdb1598a88f1`, supplies the continuous
  pre-value clock analogue, which was re-read completely.
* SRP36 v2, `direct_self_completed_receiver_potential.md`,
  `39e9e09b630260025d87780473b27827a26996c5`, supplies the exact
  original/marked adaptation convention and true receiver bookkeeping.
* RHT35, `../../2026-11-20-duality-contact/notes/original_annular_receiving_height_weak_l1.md`,
  `6a98126e77b478a1beadaa36677060c8c5c270ba`, was fetched and read
  completely. It already proves receiving weak-L1 and subunit moments
  for finite stable mark channels with a bounded rate. The new P3 uses
  a conditional future-count norm, includes the possible crossing mark,
  and applies to the terminal singular rate. The nonlinear fixed point
  P6 is separate from that earlier finite-channel conclusion.
* NGP36, `particle_native_gated_power_receiver_completion.md`,
  `f4ca351eff04e3d9ca67568e0ff95bce361fd708`, is a distinct linear
  full-height completion, not an antecedent of the nonlinear proof.

No broad archive-novelty claim or additional external theorem is made.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
