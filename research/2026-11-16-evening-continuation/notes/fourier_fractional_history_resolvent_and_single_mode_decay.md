# A contracting fractional history norm and all-contrast single-mode decay

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: **FHR26**, version 2 (provenance-only revision).
Status: v1 independently audited NO_GAP_FOUND by /root; exact audit
`audits/root_audit_fractional_history_resolvent.md`, blob
`ca0380dc4b2849c4355430df143126cb08e54f4e`.
The complete v1 is preserved in `versions/` at blob
`25e41ea8f0be6185da6a0e23cf4d4edb15ab789b`.

The positive frequency representation admits a genuinely summable history
norm at every strict amplitude ratio. The norm retains the actual joint
law of the next stable clock and its physical mark. Its one-step norm is
1+C alpha as alpha decreases to zero. The resulting consequence here is
time-averaged decay of EACH spatial Fourier mode. A spatial lattice sum,
an actual density, and common-coefficient communication do not follow
from the estimates proved in this note.

**Prior-result reconciliation:** the single-mode decay consequence was
already proved in WPI/PTF/FMR, and FMP14 proves it at full physical
activity for the BROADER arbitrary timewise Fourier-measure class.
It is not a new coefficient regime or a new main nonconcentration
theorem. The separately reconstructed contribution here is the direct
near-one `W^(alpha,1)` seminorm for the TRUE unnormalized history
densities. The inspected older proofs use a Whitney interval reference,
negative-width moments and a likelihood Holder bound; they do not state
FHR14--19. Exact comparisons and versions appear at the end.

## 1. Exact class and conclusions

Use the outgoing-phase class of TCS26/ACF26 on T_x^d times R_v^d:

    q(t,x,v,w)=a0+epsilon sum_j 1_(B_j)(w)
                   cos(n_j.x+(zeta_j-t n_j).v),          (FHR1)

where a0>0, kappa=|epsilon|<a0, n_j belongs to Z^d, zeta_j belongs
to R^d, the finitely many physical mark sets B_j are pairwise disjoint
and even, and their union has finite stable intensity. All other marks
retain the full a0 baseline. The stable Levy measure is normalized by

    int (1-cos(eta.w)) nu_sigma(dw)=|eta|^sigma,
    0<sigma<2.

Let rho=kappa/a0<1. The genuine full physical law exists by the same
finite-intensity perturbation/interlacing construction used in TCS26.
Let Phi(t;n,eta) be its characteristic function, allowing more generally
an initial finite signed measure of total variation M. No moment or
initial density premise is imposed.

There is alpha>0 depending only on d,sigma,a0,rho such that, for every
h>0 and N=|n|>=2,

    int_h^(2h) |Phi(t;n,0)| dt
       <= C_h M N^(-alpha)(1+log N)^(alpha/sigma),       (FHR2)

    int_h^(2h) |Phi(t;n,0)|^2 dt
       <= C_h M^2 N^(-alpha)(1+log N)^(alpha/sigma).     (FHR3)

Constants are independent of the number, sizes and shapes of the mark
sets, and of all phase frequencies. In particular either right side
can be replaced by C_(h,beta) M or M^2 times N^(-beta) for any beta<alpha.
The unperturbed case kappa=0 follows directly from the stable kinetic
multiplier; the proof below concerns 0<rho<1.

The stronger intermediate fact is a contracting norm of the complete
interaction histories. For

    D_alpha(f)=int_R int_R |f(t)-f(u)|/|t-u|^(1+alpha) dt du,

and an initial observation-time density f>=0, each exact next-clock,
physical-mark and retained-interaction split has norm at most

    rho (1+C0 alpha)                                  (FHR4)

on the integral of D_alpha over histories. C0 is structural and does
not depend on the history or alpha in a fixed sufficiently small range.
Choose alpha>0 with rho(1+C0 alpha)<1. This is an actual convergent
positive history resolvent, not a fixed-Taylor-order estimate.

## 2. An elementary fractional Hardy constant of order alpha

For 0<alpha<=1/4 and nonnegative f in L1(R) with D_alpha(f)<infinity,

    int_R f(t)|t-T|^(-alpha) dt <= 2 alpha D_alpha(f)    (FHR5)

for every T in R. The numerical constant 2 is convenient rather than
optimal. Here and below point values on null sets are immaterial.

