# Full stable singular line traces at every order and every strict contrast

Date: 2026-10-29. Author: `/root/receiver_trace`, using the appended-target
robustness idea proposed by `/root` and the exact RCG error of `/root/coupling`.
Status: complete candidate; independent audit requested.
**This is a single-line stopping-time obstruction, not a classical
Holder counterexample and not an independent-population crossing theorem.**

Exact inputs read at the used interfaces:

* SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`, including the smooth
  one-band Floquet test and common-carrier martingale argument.
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`, especially RCG4--5.
* SHT, `root_stable_singular_hitting_time.md`,
  `02030a9e2c5e1eeaa7c97be22e67663623513bd3`, SHT4--6's fixed-state
  generator passage and predictable-hit argument.
* ULC, `trace_universal_line_carrier_first_receiver.md`,
  `1e92a2bd06736e9372568a34d84a586541d98747`, for the exact original
  first-receiver marking and positive first-count argument.
* Original PTC,
  `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, and original control
  compactness OLU3, `binary_original_law_spatial_tag_upgrade.md`,
  `dff516979027fa63cb85d0d789f7e5fd17514f06`.

No likelihood or Mobius-equivalence theorem is used in this note.

## ASH1. Fixed-parameter statement

Fix ANY `0<sigma<2` and ANY `0<lambda<Lambda`. There is one Borel
increment-even state kernel in dimension one,

    lambda |w|^(-1-sigma)<=K(t,x,v,v+w)<=Lambda |w|^(-1-sigma),

with a conservative actual kinetic martingale law from a smooth
compact independent phase-product initial density, such that the
first hit of one fixed spatial line has a nonzero singular nonatomic
component at uniformly positive transverse velocity.

More strongly, the same kernel has a fixed absolute-time null carrier
`A_H` that works after EVERY stopping-time restart of ANY actual
solution whose birth state belongs to the specified small inner box.
The conditional probability of reaching the line before leaving the
positive velocity cone is bounded below uniformly. A literal first
original fresh-receiver channel can be selected with positive mass;
after its recorded birth clock `s`, the conditional hit-age component
is supported on the null translate `A_H-s`.

All parameters and the kernel are fixed before any initial law or
restart is chosen. The construction retains all original small marks.

## ASH2. An original even row with the desired reciprocal principal part

Choose target parameters `a0>epsilon>0` strictly inside the prescribed
interval so that a small multiplicative neighborhood of
`[a0-epsilon,a0+epsilon]` is contained in `[lambda,Lambda]`. For example
take `a0=(lambda+Lambda)/2` and `epsilon=(Lambda-lambda)/8`, then choose
that multiplicative neighborhood sufficiently small.

Choose a live positive velocity cone `J=(v_-,v_+)` sufficiently narrow
around one, a compact inner cone `J0`, and larger positive compact
cutoff intervals, so that a smooth positive bounded function `g` can
satisfy

    g(v)=v^(1+2sigma) on a neighborhood of the closed live cone,
    g(v)[a0-epsilon,a0+epsilon] subset [lambda,Lambda] everywhere.

Take smooth `0<=chi<=1`, equal to one on that neighborhood and
supported in the larger positive interval. Extend `g` smoothly to
one away from a slightly larger interval. Narrowing these intervals
first makes the displayed bounds possible for EVERY strict contrast.

Let `rho` be SEC's fixed nonzero smooth even profile supported in
`1<|z|<2`, with `0<=rho<=1`. Put `p=1+sigma` and choose

    n_j=N0 B^j,       M_j=n_j^(1/p),       tau_j=M_j^(-sigma),
    c_j(x)=tau_j-((x-H) mod tau_j),       m_j(x)=n_j c_j(x),

where the fixed odd `B` will be sufficiently large and the integer
`N0` can be arbitrarily large. The target reciprocal-clock row is

    a(s,y,r,z)=a0+epsilon sum_j cos(n_j y+m_j(s)r)rho(M_j z).

Define the ORIGINAL global row by

    k(t,x,v,w)=g(v){a0+epsilon chi(v) sum_j
                     cos(n_j t+m_j(x)/v)rho(M_j w/v^2)}. (ASH2.1)

Define the perturbation as zero where `chi=0` before division by `v`.
Its supports are disjoint in `w` at every state, and it is literally
even in `w`. Thus the prescribed bounds hold globally.

On the live cone, write `r=1/v`. Formula ASH2.1 is exactly

    k(t,x,v,w)=r^(-1-2sigma) a(x,t,r,-r^2w).

RCG4 therefore says that after reciprocal velocity and position-clock
change its EVEN LINEARIZED principal operator is precisely the target
operator with row `a`. The true reciprocal generator differs by an
operator `R` satisfying, for bounded smooth reciprocal-velocity tests,

    |R f(y,r)|<=C[||f|| infinity
              +||f|| infinity^(1-sigma/2) Lip_r(f)^(sigma/2)],  (ASH2.2)

uniformly while the original velocity stays in `J`. The receiving
tail, the reciprocal pole, and the exact transformed PV drift are
included in this estimate; they are not discarded.

## ASH3. Existence of an exact global original state-kernel law

For a compact smooth phase test, each finite shell-head generator is
continuous in `(t,x,v)` away from the countable spatial reset set

    D={x=H+l tau_j:j>=1,l in Z}.

On the fixed velocity cutoff support, a j-th original shell satisfies
`c/M_j<=|w|<=C/M_j`. Even centered differences therefore give the
uniform generator-tail bound

    sup_state |L_(j>J) f|
        <=C ||partial_vv f|| infinity sum_(j>J)M_j^(sigma-2) ->0. (ASH3.1)

The scalar baseline `a0 g(v)` and transport contribution are
continuous. Thus the complete test generator is bounded and
continuous off `D`.

Replace only marks `|w|<=delta_n` by the prescribed constant lower
bound `lambda`. The approximant has an additive lambda-stable
baseline plus nonnegative finite proposals, so Borel thinning gives
a conservative exact law from every initial probability. The test
generator error is uniformly `C_f delta_n^(2-sigma)`.

The original stable bounds give tightness on every finite horizon.
OLU3 first identifies a preliminary actual predictable stable limit,
with `X'=V`, zero symmetric drift and no continuous velocity martingale.
PTC gives zero time occupation of `V=0`. An absolutely continuous
position path has zero derivative at almost every point of any fixed
level set. Hence each set `{X=c}` has zero time occupation, and so
does the countable union `D`. The bounded test generators now pass
through their off-D continuity and the uniform cutoff error, exactly
as in SHT5. This identifies the ONE prescribed Borel state kernel.
Increasing-horizon diagonal compactness yields a conservative law
on all positive physical times. No uniqueness of this original law
is needed anywhere below.

