# Audit of the uniform crossing restart without a velocity stop

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `root_uniform_crossing_restart_without_velocity_stop.md`,
Git blob `ef151b6dc274e24aa4acc1c7bd1acc4ced13b291`.
Result: **NO_GAP_FOUND** in UCR1--5, with BPT's actual full lower and
upper rows and its fixed exponent retained.

## Conditional source and the stopping order

BPT12 was reread in its exact source-moment form. Conditional maximal
moments below sigma pay the terminal W increment and, by integrating
W, the terminal position term. This gives UCR2 with source dependence
1+|W_S|^q+|D_S-z|^(q/(1+sigma)), for the SAME fixed BPT exponent
0<q<min(1,sigma). Reflection supplies the opposite crossing direction.
It neither assumes a uniform bound at an arbitrary unbounded source
nor uses a future survival event inside an original compensator.

At a surviving level visit with w=W_S and b=|w|>1, right continuity
puts the first b/2 velocity-change time H strictly after S. Until H,
W has the strict sign of w and magnitude between b/2 and 3b/2.
Consequently D moves strictly away from z. Continuity of D implies
D_H!=z whenever H<T; a velocity overshoot at H does not change that
position. Every subsequent surviving visit is therefore strictly
after this genuine substantial-change time. This ordering is the
essential improvement over restarting BPT immediately at speed b.

## Rare exit and its actual overshoot

The conditional original upper-row maximal estimate applies to
Z=sup_(S<=t<=T)|W_t-w|. Its tail is bounded by C_T r^(-sigma).
Thus the event E_H of a substantial change before T has probability
at most C_T b^(-sigma), and

    E[1_(E_H) Z^q | F_S]
      <= (b/2)^q P(Z>=b/2|F_S)
          + integral_(b/2)^infinity q r^(q-1)P(Z>r|F_S)dr
      <= C_T b^(q-sigma).

Since |W_H|^q<=C(b^q+Z^q), this pays the complete post-H velocity,
including an overshooting jump. Before H, the velocity bound yields
|D_H-z|<=3bT/2. Multiplying its q/(1+sigma) power by the rare-event
probability gives exactly UCR4. All exponents q-sigma and
q/(1+sigma)-sigma are negative, so their sum is uniformly bounded
for b>1.

The event E_H is measurable at H. Conditional BPT at the actual
post-H state followed by the tower property is therefore legitimate.
If Theta has already occurred, dropping that restriction only adds
positive weighted crossings of the unchanged original continuation.
Every count that remains before Theta has speed at least a, so
division by a^q proves UCR5. If H=T there is no future counted visit.
The |w|<=1 case follows directly from UCR2. This proves the stated
uniform future COUNT potential without a hidden phase radius.

## Exponential counts, coarea, and fidelity-only scope

With a gap in a whole level neighborhood, the first surviving hit
after any stopping time is a genuine transverse hit. Include it
once and restart the just proved estimate. If no such hit occurs
the future count is zero. Successive finite batches of m>2(C+1)
hits have conditional continuation probability at most one half,
giving UCR6 without independence or a Markov property. The finite
expected count also rules out an unaccounted explosion in this
construction.

The area formula is pathwise legal on a finite interval because each
cadlag velocity path is bounded. It identifies the linear tube with
the probability-mollifier average of level counts for almost every
level. The uniform exponential count bound, Jensen and Tonelli then
give UCR7. No unconditional first velocity moment is presumed.

FSG's clearance uses only its individual original-profile fidelity
stops, so it supplies the same deterministic a_K and spatial tube
without any velocity stop. Their loss is C_T/K. The independent-path
PTC argument still excludes a meeting at a positive individual death.
The separate CWT high-speed tail pays total collision-interval mass
only for sigma>1; compact-velocity mass suffices for compact phase
tests at every order. UCR does not assert a global first crossing
moment at sigma<=1, a sign for the binary current, or a comparison
with the general age weight in EMD.
