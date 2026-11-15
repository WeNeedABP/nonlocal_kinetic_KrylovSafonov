# Uniform common reset couplings imply local Hölder estimates

Date: 2026-11-15 UTC.
Author: /root.
Abbreviation: MCH, version 2.
Version1 is preserved at versions/common_reset_holder_v1.md,
Git blob09bb49916348779c04b53a9ceda92bd6921253c6. This revision adds
the essential-supremum justification for exterior velocity overshoots
identified by the fresh reviewer /root/spatial_trace.
Status: complete candidate reduction and proper-class theorem; fresh
whole-note audit requested. The unrestricted target remains open.

## 1. Exact proper-class conclusion

Put sigma=2s in(0,2) and use the complete normalized isotropic stable
measure nu_sigma with symbol |eta|^sigma. Consider the fixed-envelope
row class CFE:

 q(t,x,v,w)=a_0+epsilon Re sum_(j=1)^J a_j(t,w)
                exp(i[xi_j.x+(zeta_j-t xi_j).v]),
 |a_j(t,w)|<=gamma_j(w),  gamma_j>=0, sum_j gamma_j(w)<=1.

Here J is finite but arbitrary, xi_j,zeta_j are arbitrary real
vectors, the amplitudes are Borel in physical time and mark and even
in w, and the envelopes are fixed Borel even functions of w. There
is NO finite physical-activity assumption. The representation may
be given only for the time strip under consideration; its formula
defines the required global phase extension. All marks retain the
full baseline a_0.

Let the ratio |epsilon|/a_0 be bounded by the structural threshold
in CFR/CFE/COR. Then there are alpha_E>0 and C<infinity depending
only on d,sigma,a_0 and that contrast bound, such that every bounded
classical solution in the EXACT domains of Target v1 satisfies its
interior Euclidean Hölder estimate, when its kernel is the restriction
of such a row. The convention for normalizing nu_sigma changes only
the structural constants.

The constants do not depend on J, any phase frequency, the mark
envelopes, their activity, time oscillation, or the individual phase
Lipschitz constant. This is a proper-class result. A general bounded
measurable multiplier does not have this representation with uniform
reserve, and small pointwise L-infinity contrast alone is NOT asserted
to imply it.

The proof below uses the ORIGINAL realizing row directly. It does
not require the nonlinear GSM folded selector to stay in this class.
That selector's class-preservation failure is therefore not bypassed
by an unsupported identification.

## 2. Exact inputs and the one-attempt hypothesis

KMC v1, notes/alternate_first_product_reset_coupling_and_kinetic_class_closure.md, Git blob fe941fa50f3234c146d7cade261fbf9579832795, supplies
the following actual-law coupling. Its construction uses COR's
spatial endpoint-ground overlap, a thinned genuine product-reset
channel, the O(delta^2) all-versus-first selected-reset count
difference, and the strong Markov continuation at a common first
reset. The first-reset time is part of the matched output.

After kinetic/Galilean normalization, two initial phase states with

 |v_0-v_1|<=1,       |x_0-x_1|<=1

admit a coupling of their COMPLETE original Markov path segments
of duration2, with probability at least kappa>0 of meeting at the
same physical time and phase before that end. On meeting they have
identical subsequent paths to the segment end. Each segment
marginal is its actual full row law; no phase occupation density is
claimed. The coupling kernel is measurable in the initial states
and starting time, as specified in KMC. All constants are structural.

The class is closed under kinetic/Galilean changes and under time
reversal with velocity reversal. Consequently, for initial same-time
states satisfying

 |v_0-v_1|<=r,       |x_0-x_1|<=r^(1+sigma),

the analogous coupling has duration2r^sigma and the SAME meeting
probability kappa. This holds at every restart for the same given
time-inhomogeneous original row. No row is chosen using a hidden
color.

The independent second input is the full original-row maximal bound:
for any phase start and any H,R>0,

 P(sup_(u<=H)|V_u-V_0|>R)<=C Lambda H R^(-sigma).      (MCH1)

