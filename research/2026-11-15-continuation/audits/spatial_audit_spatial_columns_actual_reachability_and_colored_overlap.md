# Fresh audit of spatial columns plus actual reachability giving colored overlap

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND in the stated full-mark CFE proper class.**

## Exact binding and review scope

Reviewed COR v1 in full:
`../notes/alternate_spatial_columns_and_actual_reachability_force_colored_overlap.md`,
blob `3d17ea88e389a9af4124d16c2ca9294b9ff7e42a`.

I did not derive COR's column-to-overlap argument or its two-mark
steering construction before receiving this version. I authored the
inherited fresh MTS audit. I reopened complete CFE and AFC, the complete
NCM note, and NLA's exact source construction and natural-law fidelity
statements. CFE/CFR's Fourier proof is an inherited separately audited
input, not relabeled as freshly re-proved by this audit.

Exact inherited bindings checked:
CFE `507aa2ee372ac5c58b9d1588c354b09478fbb8e7`,
its audit `0cda352b824a9775f9060191e44cad8fd29bcde4`,
AFC `e8911003f79a18cefee97b453b59452e7c199a2e`,
NCM `31486bd63d25acf9b11c776f089dc4fd977e7c5e`,
NLA `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.

## 1. Actual full-law reachability

The two nominal times t/4 and t/2 give remaining flight times 3t/4
and t/2. Substitution of the two displayed marks cancels the A e_1
term exactly and leaves the prescribed target y. The displayed
large choice of A makes the second mark comparable to A uniformly
over all compact starting and target data. Both mark balls therefore
stay uniformly away from zero and have stable measure bounded below
by c zeta^d A^(-d-sigma).

The chosen time and mark windows are disjoint, contained in (0,t),
and make their deterministic endpoint error less than r/4 after
the stated harmless numerical adjustment. Forcing exactly one upper
proposal in each box with u<=lambda/Lambda, and no other proposal
above the split, has precisely the positive exponential-Poisson
lower bound in COR8. Those two proposals are accepted at EVERY
state. No acceptance probability conditioned on an unknown future
state is substituted.

At finite perturbation activity one can realize the split on
independent noises. Explicitly, outside an even finite-intensity
perturbation set the additive row is the baseline; inside that
set use a smaller state-independent positive row and the remaining
finite positive proposals. Separating marks at the steering radius
then gives independent large upper proposals and small driving
noises. Conditioning on the entire large UPPER configuration leaves
the small driving noises unchanged. The coefficients are still
predictable in the small-noise filtration with that deterministic
configuration as a parameter. This justifies the conditional
martingale bracket in COR9 even though the residual path depends
on the two forced marks.

Original increment evenness removes the finite-annulus truncation
drift. The small bracket is at most C Lambda h delta^(2-sigma).
The conditional L2 maximal inequality with threshold r/(8h) can
therefore be made successful with probability at least 3/4 by a
structural choice of delta. The residual position error is at most
2h times that threshold. Thus the lower bound is an event in the
complete law, with no large-mark deletion or survival conditioning.

CFE's approximation restores the baseline at small marks. It has
the same original lower and upper bounds, so the steering constant
is independent of that approximation cutoff. MTS's actual-law
coupling passes a smooth cutoff supported in B_r and equal to one
on B_(r/2), preserving the lower bound. The steering split and the
approximation cutoff are correctly kept distinct.

## 2. Mixing the actual columns over births

CFE/AFC supplies the required L1-time C_b^alpha column norm for
every alpha<1/4, uniformly over the initial phase point. A physical
time shift changes the fixed zeta center to zeta-s xi and shifts
the time amplitudes; it preserves the exact fixed-envelope class.

For every source time s, the common J is contained in [s+h,s+2h].
Tonelli and Minkowski therefore give COR11 for each normalized
finite birth mixture. Jointly measurable densities can be obtained
directly by absolute Fourier inversion of the mixture, avoiding
a source-dependent exceptional-time issue. The probability lower
bound COR12 then holds at every time where that density exists.
No initial phase density or moment is inserted.

## 3. Common good times give a quantitative overlap

The union of the two norm-exceptional time sets has measure at most
2 C_alpha/L, hence at most |J|/2 by the chosen L. At each remaining
time, the first density has a point in B_(1/2)(0) with value at
least a; its alpha-Holder norm puts it above a/2 on the stated
structural ball of radius r_*.

The second density is at most L there. Consequently
min(f_0,f_1)>=(a/(2L))f_1 on that ball, and actual reachability gives
the same positive mass lower bound for the second color. This uses
no small-radius power lower bound: kappa(r_*) may be arbitrarily
small but is a fixed positive structural number. A measurable
selection of the center is unnecessary because the resulting
integral inequality is pointwise at every good time with the same
constant. The restoration of source masses and integration in time
give exactly COR13.

## 4. Endpoint ground and decoder statements

NCM2 applies to the complete original even row, without an unweighted
first velocity moment. The compact initial velocity support and
upper birth-mass bound let one choose one large velocity radius for
which the integrated tail of BOTH colors is below eta_0/2.

Restricting the observation to that ball gives subdensities. The
displayed minimum inequality subtracts their two missing tails from
the unweighted overlap. Since the endpoint ground has a positive
minimum on the chosen ball, the full weighted spatial measures
dominate those submeasures and inherit eta_g>0. Boundedness of g
also preserves absolute continuity of the spatial projections.
No process is stopped.

The scalar Bayes-risk minimum ab/(a+b)>=min(a,b)/2 is correct.
Thus the same arbitrary measurable spatial decoder has the
claimed risk floor without any regularity, convergence, or
incoming-trace assumption.

## 5. Native interface and limitations

NLA9 is explicitly on the complete unstopped natural first-product
cohort. NCM1 supplies the per-color compact sender mass, and the
product receiver gives compact phase birth subfamilies of positive
mass. NLA7's whole-prefix density equals endpoint g(V_t)/a_0 times
an exponential bounded above and below on the fixed horizon.
Restricting to compact births decreases its nonnegative error
integral. Hence the COR weighted risk contradicts vanishing NLA9
fidelity IF the SAME original continuation rows satisfy CFE uniformly
and the required common old-source strip lies inside the native
fidelity horizon.

Those qualifications are essential and are retained in the source.
The theorem does not show that GSM's folded row preserves a fixed
Fourier envelope or the structural small contrast. It proves actual
SPATIAL colored overlap in that proper class, not full-phase
overlap, arbitrary-row regularity, or the unrestricted target.

No revision was required. This audit was saved through the GitHub
connector after the local execution environment became unavailable;
no local write or unavailable computation is claimed.
