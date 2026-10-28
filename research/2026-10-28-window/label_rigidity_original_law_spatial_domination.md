# Direct original-law domination of time-erased one-dimensional occupation

Date: 2026-10-28. Route requested by `/root`; proof by `/root/label_rigidity`.
Status: complete auxiliary candidate, independent reconstruction requested.
This strengthens the saved TPE crossing conclusion to a direct Lebesgue
lower bound under the ORIGINAL predictable law. It does not reprove the
already established stationary PDE theorem and gives no same-clock overlap.

## OSD1. Exact statement

Let 0<T<infinity, 0<sigma<2, and let the existing conservative one-dimensional
kinetic semimartingale satisfy X'=V, no continuous velocity martingale, zero
symmetric-truncation drift, and predictable increment-even jump density

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma).

History dependence is allowed. Let I be any initial-filtration-measurable
tag, and let A_0 be any event in the initial sigma-algebra such that

    P(A_0)>0,  |X_0|<=R and |V_0|<=R on A_0.                 (OSD1.1)

For every bounded nondegenerate spatial interval J=[a,b], there exists a
constant kappa>0, depending only on sigma,lambda,Lambda,T,R,a,b and P(A_0),
such that the ORIGINAL time-erased occupation obeys

    E[1_(A_0) integral_0^T 1_E(X_t)dt]
                         >=kappa Leb(E intersect J)          (OSD1.2)

for every Borel set E. No reset, modified generator, Markov property,
transition density, phase regularity, or initial moment outside A_0 is used.

For a binary initial label with both masses positive, choose a common R
such that A_i={I=i,|X_0|<=R,|V_0|<=R} has positive mass for each i. Then
each tagged time-erased spatial occupation dominates Lebesgue measure on
every bounded interval, with its own strictly positive constant.

## OSD2. A single controlled large jump on either half-interval

Choose a large velocity parameter L and a small cutoff ratio epsilon in (0,1/4),
in the order specified below. Use two fixed finite original-jump channels:

    J_-(w)=lambda |w|^(-1-sigma) 1_{|w+L|<L/16},
    J_+(w)=lambda |w|^(-1-sigma) 1_{|w-4L|<L/16}.              (OSD2.1)

Mark them by independent uniforms and thinning J_-/K or J_+/K, without
changing the original continuation. Their deterministic rates q_- and q_+
satisfy q_pm>=c_sigma lambda L^(-sigma), with c_sigma>0 the smaller of the
two fixed rescaled annular integrals. Both channels are supported above
the cutoff epsilon L.

On a half-interval [s,s+T/2], let B_pm be the event of precisely one original
jump larger than epsilon L, that jump being selected from J_pm and occurring
in its first quarter [s,s+T/8]. Require no other original jump larger than
epsilon L anywhere in that half-interval. The total large-jump intensity
is at most

    Q=(2 Lambda/sigma)(epsilon L)^(-sigma).

Bounded-hazard survival before and after the first selected jump, followed
by compensation, gives conditionally on the full past at s,

    P(B_pm | F_s)>=q_pm (T/8) exp(-QT/2).                    (OSD2.2)

No conditional Poisson law for the original process is asserted. The proof
uses the deterministic lower selected intensity, the deterministic upper
total intensity, and the conditional survival bound after the selected
stopping time, exactly as in CHX2.

Let M^s be the original compensated small-jump martingale, with increments
|w|<=epsilon L, started from zero at s. Evenness makes every finite annular
compensation drift zero. The conditional second-moment bound and Doob give

    P(sup_(s<=u<=s+T/2)|M^s_u|>L/64 | F_s)
                       <=C_sigma Lambda T epsilon^(2-sigma)L^(-sigma).
                                                                    (OSD2.3)

First choose epsilon so small that the coefficient in (OSD2.3) is at most
one half of c_sigma lambda/(8e). Then choose L sufficiently large that
QT/2<=1. Subtracting (OSD2.3) from (OSD2.2) gives for

    G_pm=B_pm intersect {sup |M^s|<=L/64}

the uniform conditional lower bound

    P(G_pm | F_s)>=p_L,
    p_L=c_* T L^(-sigma)>0,                                 (OSD2.4)

where c_*>0 depends only on sigma,lambda,Lambda.

All these events may be defined in the harmless mark-enlarged filtration.
Their original path consequences and conditional probability bounds pass
back to the original filtration. Original coefficients need not be independent
of their own past, and no future original motion has been replaced.

## OSD3. Sequential conditioning pays two rare events correctly

Use G_- on [0,T/2] and G_+ on [T/2,T]. Their selected jump times satisfy

    s_1 in [0,T/8],  s_2 in [T/2,5T/8],
    W_- in [-17L/16,-15L/16],
    W_+ in [63L/16,65L/16].                                  (OSD3.1)