It follows by excluding marks larger than R/2 and applying the
L2 maximal inequality to the remaining symmetrically compensated
marks. Their quadratic rate is O(R^(2-sigma)); original evenness
cancels the truncation drift. No large-jump first moment is needed.
This is NCM2 and the same estimate used in COR.

CFE's finite library gives a finite global phase Lipschitz constant
on each bounded time strip. MTS constructs its actual full law.
The individual constant is used for existence and identification,
not in any bound below.

## 3. A uniform positive moment of a failed attempt

At a stage with same-time states of kinetic distance at most r, let

 B=max_(i=0,1) sup_(u<=2r^sigma)|V_i(u)-V_i(0)|/r.

Conditional on the FULL history at the start of this stage, each
segment marginal is the correct original law. The union bound and
MCH1 therefore give P(B>L)<=C L^(-sigma) for L>=1. Choose once

 0<beta<min(sigma,1).

The corresponding conditional beta moment of 1+B is bounded by
a structural constant.

At the segment end put

 D_end=max{|V_0(2r^sigma)-V_1(2r^sigma)|,
           |X_0(2r^sigma)-X_1(2r^sigma)|^[1/(1+sigma)]},
 R=max(1,D_end/r).

The free-flight contribution of the initial velocity difference is
included. In fact

 |Delta V_end|<=r(1+2B),
 |Delta X_end|<=r^(1+sigma)(3+4B),

after harmless enlargement of numerical constants. Hence
R<=C_sigma(1+B), and

 E[R^beta | stage history]<=C_beta.                         (MCH2)

Let F be failure to meet in this complete segment. KMC gives
P(F | history)<=1-kappa. For 0<alpha<=beta and R>=1, concavity
of z^(alpha/beta) gives

 R^alpha-1<=(alpha/beta)(R^beta-1).

It follows WITHOUT any independence between failure and motion that

 E[1_F R^alpha | history]
 <=1-kappa+(alpha/beta)(C_beta-1).                           (MCH3)

Fix alpha in(0,beta) sufficiently small that the right side is
q<=1-kappa/2<1. This alpha is structural. The estimate remains
valid if additional failures are discarded by a later stopping rule.
In particular, alive-next is a subset of the ORIGINAL coupling failure
F. A successful complete coupling whose path exits the local PDE box
is charged to the separate exit error, and does not continue. We do
not assert that success without a local exit still has probability kappa.

## 4. Stage construction and the contracting radius moment

Fix two same-time starts in B_(5/8) in both x and v. For their
distance

 r_0=max(|Delta v|,|Delta x|^[1/(1+sigma)]),

the case r_0=0 is immediate. Assume r_0>0 and small; larger
r_0 will be handled by the boundedness of the solution.

At an alive stage n use the KMC attempt of duration2r_n^sigma.
On failure, if neither local boundary has been reached, put

 r_(n+1)=max(r_n,D_end).

On success stop the comparison: the two end values agree unless
a local exit occurred before the successful meeting. Local exits
are paid as bad events below. Additional deterministic stopping
rules stop the procedure if r_n>=1 or if the next planned segment
would exceed a fixed total time budget H_0=1/16.

Let A_n mean that stage n has been reached alive, before applying
its radius/time precheck. MCH3 and conditional expectation give

 E[1_(A_n) r_n^alpha]<=q^n r_0^alpha.                         (MCH4)

Any precheck only removes subsequent alive histories. For r_n<1,
alpha<sigma implies r_n^sigma<=r_n^alpha. The expectation of the
sum of all planned durations, including a last duration rejected
by the time precheck, is therefore bounded by

 E sum_n 1_(A_n,r_n<1) 2r_n^sigma <= C r_0^alpha.             (MCH5)