Translate T to zero and initially take a smooth compactly supported f.
In the defining double integral restrict to |u|>=A|t|, with A=16,
and replace |f(t)-f(u)| by f(t)-f(u). The resulting lower bound is

    D_alpha(f) >= [ 2(1+1/A)^(-1-alpha) A^(-alpha)/alpha
                    -(2/A)(1-1/A)^(-1-alpha) ]
                  int f(t)|t|^(-alpha)dt.

For alpha<=1/4 the bracket is greater than 1/(2 alpha).
The first term integrates the farther u variable against f(t); the
second integrates |t|<=|u|/A against f(u). Both changes are absolutely
integrable for the current compact smooth f.

Convolution by a positive approximate identity does not increase
D_alpha. A smooth cutoff at radius R adds at most C R^(-alpha)||f||_1
to its seminorm. These facts follow directly by the triangle inequality
and the integrable difference of the cutoff. Approximation and Fatou
therefore extend FHR5 to the stated L1 class.

For an interval I of length l, direct integration also gives

    D_alpha(1_I)=4 l^(1-alpha)/[alpha(1-alpha)].         (FHR6)

The factor alpha in FHR5 is essential to the resolvent below.

## 3. The exact full-clock channel and its variation

At a fixed retained frequency history, let eta in R^d be the current
velocity frequency and H in R^d its free drift per unit backward age.
The next FULL baseline clock and its physical mark have joint law

    P_(eta,H)(dc,dw)
      =a0 [1-cos((eta+cH).w)]
          exp[-a0 int_0^c |eta+rH|^sigma dr]
                                         dc nu_sigma(dw),
    c>0.                                               (FHR7)

This is the clock BEFORE any phase-frequency shift. Its total mass is
one whenever (eta,H)!=(0,0), since the integral of its mark density
is the derivative of the displayed survival function and the integrated
hazard tends to infinity. When eta=H=0, put all mass at the no-event
atom c=infinity. That atom is never retained as an interaction.

