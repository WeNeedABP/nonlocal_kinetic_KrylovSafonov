# A common short slab with linear first-source fidelity

Date: 2026-11-03. Author: `/root/trace_geometry`.
Status: auxiliary actual-law selection lemma; independent audit
requested. This is a FIRST-source-conditioned cohort, not PCT's
repeated-event terminal-age tilt.

## GSL1. Actual law, original fidelity, and one finite channel

Fix a macroscopic interval `[a,b]` inside the retained original
horizon. Let I be an immutable initial label with two events
`{I=i}`, i=0,1, of probabilities p_i>0. The original continuous
profile supplies the actual martingale M_t. Write

    R_t=|M_t-I|,
    delta_i=E_P[R_b | I=i].                           (GSL1)

The proof only requires R to be a nonnegative integrable
submartingale and the labels to be known at time a. Thus it pays the
UNTRUNCATED original error whenever GSL1 is available. In the sharp
family, `delta_0+delta_1<=C alpha` is the original L1 fidelity
premise; it is not inferred merely from an L2 estimate.

Choose one genuine deterministic annular source channel j_A of rate
lambda>0, and let tau be its first event strictly after a. Its count
has deterministic compensator in the FULL retained filtration, so
tau-a is exponential with parameter lambda and is independent of
the information at a, including I. The actual event carries its
original source mark and original postfuture.

If a uniform residual lower row is wanted before birth, choose the
channel strictly below the given lower row, for example at most
half of that row on the source annulus. Then `K-j_A` still has the
corresponding positive stable lower bound. The estimates below do
not require dropping the remaining small or large jumps.

## GSL2. Disjoint first-birth events pay a common good launch

Let ell>0 be fixed. Partition an initial portion of `[a,b]` into
disjoint consecutive intervals

    I_j=(s_j,t_j],   t_j-s_j=ell h,
    j=0,...,N-1,
    N=floor((b-a)/(ell h)).

Assume h is small enough that `N ell h>=(b-a)/2`. Put

    E_j={tau in I_j},
    kappa_j=exp[(tau-s_j)/h] on E_j,
    z_j=E_P[kappa_j 1_Ej]
       =integral_(s_j)^(t_j)
           exp[(r-s_j)/h] lambda exp[-lambda(r-a)]dr. (GSL2)

The same z_j is the conditional expectation given either initial
label, because the source future is independent of the information
at a. Each z_j is positive. Also

    sum_j z_j>=q_0:=1-exp[-lambda(b-a)/2]>0.           (GSL3)

For each j and i define the honest tilted path law

    dQ_(i,j)/dP
       =1_(I=i) kappa_j 1_Ej /(p_i z_j).              (GSL4)

The event E_j and its weight are known at time t_j. Conditional
submartingality gives

    E_P[1_(I=i) kappa_j 1_Ej R_(t_j)]
       <=E_P[1_(I=i) kappa_j 1_Ej R_b].              (GSL5)

The events E_j are DISJOINT, because tau is one first event. Hence
`sum_j kappa_j 1_Ej<=exp(ell)` pathwise. Summing GSL5 yields

    sum_j z_j sum_(i=0,1) E_(Q_(i,j)) R_(t_j)
       <=exp(ell)(delta_0+delta_1).                   (GSL6)

Therefore at least one deterministic COMMON slab j_* satisfies

    sum_(i=0,1) E_(Q_(i,j_*)) |M_(t_j*)-i|
       <=exp(ell)(delta_0+delta_1)/q_0.               (GSL7)

The constant is independent of h. This proves a genuine linear
`O(alpha)` original-profile fidelity estimate on a selected short
slab. The same selected slab works for both labels, rather than
selecting a different launch separately for each color.

At the actual distinguished birth, optional conditioning at tau
gives the same bound:

    sum_i E_(Q_(i,j_*)) |M_tau-i|
       <=sum_i E_(Q_(i,j_*)) |M_(t_j*)-i|.             (GSL8)

No factor `1/h` appears, and no conditional expectation is evaluated
at a fabricated ordinary-time receiving value. If only bounded
fidelity tests are needed, GSL7--8 of course imply their clipped
versions. Their proof did not require a bounded R.

## GSL3. Exact retained chronology of the selected law