If the time precheck fires, the preceding durations plus that
planned duration exceed H_0. Markov's inequality gives a bad
probability at most C r_0^alpha/H_0. Similarly the probability
that any alive radius reaches1 is at most

 sum_n E[1_(A_n)r_n^alpha] <= C r_0^alpha.                    (MCH6)

No attempt beyond the permitted physical time strip needs to be
simulated. The rejected planned duration is only a nonnegative
quantity in this estimate.

## 5. Actual local exits have the same small probability

Only simulated stages contribute to this part. Write B_n for
the complete segment's normalized velocity displacement. The
conditional beta-moment bound also gives a uniform alpha moment.
Consequently

 E sum_(simulated n) 1_(A_n)(r_n B_n)^alpha
                                                   <=C r_0^alpha. (MCH7)

Because alpha<=1, the alpha power of a sum of nonnegative
displacements is bounded by the sum of their alpha powers.
On any path traced before the comparison ends,

 sup |V_i-V_i(initial)|^alpha
       <=sum_(simulated n)(r_n B_n)^alpha.

Thus the chance that either velocity moves by at least1/8 from
its original value is at most C r_0^alpha. On the complementary
event both velocities stay in B_(3/4). Up to total time H_0,
transport gives displacement at most (3/4)H_0<1/8 in position,
so starts in B_(5/8) cannot exit B_(3/4) in x either.

Take each marginal's OWN exit from the phase region
B_(3/4) times B_(3/4). Position is continuous, while a velocity
exit retains its full actual jump and overshoot. The probability
that an exit spoils the comparison is bounded by C r_0^alpha.
Overcounting exits after a successful meeting is harmless.

Combining the velocity, radius and time bad events gives

 P(comparison ends badly)<=C r_0^alpha.                      (MCH8)

All receiving tails are present in the actual process and in this
estimate. This is not an argument with a killed or tail-truncated
replacement generator.

## 6. Correct use of classical Dynkin: no joint-filtration assumption

Apply the construction to the BACKWARD process for the original
equation f_t+v.grad_x f=L_q f+h. With reversed velocity u=-v
and elapsed backward time, the transport is X'=u and the row
belongs to the same CFE class by KMC's exact transformation.
For each marginal separately, classical Dynkin up to its own
phase exit or the segment end gives

 f(start)=E[f(stopped physical point)+integral h along that path].

The sign of the time integral is immaterial for the following
absolute bound, but follows directly from d f(t-s,X_s,V_s)
having drift -h.

There is NO claim that either marginal is a martingale in the
joint physical-time filtration of a maximal path coupling. That
filtration can reveal extra information. Instead condition only
at stage boundaries. Given the full joint past at such a boundary,
each newly sampled segment marginal is its correct Markov path.
Its own exit is a stopping time for that marginal segment. Its
individual Dynkin formula is therefore legitimate conditionally
at that boundary.

Subtract the two formulas. If the stage continues, retain the
difference of the two values at its common deterministic end
time as the next stage's starting difference. On a good successful
meeting the remaining endpoint values agree. On a bad event their
difference is at most2M, where M=||f||_(L-infinity(D)).
The source contribution in any stage is bounded by twice its
duration times ||h||_infinity.

Iterating these CONDITIONAL EXPECTATION identities at the discrete
stage boundaries gives a telescoping estimate. The unresolved
value difference at stage n tends to zero in expectation:
its absolute value is at most2M P(A_n), and P(A_n)<=q^n,
since the alive radii never decrease below r_0 and MCH4 applies.
No optional stopping in an anticipating joint filtration is used.

MCH5 and MCH8 consequently prove, at every common starting time
t in[1/2,1] and for starts in B_(5/8) times B_(5/8),

 |f(t,z_0)-f(t,z_1)|
   <=C(M+||h||_infinity)
            max(|Delta v|,|Delta x|^[1/(1+sigma)])^alpha.       (MCH9)

The stopped points are still in the domain where f is defined:
x exits at radius3/4, without an x jump; velocity overshoots may
be arbitrary, and D contains ALL velocities. Physical times
remain at least t-H_0>0. The equation is used only before exit,
where |v|<3/4 and |x|<3/4.