## ASH4. Append the target after the reciprocal-cone exit

Take ANY actual solution of ASH2.1 and any initial or stopping-time
birth with `X_birth=s0<H`, `V_birth in J0`. Until cone exit or the
hit of `H`, the original position is a strictly increasing clock.
Use the kinetic reciprocal pair

    Y_s=original physical time,     R_s=1/V_(Y_s),     Y'=R.

Retain the actual reciprocal exit jump. A receiving original velocity
exactly zero has probability zero by the absolutely continuous mark
compensator. At a cone exit before clock `H`, append a fresh actual
target law with row `a`, from the exit state and clock, until `H`.
The well-posed SEC/CFU target family supplies a measurable such
continuation. Keep the past exit flag in this reciprocal filtration.

The ENTIRE pasted reciprocal path has generator

    A_target + 1_(before actual cone exit) R,             (ASH4.1)

with the true remainder ASH2.2. After exit the remainder is exactly
zero. The exit jump is included in the pre-exit generator; appending
the new target introduces no second jump at the switch. This step is
only an auxiliary clock-space construction. The original physical law
has already been constructed and its continuation is left unchanged.

The pasted law need NOT have global stable bounds in reciprocal
velocity. The following finite moment, which is all the carrier
argument needs, holds for each `0<beta0<min(1,sigma)`:

    E sup_(s0<=s<=H)|R_s|^beta0 < infinity.              (ASH4.2)