Fix any 0<gamma<min(1,sigma). There is a structural C_gamma such that

    ||P_(eta,H)-P_(eta',H)||_TV,L1
       <= C_gamma min(1,
             (|eta-eta'|/(|eta|+|H|^(1/(1+sigma))))^gamma). (FHR8)

If the denominator is zero use the bound 2, with zero distance giving
zero. The notation TV,L1 means the full total variation norm (at most
2 for two probability laws), rather than its half-normalization.

Here is a direct verification including the small and large marks.
Stable scaling and the elementary cosine difference give

    int |cos(y.w)-cos(y'.w)| nu_sigma(dw)
       <= C_gamma |y-y'|^gamma (|y|+|y'|)^(sigma-gamma).
                                                            (FHR9)

To check this, split |w| at (|y|+|y'|)^(-1) and
|y-y'|^(-1). In the first part use
|cos(y.w)-cos(y'.w)|<=C |y-y'|(|y|+|y'|)|w|^2;
in the middle use |y-y'||w|; in the last use 2. The logarithm when
sigma=1 is absorbed by the strict choice gamma<1. The same power
bound applies to ||y|^sigma-|y'|^sigma|.

Set R=|eta|+|H|^(1/(1+sigma)) and, when R>0, change variables
c=R^(-sigma)s and w=R^(-1)z. The joint stable density FHR7 is
unchanged in form, with xi=eta/R and K=H/R^(1+sigma), where
|xi|+|K|^(1/(1+sigma))=1. If |eta-eta'|/R<=1/4, both normalized
parameter pairs stay in one fixed compact set away from (0,0).
Affine norm equivalence gives, for either pair,

    int_0^s |xi+rK|^sigma dr >= c min(s,s^(1+sigma)).    (FHR10)

For delta=|eta-eta'|/R, FHR9 bounds the difference of the mark
intensities by C delta^gamma(1+s)^(sigma-gamma). The difference
of the integrated hazards is at most
C delta^gamma s(1+s)^(sigma-gamma). The inequality
|exp(-A)-exp(-A')|<=|A-A'|exp(-min(A,A')) and FHR10 make
both resulting joint-density differences integrable in s, with total
at most C delta^gamma. For larger delta use the probability bound 2.
This proves FHR8. No frequency-dependent physical mark cutoff is used.

Suppose now the current frequency depends on the observation parameter
by eta(t)=A-tS, with A,S,H fixed along this retained history. If S=0
the channel is independent of t. Otherwise set

    T=(A.S)/|S|^2.

Then |eta(t)|>=|S||t-T|. In particular FHR8 gives

    ||P_t-P_u||_TV,L1 <= C min(1,(|t-u|/|t-T|)^gamma),   (FHR11)

with the usual harmless convention at T. In several dimensions this
T is the closest-point parameter of the affine line; an actual zero
of eta is not needed. If H=0 and eta(T)=0, the no-event atom occurs
at one Lebesgue-null parameter value. If the entire history has
eta=H=0, its no-event law is constant and its interaction part is zero.

## 4. The near-one history-split estimate

Let P_t(dy)=p_t(y)dm(y) be a probability channel satisfying FHR11;
the common sigma-finite data measure may include a no-event atom.
For f>=0 in L1 with finite D_alpha, define f_y(t)=p_t(y)f(t).
For each pair t,u, the elementary estimate

    int |f(t)p_t(y)-f(u)p_u(y)|dm(y)
       <= |f(t)-f(u)|
           +min(f(t),f(u)) ||P_t-P_u||_TV,L1             (FHR12)

retains the SMALLER density value. This is the point at which replacing
the smaller value by f(t) on all pairs would lose the result.

For 0<alpha<gamma, the second term in the integrated seminorm obeys

    int int min(f(t),f(u)) ||P_t-P_u||_TV,L1
                          |t-u|^(-1-alpha) dt du
       <= C[1+(gamma-alpha)^(-1)]
                           int f(t)|t-T|^(-alpha)dt.     (FHR13)

Indeed first take pairs whose distances to T are comparable, between
one half and twice each other. Their separation is at most three times
|t-T|. The bound FHR11, with the trivial bound used when the separation
is not small, gives C(|t-u|/|t-T|)^gamma. Bound the smaller density
by f(t) and integrate the separation up to 3|t-T|; this costs
C(gamma-alpha)^(-1) f(t)|t-T|^(-alpha).

For the remaining pairs, say |u-T|>2|t-T|, use the smaller density
bound by f(u), the FARTHER point. The separation is comparable to
|u-T|, while the entire nearer-t interval has length |u-T|. Its
integration therefore costs only C f(u)|u-T|^(-alpha). There is
NO 1/alpha tail. Reverse the roles for the other remaining region.
This proves FHR13 and explicitly uses the retained minimum in FHR12.

Combining FHR5, FHR12 and FHR13 gives, for
0<alpha<=alpha_*:=min(1/4,gamma/2),

    int D_alpha(f_y)dm(y) <= (1+C0 alpha)D_alpha(f).     (FHR14)

The constant C0 depends only on the channel constant and gamma. This
is stronger than a generic fractional product bound: its norm tends
to the exact mass-preserving norm one as alpha decreases to zero.
No lower bound on p_t or on individual history probabilities is used.

## 5. Retained histories and the positive frequency process

For fixed observation t and initial spatial mode n, use the positive
frequency representation of the absolute Duhamel words. The backward
age starts at b=0 with spatial frequency n and velocity frequency zero.
After signed labels (j_r,e_r), e_r in {+1,-1}, let

    S=sum e_r n_(j_r), Z=sum e_r zeta_(j_r),
    H=n+S, eta(t)=bH+Z-tS.                              (FHR15)

At this history the next clock and physical mark are exactly FHR7.
Independently retain the event with probability rho. It is an interaction
only if w lies in the union of the B_j; the disjoint mark determines j,
and its sign is chosen with probabilities one half. Otherwise kill the
frequency process. On retention, add the signed outgoing frequency
(n_j,zeta_j-t n_j), at the TRUE new age b+c. This updates FHR15 exactly.

Thus the total interaction rates are kappa A_j(eta)/2 per sign, and
the remaining nonnegative killing rate is

    a0|eta|^sigma-kappa sum_j A_j(eta),
    A_j(eta)=int_(B_j)(1-cos(eta.w))nu_sigma(dw).

This is the same auxiliary Fourier representation as UWO26 Section 2.
It is not a replacement of the actual physical generator or a truncated
physical process. In particular the waiting symbol is always evaluated
BEFORE its frequency shift.

Keep the actual continuous clocks and physical marks in the data history.
For a starting observation density f(t), let f_Hist(t) be the resulting
UNNORMALIZED density after exactly j retained interactions, without
stopping it at the observation horizon. For fixed history, its next
channel has the affine form FHR15. The gate w in the fixed mark union
and the label/sign selection depend on data and this retained history,
not on t separately. Applying FHR14 and then discarding killed data gives

    int_(j-history data) D_alpha(f_Hist)
       <= [rho(1+C0 alpha)]^j D_alpha(f),                (FHR16)

    int_(j-history data) f_Hist(t) <= rho^j f(t).        (FHR17)

These statements are proved recursively using the exact conditional
channel at EACH history. They do not assert independent actual waits.
All correlations between the common observation time, earlier clocks,
labels and the current frequency stay inside f_Hist. No normalization
by a small history mass is performed.

Explosion before killing has probability zero, since the chance of j
successive retained interactions is at most rho^j. Consequently the
full positive word representation is legitimate at strict reserve.
For the actual law in FHR1, absolute values of its Fourier word factors
are bounded by this positive process, whence

    |Phi(t;n,0)| <= M P^t(the frequency process is alive at age t).
                                                            (FHR18)

The superscript t records that t is the fixed parameter in the outgoing
frequency shifts. We integrate that same parameter using FHR16; it is
not resampled after a history.

Choose alpha in (0,alpha_*] so small that

    r_alpha:=rho(1+C0 alpha)<1.                         (FHR19)

For example additionally require rho C0 alpha<=(1-rho)/2. Then
the sum of the history seminorms in FHR16 is bounded by
D_alpha(f)/(1-r_alpha), at every fixed strict contrast.

## 6. The actual horizon is retained before positive majorization

Take f=1_[h,2h]. We do NOT multiply the history densities in FHR16 by
the indicator b<t, or claim a small fractional norm for that boundary.
Instead apply the following pathwise implication to the genuine
finite-horizon frequency process first.

Fix an integer J>=1 and put ell=h/J. If a path is alive at age
t in [h,2h], then either it has already made at least J interactions,
or one of its fewer than J preceding interevent intervals, including
the final free interval up to age t, has length at least ell. In the
latter case, at some prefix j<J with age b_j<t, the next FULL clock
has waiting time at least ell. Given that exact prefix its probability
is

    exp[-a0 int_0^ell |eta(t)+uH|^sigma du].             (FHR20)

The event b_j<t and any other restrictions can now be dropped only as
a positive upper bound on this UNION. This is the sole enlargement
of the actual waiting-age simplex in the argument. No norm of its
indicator is used or needed. Thus actual survival is bounded by
rho^J plus the sum over j<J of the exact untruncated prefix densities
times FHR20. The bound includes prefixes later than the horizon only
on its enlarged right side.

Affine norm equivalence yields

    a0 int_0^ell |eta+uH|^sigma du
       >= c[ell |eta|^sigma+ell^(1+sigma)|H|^sigma].      (FHR21)

For any prefix with |H|>=N/2, FHR20 is at most
exp[-c ell^(1+sigma)N^sigma]. Summing FHR17 over prefixes integrates
this contribution to at most

    h exp[-c ell^(1+sigma)N^sigma]/(1-rho).              (FHR22)

For all other prefixes, |S|=|H-n|>=N/2. Put
T_Hist=((bH+Z).S)/|S|^2. Then |eta(t)|>=|S||t-T_Hist|.
The elementary pointwise bound

    exp[-c ell N^sigma |t-T_Hist|^sigma]
       <= C_(alpha,sigma) N^(-alpha)ell^(-alpha/sigma)
                                      |t-T_Hist|^(-alpha)

and FHR5 show that its integral against f_Hist is at most

    C alpha N^(-alpha)ell^(-alpha/sigma) D_alpha(f_Hist).

The center is allowed to depend on the complete retained prefix. Sum
FHR16 and use FHR19. Combining with the at-least-J interaction event
and FHR22 proves the explicit estimate

    int_h^(2h) P^t(alive at age t)dt
      <= h rho^J
         + h exp[-c (h/J)^(1+sigma)N^sigma]/(1-rho)
         + [C alpha D_alpha(1_[h,2h])/(1-r_alpha)]
                         N^(-alpha)(J/h)^(alpha/sigma). (FHR23)

All first-clock and later-clock correlations are retained in the
history seminorm on the right. In particular no sup-before-sum packet
or artificial independent waiting law occurs in FHR23.

Choose J of order 1+log N, with its constant large enough that
rho^J<=N^(-2alpha). The second term then decays faster than any
fixed inverse power of N. FHR6 and the final term prove FHR2 through
FHR18. Finally |Phi|<=M, or directly the positive survival bound,
proves FHR3. Low spatial frequencies can be absorbed into C_h.

## 7. What this resolves and what it does not

FHR14 is an exact positive one-step bound whose norm approaches one.
FHR16--19 genuinely sum all interaction orders for EVERY rho<1, on
the stated history norm. The clock law remains the full stable one;
even mark dependence and fixed outgoing phase labels are preserved.
This addresses the resolvent issue exposed by ACF26 without deriving
a fictitious simplex factorial or imposing monotone physical scales.

The consequence established here is single-mode decay averaged over
positive physical time. It is uniform over the finite outgoing-phase
proper class and over the initial finite measure. It is stronger than
merely proving that each fixed Taylor coefficient has such a decay.

However the norm is one-dimensional in the observation parameter t,
with n fixed. Summing FHR3 over an entire d-dimensional spatial block
by this estimate alone loses its number of lattice points. No claim
of L2 spatial density, an overlap of two actual laws, arbitrary Borel
label routing, or the unrestricted classical target is made.

A useful next obligation is to combine the contracting time-history
norm with a spatial column or lattice norm without destroying the
near-one factor. The inherited fixed-order lattice localization still
supplies information not contained in FHR23. Alternatively one can ask
whether this uniform all-order time-Fourier decay gives a direct
communication criterion at a weaker norm. Either implication requires
its own proof.

## Provenance

- TCS26 v1, blob `094d76e2b37a50ce824fb5d25022ebdc122c27a1`, and ACF26 v1,
  blob `09f827b0385eb485262575435cbbd0ca34382c6c`, fix the exact outgoing
  class, Fourier convention and pre-shift word geometry. Their root
  audits are `b20bd30323aa4c0e80187dc639e3fc90e46996f1` and
  `c1f8e31774a649e5bea61a227c39d040d1ffef75`.
- UWO26 v1, blob `c9f324ec23647575af06fdb9086d66cd27ada3bd`, records
  the killed frequency row contraction and the distinct raw-frequency
  Lp obstruction. The present norm includes observation-time history
  regularity and is not that obstructed raw-frequency norm.
- The fractional Hardy, exact-clock variation, near-one split and
  full-history estimates above are derived in this note; the actual
  mode-decay CONSEQUENCE is independently recovered from the narrower
  FHR1 class rather than claimed as a new result regime.

The following complete sources were then read to reconcile that distinction:

- WPI v1, `alternate_whitney_reference_intervals_give_full_law_spatial_power_nonconcentration.md`,
  blob `2973016110a34394105d2222f94bbc72d4601e3b`, proves the same
  outgoing-phase single-mode conclusion and already has the near-one
  Whitney negative-width factor `C_beta<=exp(C beta)`. Its iterated
  object is a constructed uniform-interval reference and its likelihood,
  not the true-history fractional seminorm FHR14.
- HTI v1, `alternate_full_affine_holding_transitions_have_bounded_external_time_information.md`,
  blob `0b8044d177f4f4d61410c673bde3827a345b3464`, proves joint clock/mark
  reference domination and uniform-prior Renyi bounds. It explicitly
  leaves iteration under nonuniform true posterior priors open. FHR14
  is a different norm in which that particular iteration is legal.
- PTF v1, `alternate_recorded_physical_times_allow_timewise_fourier_routing.md`,
  blob `8e9a5b77ad8741b2d02ae86656658b522e001d1e`, handles arbitrary
  time-dependent finite phase labels by recording physical interaction
  times and paying one initial kinetic-width loss. FHR1 is narrower.
- FMR v1, `alternate_bounded_fourier_measure_rows_have_spatial_power_nonconcentration.md`,
  blob `68d9efd70150f679283e132eb511add385a67936`, extends that actual
  single-mode conclusion to timewise continuous Fourier kernels.
- FMP v1, `research/2026-11-16-continuation/notes/fourier_measure_full_activity_martingale_problem.md`,
  blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`, proves existence and
  uniqueness for its strict-reserve Fourier-measure class, removes the
  physical-activity restriction, and states the broader same single-mode
  conclusion as FMP14. Its independent audit is blob
  `0b02deaf61f031ad5797c7af79dff6864a9435e5`.

This comparison supports a new direct seminorm mechanism relative to
these inspected sources. It is not an exhaustive claim that no related
fractional norm occurs anywhere else in the repository.