The source representative requires care because only its essential
L-infinity norm appears in the target. No spatial continuity of the
exterior velocity data is needed. At each fixed (t,x), the classical
field and its local derivatives are continuous in v in the interior.
The paired small-mark integral is continuous there by local C2
domination. For a tail cut away from zero, fix v_*, write the
receiving variable y=v+w, and split the change of its integrable
kernel into the state-Lipschitz change q(v,w)-q(v_*,w) and a
translation of the fixed L1 kernel q(v_*,w)nu_sigma(dw) restricted
to that tail. L1 translation continuity and the global bound on f
give continuity in v of the full tail integral. Thus the classical
representative h=f_t+v.grad_x f-L_q f is continuous in v for each
fixed (t,x) in the interior, even if its exterior-data contribution
is only measurable in x.

Fubini and this velocity continuity imply |h(t,x,v)|<=||h||_infinity
for ALL interior v outside one null set of (t,x). CFE/AFC supplies
absolute continuity of the actual SPATIAL occupation measure
dt Law(X_t) on every positive-age strip. These strips exhaust
every segment except its initial time, which has zero dt measure.
They apply to every starting phase point and physical time,
including the reversed and rescaled class. The actual marginal
therefore spends zero time in that exceptional (t,x) set. Stopping
at its own exit only restricts this nonnegative occupation measure.
This justifies the source bound in every conditional individual
Dynkin formula. It uses spatial absolute continuity already proved
in this class, and does not assume full phase occupation density;
PVO rules out that shortcut.

### 6.1 Essential supremum and actual exterior overshoots

The norm M above is the ESSENTIAL supremum on D, as in the target.
Interior classical continuity gives |f|<=M at every interior point.
A stopped point can have an exterior velocity only by an actual
jump from |V_-|<3/4 to a receiver y with |y|>=1. Such a jump has
size at least1/4. The original full kernel satisfies, at that sender,

 q(t,x,V_-,y-V_-)nu_sigma(dy-V_-)
                   <=C (1+|y|)^(-d-sigma)dy,   |y|>=1.

The Levy-system compensator of all such jumps before the own exit
is consequently dominated by

 C dt Law(X_t)(dx) (1+|y|)^(-d-sigma)dy.

This is absolutely continuous in (t,x,y) on each positive-age
strip by the same actual spatial occupation result used above.
A countable strip exhaustion removes the initial-time endpoint;
there is no jump at the deterministic initial time. Thus the
process has zero probability of landing, by an exterior overshoot,
in the product-null exceptional set on which |f| might exceed M.
Position exits are continuous and occur at radius3/4 inside the
original B1 domain; all non-exterior stopped velocities remain
in Q and use classical continuity directly. The same argument
applies conditionally at every stage and to the unequal-time
preliminary segment. It justifies the bound2M on every bad terminal
difference without replacing the essential supremum by a larger
pointwise bound or imposing exterior continuity.

The own-exit Dynkin formula itself also permits bounded Borel
exterior velocity data. Extend the interior classical field smoothly
across a slightly larger velocity ball, and split off the bounded
exterior remainder. Before exit, the latter is reached only by
jumps separated from zero, of finite rate; its expected jump
contribution is exactly its Levy-system integral. The smooth
interior part uses the ordinary localized classical formula.
This gives the displayed representation with the full original
tail integral and the actual stopped receiving value. No smooth
exterior approximation with an unproved pointwise limit is used.

## 7. Unequal times and the Euclidean exponent

Take t_1>t_0 in(1/2,1), with both original phase points in the
target B_(1/2) times B_(1/2). If their Euclidean distance is larger
than a fixed structural constant, boundedness already gives the
desired estimate. Otherwise run the later point backward for
Delta t=t_1-t_0, stopped at its own exit from B_(5/8) in phase.