Before exit, `R` is bounded by the fixed reciprocal cone. At a
jump exit, large `|R_exit|` means the original receiving velocity
`v'=v+w` is near zero, while the pre-jump `v` stays bounded away
from zero. There the original mark density is uniformly bounded.
For `beta0<1`,

    sup_(v in J) int_(|v'|<v_-/2)
            |v'|^(-beta0) K(t,x,v,v')dv' < infinity.   (ASH4.3)

The physical duration before exit or hit is at most `H/v_-` when
`s0>=0`. The compensator formula therefore bounds the exit moment
uniformly; a continuous exit lands on the bounded cone boundary.
After exit the target stable maximal bound supplies a finite
`beta0` moment of its velocity increment because `beta0<sigma`.
This proves ASH4.2, uniformly for starts in the inner box used below.
The argument remains valid after any recorded past conditioning.

## ASH5. Lower-order errors preserve the actual conditional focal bias

Use SEC2's microscopic one-band backward terminal-cosine test `U`.
Its invariant cosine mean is `-b<0`; a fixed number `L` of complete
cycles gives

    U(0,xi,eta)<=-3b/4,
    |U|<=1,        ||D U|| infinity+||D^2 U|| infinity<=C_L.

Choose the fixed gap `Q=B^(1/p)>2` large enough that SEC3's full
target-versus-one-band integrated error is at most `b/8`. In j-th
physical clock coordinates, over its last `L tau_j` before `H`,
the corresponding bounded test `U_j` has

    Lip_r(U_j)<=C_L M_j.

By ASH2.2 and ASH4.1 the extra integrated remainder is bounded by

    C_L L tau_j(1+M_j^(sigma/2))
          <=C_L' (M_j^(-sigma)+M_j^(-sigma/2)).        (ASH5.1)

No `n_j` factor occurs: the jumps move only reciprocal velocity.
This estimate is conditional on the entire actual reciprocal past
and retains the exit flag. After exit it only improves, since the
remainder is zero. Choose `N0` large enough that ASH5.1 is at most
`b/8` for every retained shell. Conditional Dynkin with the same
clock-reset patching and bounded localization as SEC then yields

    E[cos(n_j Y_H)|F_(H-L tau_j)]<=-b/2,               (ASH5.2)

whenever the last complete cycles lie after the birth clock.

This bound applies to ALL pasted reciprocal paths, including those
that have exited before `H`. No cone-survival conditioning is used
in obtaining the digit bias. This is the reason appending the exact
target removes the former localized-bias difficulty.

## ASH6. A common null carrier and restriction back to the original hit

Choose a subsequence `j_l` with

    n_(j_l) L tau_(j_(l+1))<=2^(-l^2).

Put `a_l=H-L tau_(j_l)`, `Y_l^digit=cos(n_(j_l)Y_H)` and
`Z_l^digit=cos(n_(j_l)Y_(a_(l+1)))`. By ASH4.2 and `Y'=R`,
the expected absolute errors between the two digit sequences are
summable. The bounded martingale-difference averages associated to
`F_(a_l)` converge to zero. ASH5.2 then gives

    limsup_K K^(-1)sum_(l=1)^K cos(n_(j_l)Y_H)<=-b/2
                                                         almost surely.

The distinct integer cosines have dyadic averages tending to zero
for Lebesgue-almost every real number. Thus the fixed Borel set

    A_H={y:limsup_(q->infinity)2^(-q)
                      sum_(l=1)^(2^q)cos(n_(j_l)y)<=-b/2}

