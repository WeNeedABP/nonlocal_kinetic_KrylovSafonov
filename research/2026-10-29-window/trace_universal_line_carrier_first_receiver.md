# The same singular line carrier persists after an actual fresh receiver birth

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new exact strengthening of SHT; author checked, independent
audit requested. It still concerns one deterministic spatial line,
not the crossing of two independent actual kinetic populations.

Exact sources used:

* SHT, `root_stable_singular_hitting_time.md`,
  `02030a9e2c5e1eeaa7c97be22e67663623513bd3`.
* SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`, with its independent
  audit `coupling_audit_smooth_shell_endpoint_carrier.md`,
  `f7112a112e5ebadda75593744510d6aec81b0f14`.
* HME, `root_mobius_shell_equivalence.md`,
  `ac020a10563ad91c381e9dd4d28de9ecc72fdbb2`.
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`.
* CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`.
* Original PTC, `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.

The common SEC carrier is independent of the initial POSITION of its
reciprocal-clock process. That position is the original ABSOLUTE
physical time. This is why random birth clocks do not require a new
coefficient or a new absolute-time carrier.

## ULC1. Universal stopping-time restart statement

Use the one Borel original state kernel `k(t,x,v,w)|w|^(-2)` built in
SHT4. Its fixed live velocity cone is `J=(v_-,v_+)`, with `v_->0`.
Fix a compact inner interval `J0` and put

    delta=dist(J0,R\J)>0,       T0=H/v_-.

In choosing the short focal level `H` in SHT2, require in addition

    C Lambda T0 delta^(-1)<=1/2,                         (ULC1.1)

where `C` is the original Cauchy maximal-tail constant. All cones,
global bounds and the smooth cutoff factor can be fixed before this
choice. The shell clocks, first shell and carrier are then fixed once
as in SHT. This is not a horizon varying within one counterexample.

Let ANY conservative actual solution of this SAME state kernel be
given, with its original filtration. Let `tau` be any finite stopping
time. On the past-measurable birth event

    B_tau={X_tau in [H/4,H/2], V_tau in J0},

write

    theta_tau=inf{t>=tau:X_t>=H},
    kappa_tau=inf{t>=tau:V_t notin J},
    E_tau={theta_tau<kappa_tau}.

There is the SAME fixed Borel Lebesgue-null set `A_H` from SEC such
that, almost surely on `B_tau`,

    P(E_tau | F_tau)>=1/2,
    P(E_tau and theta_tau notin A_H | F_tau)=0.          (ULC1.2)

On `E_tau`, the elapsed hit age is in the fixed positive interval

    H/(2v_+) <= theta_tau-tau <= H/v_-.                 (ULC1.3)

The conditional subprobability of `theta_tau` on `E_tau` is nonatomic.
No uniqueness or strong Markov property of the ORIGINAL state-kernel
law is assumed. Its conditional future only has to solve the actual
martingale problem, which follows from stopping its original
martingale identities.

## ULC2. The inverse likelihood pays every stopped actual solution

Start from the original law after `tau`, until its first cone exit
or hit of `H`. Because velocity is positive there, use original
position `s=X_t` as clock. The new kinetic pair is

    Y_s=t,        R_s=1/V_t,        dY_s=R_s ds.

It starts at the RANDOM clock `s0=X_tau`, with `Y_(s0)=tau` and
`R_(s0)=1/V_tau`. RCG and the identity of the original state row on
the live cone give exactly the stopped reciprocal generator `PV(aM)`
of HME, including its nonzero reciprocal truncation drift.

Append a fresh SEC target law with row `a` after a reciprocal-cone
exit, from the actual exit state and clock, and run it to clock `H`.
If the stop is at `H`, there is nothing to append. The well-posed
CFU target family is measurable in the starting state and time: one
may use its finite-head measurable constructions and their unique
pointwise weak limits. This is a construction on reciprocal path
space; it makes no assertion about the original physical continuation.

Before exit the appended law has row `aM` and drift

    bM=int_(|z|<=1) z(aM-a)|z|^(-2)dz;

after exit it has row `a` and zero drift. Apply the REVERSE likelihood
before exit, with predictable relative change

    b_rev(s,z)=1_(s<=sigma_K) [a(s,Y_(s-),R_(s-),z)-aM(...,z)]
                                            /aM(...,z).

HME2 bounds its squared-intensity rate by a deterministic constant,
and bounds its absolute first-moment drift cost. Taking the first
shell sufficiently fine ensures `|b_rev|<=1/2`, just as for the forward
likelihood. The identical stochastic-exponential L2 and logarithm
argument therefore gives a TRUE STRICTLY POSITIVE finite-horizon
likelihood, with conditional expectation one given the complete
birth past. It includes the actual cone-exit jump.

The new row is `a` everywhere. The compensator drift change is
`int z(a-aM)nu`, so it cancels `bM` exactly. The new process is thus
the FULL original even target martingale law on `[s0,H]`, rather
than a target law with an extra deterministic drift. CFU identifies
that law, and SEC gives

    Y_H in A_H almost surely.

Strict equivalence transfers this fact back to the appended law.
On the event of no cone exit before the hit, its prefix is the
original transformed path. Its terminal `Y_H` is exactly the
ABSOLUTE physical first-hit time `theta_tau`. This proves the
conditional null-carrier assertion in ULC1.2.

This reasoning applies after any positive event in `F_tau`; those
events are past conditions, not future changes of the original law.
Equivalently one can disintegrate the stopped martingale identities
at the birth. No original strong Markov uniqueness is invoked. The
common carrier works for every initial `Y_(s0)=tau`; it is not
replaced by a carrier shifted according to the birth time.