Conditional on F_(T/2), the second event still has probability at least p_L,
whatever happened during the first half. Therefore

    P(G_- intersect G_+ | F_0)>=p_L^2.                        (OSD3.2)

This sequential estimate is essential. A direct subtraction of one global
small-martingale failure probability of order L^(-sigma) from a two-jump
probability of order L^(-2sigma) would not prove a positive lower bound.

On G=G_- intersect G_+, write M(t) for the cumulative small-jump martingale
relative to time zero. Each half contributes at most L/64, so

    sup_(t<=T)|M(t)|<=L/32,
    V_t=V_0+M(t)+W_-1_(t>=s_1)+W_+1_(t>=s_2).               (OSD3.3)

The exact original even jump decomposition justifies this identity for all
sigma in (0,2). Large jumps are retained as finite sums; no finite first
absolute moment at infinity is needed.

## OSD4. Deterministic geometry of the successful path

Enlarge L, retaining (OSD2.4), until L>=16R. On A_0 intersect G, every live
velocity has magnitude at most 4L. Between s_1 and s_2 the velocity is negative,
and after s_2 it lies between 2L and 4L. These bounds follow directly from
(OSD3.1)--(OSD3.3), with errors R+L/32 and the two mark widths.

The midpoint position has the upper bound

    X_(T/2)
      <=R+(T/2)R -(15L/16)(3T/8)+(T/2)(L/64)
      =R+(T/2)R-11LT/32
      <=R-5LT/16.                                           (OSD4.1)

The terminal position has the lower bound

    X_T
      >=-R-TR-(17L/16)T+(63L/16)(3T/8)-TL/32
      =-R-TR+49LT/128
      >=-R+41LT/128.                                        (OSD4.2)

Choose L still larger so that the right side of (OSD4.1) is below a and the
right side of (OSD4.2) is above b. Such one fixed finite L exists for every
T,R,a,b. Since V remains negative from the midpoint until the second jump,

    X_(s_2)<=X_(T/2)<a.

Position does not jump at s_2, and it then moves strictly monotonically with
2L<=V<=4L until T, ending above b. Thus every successful path crosses all of J
during this final monotone segment, while its speed is bounded above by 4L.

For every Borel E, the one-dimensional change-of-variables formula on this
bi-Lipschitz segment yields

    integral_0^T 1_E(X_t)dt
          >= integral_(s_2)^T 1_(E intersect J)(X_t)dt
          >=(4L)^(-1) Leb(E intersect J).                    (OSD4.3)

Equivalently this follows from the Lipschitz primitive of 1_(E intersect J)
and the absolutely continuous chain rule. There is no assumption that the
earlier portion of the path is monotone.

Combining (OSD3.2) and (OSD4.3) proves (OSD1.2), with the explicit positive
choice

    kappa=P(A_0) p_L^2/(4L)
          =P(A_0)c_*^2 T^2 L^(-1-2sigma)/4.                 (OSD4.4)

## OSD5. Exact immutable-label corollary and its limitation

Suppose I takes both binary values with positive probability and, for one
Borel chi:R->{0,1},

    I=chi(X_t) for dt tensor P-almost every (t,path).           (OSD5.1)

The two tagged time-erased spatial occupations are carried by the disjoint
sets {chi=0} and {chi=1}. OSD1 says both dominate Lebesgue measure on the same
nondegenerate interval J. The first domination forces Leb(J intersect {chi=1})=0,
and the second forces Leb(J intersect {chi=0})=0, a contradiction.

Thus no nontrivial time-independent spatial label survives under the actual
law. The corresponding qualitative conclusion was already established in TPE,
which also treats arbitrary scalar Borel partitions in BV translating and
rotating affine frames. The new assertion here is the direct original-law
Lebesgue domination for every bounded interval and every existing predictable
stable-comparable kinetic law.

The two crossings need not occur at the same physical time. Therefore
(OSD1.2) gives no lower common part for time-retaining projected occupations
and no contradiction for a general moving label chi(t,X_t). It must not be
used to erase the physical-time coordinate in LSP or CSO.

In higher dimensions the same argument applies to every fixed scalar
projection e.X, because the projected jump density is one-dimensional,
increment-even, and stable-comparable with dimension-dependent constants.
It does not give full-dimensional spatial Lebesgue domination in d>=2.

## OSD6. A moving label cannot have a common pointwise temporal right trace

The same direct crossings give the following additional proper-class
exclusion in dimension one. Suppose the exact immutable label has the form

    I=chi(t,X_t) for dt tensor P-almost every (t,path),