The stable maximal bound makes the probability of that preliminary
exit at most C Delta t (for these fixed interior margins). On its
complement the new phase Z' is in B_(5/8), so MCH9 applies to Z'
and the earlier deterministic phase at the common physical time t_0.

Integrating the maximal tail gives, for every 0<p<sigma,

 E[sup_(u<=Delta t)|V_u-V_0|^p]<=C_p (Delta t)^(p/sigma).

Use p=alpha for velocity and p=alpha/(1+sigma) for the integrated
position noise. The latter has the extra factor Delta t in its
pathwise bound. Hence the expected alpha power of the new
kinetic distance is at most

 C[|Delta v|^alpha
   +|Delta x-Delta t v_1|^[alpha/(1+sigma)]
   +(Delta t)^(alpha/sigma)].                               (MCH10)

Changing the sign of the deterministic free flight only changes
which Delta x convention is used. Its absolute bound is
|Delta x|+(1/2)Delta t in the target velocity ball.

The preliminary own-exit formula costs at most
C M Delta t+||h||_infinity Delta t. Combine it with MCH9--10.
Since all Euclidean separations considered are below one, each
term is bounded by a constant times their Euclidean distance
to the exponent

 alpha_E=alpha/(1+sigma)>0.                                  (MCH11)

This proves the target's Euclidean Hölder seminorm estimate for
the stated proper class. Adding the sup norm gives its complete
C^(alpha_E) norm estimate.

## 8. What has and has not been proved

This argument turns a scale-covariant ACTUAL common-reset coupling
into the exact local classical estimate. It retains full velocity
tails, actual exit overshoots, the bounded source, arbitrary time
amplitudes and every initial phase point. It does not replace an
actual law by a weak limit or an averaged Markov projection.

The CFE theorem is uniform in finite Fourier-library size and
frequency. It therefore goes beyond a fixed finite-factor bound.
Its small contrast and fixed positive Fourier-envelope representation
are essential inherited hypotheses. Arbitrary measurable kernels
in the authoritative target need not satisfy them. No unrestricted
resolution, all-contrast theorem or admissible counterexample is
claimed.

The current general-row bottleneck remains FCL27/SLC11 (or the
normalized harmonic variant) and an actual communication estimate
without this Fourier representation. The theorem here does not
assign the GSM folded selector to CFE.

## Exact supporting versions and provenance

- KMC v1 fe941fa50f3234c146d7cade261fbf9579832795: actual first-reset coupling and exact
  class transformations; see the path in Section2. Fresh audit
  9d57b567dd333e07a543df51277bea75c33fc962 checks that exact version.
- COR v1 3d17ea88e389a9af4124d16c2ca9294b9ff7e42a;
  fresh audit823abfd7646a8e077cb5c11af0da9d6ff96b3cc2.
- CFE v1 507aa2ee372ac5c58b9d1588c354b09478fbb8e7;
  audit0cda352b824a9775f9060191e44cad8fd29bcde4.
- AFC v1 e8911003f79a18cefee97b453b59452e7c199a2e, together with
  CFE: actual spatial occupation absolute continuity used for the
  essential source norm in Section6.
- CFR v1 2e3a9f0d9fbad985aba2f755fc876d95b40967ec;
  fresh auditd364de737e1cfd4dc1c6dacb68d2d269c0e047d7.
- NCM v1 31486bd63d25acf9b11c776f089dc4fd977e7c5e, Section2:
  complete original even-row maximal bound.

The root proposed the first-reset coupling and the contracting
fractional-radius scheme. /root/independent_route derived KMC and
suggested the stagewise individual-Dynkin formulation. This shared
discussion is disclosed. /root/spatial_trace's fresh v1 review
identified the essential-supremum issue repaired in Section6.1;
the final exact v2 is returned to that reviewer for completion. This file is a new connector-created note
during the same fixed run, whose deadline remains
2026-11-16 00:37:22 UTC. No local shell write is claimed.