Fix the selected slab and abbreviate s=s_j, t=t_j. At its left edge,
the law under Q_(i,j) is exactly the original law conditional on

    I=i and no selected source in (a,s].              (GSL9)

Indeed the conditional expectation of the future weighted first-
source event given F_s is a deterministic constant times the
indicator of no earlier source. That indicator has conditional
probability `exp[-lambda(s-a)]` under each label. In particular the
left-edge conditional density has no h-dependent blowup. Original
moment and error bounds transfer with the fixed factor
`exp[lambda(b-a)]/p_i`, or its label-conditioned version.

The scaled distinguished time r=(tau-s)/h has density

    f_h(r)= exp[(1-lambda h)r]
             /integral_0^ell exp[(1-lambda h)u]du,
    0<r<ell.                                         (GSL10)

Conditional on r, its source mark has the original probability
`j_A(w)nu(dw)/lambda`. Before tau, all ORIGINAL unselected jumps
remain with their actual predictable compensators; the selected
channel is suppressed until its forced first event. Its remaining
row is `K-j_A`. This follows either by conditioning the deterministic-
rate marked Poisson channel or by the selected-only density-martingale
argument in FPM. No compensator of an unselected test has a cross
bracket with that density.

In an enlarged chronological filtration which reveals the born flag,
the forced source has hazard given by f_h divided by its remaining
tail, and occurs once before t. At tau insert its actual source mark.
AFTER tau the full original selected future is used. This last claim
also follows directly from GSL4: its entire likelihood is F_tau-
measurable, so conditional post-tau expectations are original ones.
The initial retained history in GSL9 and the realized postphase are
not discarded or replaced by a phase-semigroup assertion.

The path law is absolutely continuous with respect to the original
marked law. Thus it retains every original almost-sure ordinary
whole-graph property and every pointwise continuous profile identity
in their original scope. The original U is not asserted to be a
martingale before the forced birth under this changed law; GSL7
pays the error by its original-law submartingale argument instead.

## GSL4. What this improves, and what it does not

CBT4 concerns a prescribed launch and a repeated-event PCT tilt.
From a sole original mean-error premise it correctly incurs
`epsilon/h+O(h)`. GSL changes TWO features explicitly: it selects
a launch from a fixed macroscopic family and caps the source history
at its one first event. Neither is a hidden improvement of CBT4 for
the same law. A start-averaged version for PCT can also be obtained
using its unbounded source count, as in ACB, but that has its own
count/fidelity budget and its genuine terminal faces.

The selected first-source law has the same short-slab ballistic
error mechanism as CBT: the prebirth row K-j_A and postbirth row K
obey the original upper bound, and one genuine source mark is kept.
The time density is GSL10 instead of the exact PCT density. This
retains fixed-open and Lipschitz ballistic tests in their precise
scope. It supplies no uniform lower bound for changing Borel sets.

The left-edge phase laws for the two labels may remain spatially
separated. Neither GSL7 nor the one-source ballistic picture supplies
a positive overlap coupling of those laws. Moreover the constant
`q_0^(-1)` matters: if the source annulus is moved to very large
marks so that its rate tends to zero, this constant diverges like
`1/[lambda(b-a)]`. A putative geometrical gain cannot treat that
rare-source cost as fixed.

Finally the tilt, its moment chart, and its actual endpoints must
be derived for THIS first-event law before applying a specific
PCT/LMT chart theorem unchanged. GSL does not assert that its
physical first-born population is a positive normal subcurrent in
an independently constructed chart. The source-sensitive fidelity
gate is improved in the displayed common-good-slab scope; spatial
communication, the current identification, and the full target
remain unresolved.

## Dependencies and provenance

- SCT and FCM7 supply the inherited capped first-source postvalue
  principle. GSL uses it with disjoint deterministic slab events and
  retains both original terminal and actual birth fidelities.
- FPM supplies the full-filtration selected-channel conditioning
  argument which preserves unselected compensators.
- PCT/CBT supply the distinguished-source chronological viewpoint
  and the precise fixed-open versus Borel-transfer distinction.
- ACB `copy_averaged_cohort_bridge_and_true_faces.md` independently
  treats start-averaged repeated-event PCT laws. GSL's chosen common
  slab and first-event cap are an explicit separate refinement.