with chi jointly Borel and binary. If there is an interior physical time s,
a positive-Lebesgue-measure bounded set E of spatial points, and a finite
pointwise right limit

    lim_(t down to s, t>s) chi(t,x)=ell(x)
                                  for Lebesgue-a.e. x in E,  (OSD6.1)

then the label cannot be nontrivial. The same assertion holds if the limit
in (OSD6.1) excludes one common deterministic Lebesgue-null time set N.
No spatial regularity of chi or ell is assumed.

Proof. Enclose E in a bounded interval J and choose delta_n down to zero
with s+delta_n<T. Apply OSD2--OSD4 on [s,s+delta_n], conditioning on the
entire original filtration at s. Each initial label still has positive
probability, and compact exhaustion supplies a finite common phase box
of positive mass for both labels at that time. For each label i and n there
is a positive-probability monotone crossing of J inside this short interval.
Intersect with the full-probability event of exact label visibility and
choose one such path. Its final monotone segment has a bi-Lipschitz inverse
crossing time t_(i,n)(x), x in J. Hence

    chi(t_(i,n)(x),x)=i for Lebesgue-a.e. x in J,
    s<t_(i,n)(x)<s+delta_n.                                  (OSD6.2)

The pathwise exceptional times have null image in x because the crossing
path is Lipschitz. The same observation discards a fixed null time set N
if it is present in the trace assumption. Take the countable intersection
of these full-Lebesgue-measure spatial sets over i,n. On that intersection
inside E, (OSD6.1)--(OSD6.2) force ell(x)=0 and ell(x)=1, a contradiction.

In particular, a label whose actual temporal sections are cadlag or
regulated for Lebesgue-a.e. x cannot be immutable and nontrivial. This
excludes genuine time dependence beyond a fixed spatial label, but is still
an additional temporal trace hypothesis.

The distinction between actual representatives and dt dx equivalence is
essential. A change on a general spacetime Lebesgue-null set can change the
label along a singular actual occupation. Thus one may not substitute a
temporally regular dt dx representative without verifying that it agrees
on the actual occupation. A common deterministic null time set is harmless
because the occupation's time marginal is dt; that is the limited exception
explicitly allowed above. Mere temporal approximate continuity in Lebesgue
measure, which any bounded measurable section has almost everywhere, does
not supply the pointwise trace used by the crossing curves.

## OSD7. What the randomized crossings actually average

The successful paths have a useful exact disintegration. Fix one tag i and
the event G constructed above, including its initial compact restriction.
For x in J, let tau_x be the inverse of the final monotone crossing segment.
Define its time-retaining suboccupation, restricted to x in J, by

    nu_i(dt,dx)=E[1_{I=i,G} 1_{s_2<t<T} delta_(X_t)(dx)]dt.

On J the change of variables gives, for every nonnegative Borel test f,

    integral f(t,x) nu_i(dt,dx)
      =integral_J E[1_{I=i,G} f(tau_x,x)/V_(tau_x)]dx.        (OSD7.1)

The inverse crossing map is measurable; jump times and other derivative
exceptions affect only a null set of x on each Lipschitz path. Hence the
x-marginal density is

    r_i(x)=E[1_{I=i,G}/V_(tau_x)],
    P(I=i,G)/(4L)<=r_i(x)<=P(I=i,G)/(2L)                     (OSD7.2)

for Lebesgue-a.e. x in J. This proves genuine spatial averaging, but the
normalized conditional time measure

    k_i(x,dt)=r_i(x)^(-1)
                 E[1_{I=i,G} V_(tau_x)^(-1) delta_(tau_x)(dt)]

need not have a time density by this calculation. The original jump-time
intensity cannot simply be substituted for the distribution of the later,
adaptively evolved crossing time tau_x.

An exact moving label forces k_i(x,.) to be carried by {t:chi(t,x)=i}.
Thus the two conditional crossing-time measures are mutually singular for
Lebesgue-a.e. x. A positive common part for them on a positive-measure set
of x would contradict the label, but it is not established here. Formula
(OSD7.1) is the exact averaging available; it is not a barycenter-to-density
argument for the time coordinate and does not upgrade OSD6 to approximate
temporal traces.

## Inputs and verification scope

- The actual-law characteristics and finite-channel marking conventions were
  inspected in LSP and its independent reconstruction.
- The full saved `moving_one_dimensional_partition_exclusion_20261027a.md`
  was read; this proof preserves and does not replace its stronger BV-frame
  qualitative exclusion.
- The conditional hazard/Doob proof is reconstructed here, not imported from
  a transition-density or support theorem.

The decisive new verification points are the sequential payment in OSD3,
the deterministic two-jump geometry, and the fact that all lower bounds are
under the unchanged original law. Independent audit remains requested.
