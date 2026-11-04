# Independent audit of the one-jump common-feedback component

Date: 2026-11-04. Auditor: /root/counterexample.
Status: NO_GAP_FOUND in the stated scopes.
Abbreviation: OJA.

Audited source: defect_one_jump_common_feedback_spatial_overlap.md
(OJC), frozen 666f7db8ca258d4d48e317c5272a918585fd1b8a.

I read OJC in full and independently reconstructed its common
submeasure, the final no-POTENTIAL-proposal conditioning, the
all-dimensional spatial scope, the one-dimensional full-phase scope,
and its short-time sharpness. I also read the exact SOC and FCS
sources used for the closing inequalities in OJC4:

- defect_small_only_common_feedback_criterion.md,
  c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38;
- defect_finite_core_sign_control_source_gate.md,
  2a9c626655b5929c81a4107d760de85779d94f20.

## OJA1. The deterministic additive spatial component

The baseline multiplier may be arbitrary measurable in time and mark,
but is DETERMINISTIC and even, with l<=a_t(w)<=u. Splitting off the
constant symmetric annular channel (l/2)1_(E_s)nu is therefore an
independent Poisson decomposition. Its remainder is still an additive
process with the structural upper bound. The annulus has radii of
order 1/s and total rate of order s^sigma. Evenness cancels its
finite-truncation drift, so its selected marks enter the position
increment as literal terms (s-theta)w.

For the remainder, the upper-stable maximal estimate gives

    P(sup_(t<=s)|R_v(t)|>1/s)<=C s^(1+sigma).

It follows that |R_x|<=1 with probability at least one half after
fixing a sufficiently small s_0. This event is independent of the
selected channel; no residual independence is asserted for a general
state-dependent process.

Take the common spatial target ball near A e_1, with A large compared
with the fixed incoming compact radius. For theta in [s/4,s/2],
the inverse mark for every target x and every retained remainder is

    w=(x-x_0-sv_0-R_x)/(s-theta).

Its norm lies in a single fixed annulus [A_-/s,A_+/s]. The selected
mark density is at least c s^(d+sigma), and the inverse spatial
Jacobian is at least c s^(-d). The time interval has length s/4;
the no-additional-selected-jump factor is exp(-C s^(1+sigma)).
Consequently the selected endpoint density on the SAME fixed ball
is at least c s^(1+sigma), uniformly in the incoming phase and the
deterministic additive multiplier. Averaging the independent good
remainder event preserves that lower bound.

This proves an actual common submeasure, not merely a positive
hitting probability or a lower bound depending on each tested point.
The spatial argument works in every dimension because the d mark
coordinates map invertibly to the d target spatial coordinates at
each selected time.

## OJA2. One jump also supplies a full-phase density when d=1

Retain the stronger remainder event sup|R_v|<=1/s, which also gives
|R_x|<=1. Writing a=x_0+sv_0+R_x and b=v_0+R_v, the selected endpoint
map in one dimension is

    (theta,w) -> (a+(s-theta)w,b+w).

On the proposed common rectangle

    |x-A/2|<epsilon,       |sv-A|<epsilon,

one has a bounded by a fixed compact constant and sb bounded by
another such constant. Hence, for fixed sufficiently large A,

    w=v-b is positive and comparable with 1/s,
    (x-a)/(v-b) lies in [s/4,3s/4].

The inverse selected time is theta=s-(x-a)/(v-b), so it is admissible
for all points of the common rectangle and every retained remainder.
The absolute Jacobian is |w|, comparable with 1/s. The resulting
joint density is therefore at least c s^(2+sigma), while the
rectangle area is 4 epsilon^2/s. Its common mass is c s^(1+sigma).

The source correctly declines this FULL-PHASE assertion for d>1:
one time and d mark coordinates do not supply 2d independent phase
parameters there. Its all-dimensional conclusion is spatial only.

## OJA3. The final quiet interval does not bias the additive baseline