is null and contains the pasted `Y_H` almost surely. The set depends
only on the fixed parameters and shell subsequence, not on the
original law, birth past, or initial absolute physical time.
Finitely many initial cycles can always be discarded.

On no cone exit before original hit, the pasted prefix is exactly
the original reciprocal path through clock `H`. Hence the original
ABSOLUTE hit time belongs to the SAME `A_H` on that event.
This conclusion holds for every actual solution of the fixed state
kernel, because the preceding construction started with an arbitrary
such solution.

## ASH7. Uniform restart mass and nonatoms use only the original law

Require births in `X_tau in [H/4,H/2]`, `V_tau in J0`. Choose `H`
small, before fixing its clocks, so that the original stable maximal
estimate over `T0=H/v_-` and a fixed inner-cone distance `delta` gives

    C Lambda T0 delta^(-sigma)<=1/2.

With conditional probability at least one half, the original velocity
stays inside `J` for this duration and reaches `H` before cone exit.
Its age then lies in

    ell=H/(2v_+) <= theta_tau-tau <= H/v_-.

All estimates remain conditional on the complete original birth past.
No original strong Markov uniqueness is assumed; stopping and past
conditioning preserve its actual martingale identities.

There is a useful direct NONATOM check that does not apply PTC to the
non-even pasted reciprocal law. Let `u>=ell/2` and `0<r<ell/2`.
On cone survival and hit age in `[u,u+r]`, the ORIGINAL position at
time `tau+u` lies in `[H-v_+ r,H]`: this time is before the hit and
velocity has remained bounded above by `v_+`. Conditional original
PTC5 on its positive elapsed time therefore gives

    P(E_tau, theta_tau-tau in [u,u+r] | F_tau)<=C r^beta. (ASH7.1)

The relevant ages also have the fixed upper bound `H/v_-`, so the
constant is uniform. Rational interval coverings and the positive
minimum age give a nonatomic conditional hit subprobability. Its
absolute-time version is supported on `A_H`; its age version after
recording `tau=s` is supported on `A_H-s`. The full-law first hit is
nonatomic as well, since a deterministic hit time `t>0` implies
`X_t=H`, an original PTC5 null event.

The continuous-position first hit is predictable. The original dt
compensator admits no velocity jump at that graph, so the positive
prehit cone remains valid at the hit itself.

## ASH8. Literal original first-receiver consequence and limitations

Select the ULC4 channel

    q chi_x(X_t)chi_v(V_(t-))rho_0(v')dv',

with `supp chi_x subset (H/4,H/2)` and `supp rho_0 subset J0`.
For this general order the domination condition is

    q ||rho_0|| infinity D0^(1+sigma)<=lambda,

where `D0` bounds the parent-to-receiver velocity distances on the
compact channel supports. The first accepted ORIGINAL jump has the
same exact receiver factorization as ULC4. It changes no physical
path or original future compensator. With the initial smooth product
inside the cutoff plateaus, a sufficiently short `S0` gives first
birth mass at least `q S0/2`, by ULC5's unchanged bounded-count argument.

Applying ASH6--7 at that observed birth gives a positive singular
nonatomic absolute hit component, and a singular nonatomic elapsed-age
component CONDITIONAL ON THE BIRTH CLOCK. The extra tag or marker past
can remain in the filtration. Mixing the age translations after
forgetting the birth clock need not preserve singularity.

This construction works at every order `0<sigma<2` and every prescribed
strict contrast. It includes a full common-state kernel and an actual
first fresh receiver, and it needs no likelihood equivalence.
It does not replace the deterministic observation line with an
independent second kinetic population. It supplies no immutable
spatial occupation tag, no original small-energy sharp family, and
no classical solution contradicting the requested Holder estimate.
That exact unrestricted target remains unresolved.