For nonatoms, the appended target law is already active by clock
`H/2`, since `s0<=H/2`. Apply PTC5 on the deterministic remaining
clock interval `[H/2,H]` to its terminal position `Y_H`. Its law
has no atoms even after any past birth condition. Equivalence and
restriction to the no-exit event preserve nonatoms.

## ULC3. Uniform positive survival under the ORIGINAL law

At the original stopping time `tau`, the even stable maximal bound
gives, on `B_tau`,

    P(sup_(0<=u<=T0)|V_(tau+u)-V_tau|>=delta | F_tau)
                                      <=C Lambda T0/delta<=1/2.

If desired replace `delta` by a fixed smaller inner-cone distance
when arranging ULC1.1, so that strict containment is automatic.
On the complementary event velocity stays in `J` for the whole
interval. Since `X_tau>=H/4` and `V>=v_-`, the process reaches `H`
within `T0`, before exiting the cone. This proves the first inequality
in ULC1.2. Integrating the upper and lower velocity bounds until the
hit gives ULC1.3. The argument is conditional on the actual birth
past and leaves the original future compensator unchanged.

As in SHT6, the continuous-position first hit is predictable. The
original `dt` jump compensator gives no velocity jump there. Thus
the crossing is uniformly transverse through the hit itself, not
only almost everywhere before it.

## ULC4. A literal original first fresh-receiver channel

Choose smooth cutoffs `0<=chi_x,chi_v<=1`, with

    supp chi_x subset (H/4,H/2),
    supp chi_v compact in R,

and a smooth probability density `rho_0` compactly supported inside
`J0`. Let `D0` bound every distance `|v'-v|` with
`v in supp chi_v`, `v' in supp rho_0`, and let
`R0=||rho_0|| infinity`. Choose a fixed positive `q` so small that

    q R0 D0^2<=lambda.

If needed increase `D0` to make it strictly positive. Then the
receiving-velocity intensity

    J(t,x,v,dv')=q chi_x(x)chi_v(v)rho_0(v')dv'          (ULC4.1)

is dominated by the ORIGINAL full kernel
`k(t,x,v,v'-v)|v'-v|^(-2)dv'`. The possible point `v'=v` is harmless
and receiving-Lebesgue null. This is a mark channel of the original
law, not a change of its physical paths or compensator.

Attach independent marking coins with acceptance probability `J/K`
to the original jump measure. Their accepted count has intensity
`q chi_x(X_t)chi_v(V_(t-))<=q`. Let `tau` be its FIRST accepted jump.
At that jump, the receiving velocity has the exact density `rho_0`,
independent of the prebirth history after the birth clock and father
state are recorded. This follows from the factorized marked
compensator

    1_(no earlier accepted jump)
       q chi_x(X_s)chi_v(V_(s-))ds rho_0(v')dv'.         (ULC4.2)

The position is unchanged by the jump. Thus at every such birth

    X_tau in [H/4,H/2],       V_tau in J0,

and ULC1 applies with the FULL retained birth history, including
any past tag or earlier marker information. The original future
law remains the same state-kernel law. The marking only adds
independent auxiliary randomness and records original jumps.

## ULC5. Positive actual birth mass and the conditional age carrier

In the SHT initial product, choose the smooth position support inside
a compact region where `chi_x=1`, and choose the initial smooth
velocity support where `chi_v=1`, both with a positive margin.
This is allowed within SHT2's original initial box. Take `S0>0`
sufficiently small that the original stable maximal estimate and
the resulting position increment bound give

    P(chi_x(X_s)chi_v(V_(s-))=1 for all 0<=s<=S0)>=3/4,
    q S0<=1/4.

For instance keep velocity within a small fixed margin of its compact
initial support, and then use `|X_s-X0|<=S0 sup|V|` to stay inside
the position plateau. The stable upper bound makes the first
probability arbitrarily close to one as `S0` decreases.

Since the accepted intensity is bounded by `q`,
`P(tau<s)<=q s`. The first-count compensator formula now gives

    P(tau<=S0)
       =E int_0^(S0) 1_(tau>=s)q chi_x(X_s)chi_v(V_(s-))ds
       >=q S0/2 >0.                                   (ULC5.1)

Here `E[1_(tau>=s)chi_x chi_v]>=3/4-P(tau<s)>=1/2`;
no future survival event was used as a change of probability.

Combining ULC5.1 and ULC1 gives a positive original first-receiver
cohort whose first subsequent hit of the deterministic line `X=H`
before cone exit has a singular nonatomic ABSOLUTE-time law on
`A_H`. Its mass is at least `P(tau<=S0)/2`.

If the observed birth clock is `tau=s`, its elapsed hit age is
supported on the null set `A_H-s`, for almost every such birth
clock (and after the retained past conditioning). The conditional
subprobability has mass at least one half. Forgetting the birth
clock mixes these translations; no singularity assertion for the
UNCONDITIONAL elapsed-age law is inferred from this statement.

The absolute postbirth hit lies in
`[H/(2v_+), S0+H/v_-]` on the displayed cohort. It is the first hit
after the recorded birth. It is not asserted to be the first hit
since physical time zero on every path outside that cohort.

## ULC6. Exact research scope

Actual full stable activity, one fixed Borel increment-even state
kernel, a genuine first original fresh-receiver jump, its exact
receiver product, retained birth clock and past history, and a
uniformly transverse deterministic observation line do not force
an AC crossing-time trace. This improves SHT's initial-product
countertest at precisely the first-source interface.

The observed line is still deterministic. It is not an independent
second kinetic population with its own full stable activity and
retained immutable tag. No segregated spatial occupation, original
vanishing-energy sharp family, or classical failure is constructed.
Any target-closing crossing argument must use that additional
two-population structure, or a different mechanism.