The common-feedback law has the literal interlacing construction

    k^c(t,z,w)=a_0(t,w)+b(t,z,w),
    0<=b<=B1_S,       nu(S)<infinity,
    M=B nu(S).

It uses a deterministic additive baseline and a separate independent
Poisson clock of POTENTIAL proposals. Acceptance may depend on the
current state and proposal mark. An event of no ACCEPTED proposal
would generally bias the baseline, but that is not the event used.

At the deterministic time T-s, condition on the actual past. Future
baseline increments are independent of that past, since the baseline
is additive with deterministic characteristics. Future potential
proposals are independent both of that past and of the baseline
increments. Therefore the event of no potential proposal during the
last interval has conditional probability exp(-Ms), and on it the
future is exactly the unchanged additive baseline. No accept/reject
decision or state-dependent survival factor remains on this event.

The complete row has a fixed upper stable bound independent of M.
Conditional on either immutable initial tag, uniform compact-initial
maximal moment bounds therefore provide one compact phase set K with
P(Z_(T-s) in K | I=i)>=3/4. This K is independent of M and of the
feedback field. With

    s=c_0/(1+M),

where c_0 fits the additive lemma and T_-/2, exp(-Ms)>=exp(-c_0).
Every phase in K contributes the SAME additive spatial submeasure
on the LAST interval. Integrating those actual compact events gives
a common endpoint spatial mass c(1+M)^(-(1+sigma)).

No dynamics follows this spatial overlap. This is essential: its
velocity conditionals can differ in d>1, so an earlier spatial-only
overlap could not simply be propagated through arbitrary feedback.
For d=1 the common full-phase component gives the corresponding
full-phase endpoint conclusion.

The argument concerns the specified finite-remainder realization,
not arbitrary raw-Borel infinite-activity laws. For the SOC and FCS
uses, bounded-operator interlacing supplies exactly that realization.

## OJA4. Readout lower bound and the exact gate substitutions

For balanced tags and any common Borel spatial readout F in [0,1],
the common component eta satisfies

    E|F(X_T)-I|
      >=(1/2)integral [F+(1-F)]d eta
      =(1/2)eta(total).

The same identity applies to full-phase F only in the d=1 component
proved above. It requires no regularity of the readout.

SOC's finite rate obeys M_r<=C r^(-sigma). Substituting the improved
component into its already stated common-law fidelity inequality
therefore changes only the communication lower bound, from
r^(2sigma(1+sigma)) to r^(sigma(1+sigma)). The unchanged costs are
the original spatial-readout error, the conditional centered
small-noise Hessian term, and the square root of the exact
completed-law ambiguity action. OJC does not move that action
to another population.

FCS's full-phase clipped raw profile admits this improvement when
d=1. Its common-law fidelity remains conditional on the classical
all-source interface and on paying the POSITIVE core response under
the NEW finite-core sign law. OJC does not infer that interface from
the continuous MRP limit or insert the old TSC curvature budget into
the new law. In d>1 its full-phase FCS statement keeps the previous
two-jump exponent unless an additional spatial-only representation
of the terminal readout is established.

## OJA5. Generic short-time sharpness and its limitation

Start the two additive laws at (+e_1,0) and (-e_1,0). Reaching the
opposite separating half-space by time s requires sup|V|>=1/s.
The upper-stable maximal bound makes each such probability at most
C s^(1+sigma). For any two probability laws, their common mass is
at most mu_+(H^c)+mu_-(H) for any half-space H separating the two
initial positions. Thus their common spatial mass is at most this
same order. Taking both rows equal to the same constant stable row
places the example inside OJC1's hypotheses.

The power 1+sigma is therefore sharp for that generic SHORT additive
interval. This does not establish optimality of the M-dependent
macroscopic common-feedback estimate: communication during the rest
of the horizon may improve the final component. No claim against a
uniform full-target communication theorem is deduced from the
calibration.

All displayed conclusions preserve the original probability mass,
the literal final no-potential-proposal event, the full stable tail,
and their stated spatial/full-phase scopes. The audit found no gap.
