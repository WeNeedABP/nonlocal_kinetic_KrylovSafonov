# Source gauges survive a retained subclock that leaves lower activity

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: complete conditional extension of LRC/SRG/TCP; independent audit
requested. It pays a recorded labeled-source premise for the clock
convention stated here. It does NOT apply to the full complementary
non-A clock, and does not close the physical-current contraction.

## RSG1. An unchanged physical law and disjoint fresh categories

Let the original unmarked actual path/control be fixed in law before
any new marking seeds are added. Its even predictable jump density is
K_t(w), with stable lower/upper bounds on a fixed small ball and the
inherited upper control elsewhere. Let j(w)dw be a deterministic even
outer-channel Levy measure with

    0<=j(w)<=theta lambda |w|^(-d-sigma),   theta<1,

on that ball, supported where the original row exists. Assume more
generally everywhere that the remaining density K_t-j is nonnegative
and retains a fixed lower stable floor on the small ball. Let

    a(w)dw=q Gamma(w)dw

be a finite compact A receiving channel, with a<=K_t-j. The receiver
may be singular at zero, as in SRG. At each original jump w assign
fresh disjoint categories with probabilities

    p_A=a(w)/K_t(w),     p_B=j(w)/K_t(w),
    p_rest=1-p_A-p_B.

Zero-denominator locations have no original jump mass and can be
assigned arbitrary harmless values. These categorical choices are
independent over original jumps conditional on the COMPLETE original
unmarked path/control. They do not enter that original control.

The outer B process has deterministic compensator j(w)dw dt. It may
carry an additional deterministic mark q with joint intensity
J(dq,dw)dt and w-marginal j(w)dw. The A count is finite and has
compensator a(w)dw dt. Their marginal laws and actual original paths
are not changed by refining the rest category later.

## RSG2. Three different outer labels

The conclusions below distinguish these observations.

(a) A finite full marked outer clock: all its times, physical marks w,
and any extra q labels on the fixed horizon.

(b) An infinite full marked outer Poisson random measure, with all
(t,q,w) points retained, interpreted through its increasing finite-band
sigma fields. The outer channel must be a Levy measure; finite bands
can be chosen with finite intensity and whose union contains every
nonzero mark.

(c) The coarser unmarked Gaussian clock containing only (t,q), when
J has a Gaussian-mixture representation. This is obtained by discarding
w from (a) or (b), not by changing the actual law.

For example, under GLOBAL stable lower bounds, a fixed fraction of a
symmetric stable density can be selected as j. Its usual Gaussian
variance mixture gives a deterministic infinite (t,q,w) Poisson measure
and an unmarked variance clock. Under a bounded-increment original law,
one must instead use a channel supported in its admitted mark ball;
a Gaussian mixture may then have truncated physical marks. No exact
Gaussian endpoint claim is made in that case. The source-gauge argument
below needs only the deterministic channel and retained lower floor,
not Gaussianity.

## RSG3. Remaining compensators survive full outer conditioning

For a finite band of the outer channel, let L be a bounded nonnegative
functional of its complete clock on the horizon. Its Doob martingale
in the augmented actual filtration depends only on the observed outer
past and the deterministic future outer Poisson law. It jumps only at
outer times. Every localized compensated test of the REMAINING jump
measure has zero quadratic covariation with it, because the two jump
categories are disjoint and neither has a continuous martingale part.
The product formula preserves the remaining compensated identities
under the likelihood L. This is TGI2's argument, with the actual row
response retained.

For the full infinite outer PRM, let C_n be increasing finite-band
clock sigma fields and let L be bounded and measurable in the full
clock. Put L_n=E[L|C_n]. Then L_n is bounded by the same constant and
converges to L in L2 and almost surely. Apply the finite-band identity
to each L_n. Localize the remaining compensated test to make its
martingale increments integrable (or square integrable); bounded
convergence then passes the weighted martingale identities to L.
Testing clock cylinders and disintegrating proves that, under almost
every full marked outer-clock conditional law, the remaining jump
measure has its original predictable compensator

    [K_t(w)-j(w)]dw dt.                                  (RSG1)

This includes its actual dependence on the physical history and the
now known outer clock. Its small-jump lower floor and upper bounds
survive pathwise. Conditioning only the coarser (t,q) clock follows
by the tower property. At no point is the remaining row made
deterministic or its endpoint distribution Gaussian.

## RSG4. The exact categorical fresh-seed identity

Let P denote the complete original unmarked path/control and let C_B
be the full marked outer clock. Together they identify which original
jump indices have category B and which do not. At every non-B jump,
the conditional A probability is exactly

    p_A^*=p_A/(1-p_B)=a(w)/[K_t(w)-j(w)].               (RSG2)

At B jumps it is zero. Conditional on (P,C_B), the A indicators at all
remaining jumps are INDEPENDENT Bernoulli variables with these
probabilities. This is the elementary categorical conditional law on
each finite set of original jump indices. Passing through a measurable
countable enumeration of the original jumps proves the infinite
product version by finite-cylinder conditioning. Extra q labels at B
points do not change it, because they are sampled inside the B category.

This is the decisive difference from a full complementary non-A
clock. Here infinitely many unobserved remaining jumps still compete
for category A. The outer clock does not identify the A events. If
one instead reveals every non-A physical jump, RSG2 is unavailable and
none of the following source bounds is asserted under that convention.

## RSG5. Conditional LRC/SRG estimates with uniform constants

Fix the same Borel base set S and put A_t=1_S(t,X_t). It is predictable
because X is continuous. Let N_A count all A-category jumps,
W_A=2^(-N_A), and retain the all-mark A births on S. The recent weight
is the same actual C_h as in LRC, and the whole population uses 2-W_A.

Under a full marked outer-clock conditional law, run LRC's proof on
the REMAINING jumps, with probability p_A^* and density K-j. Namely set

    J_h^*(t)=sum_(t-h<u<=t, non-B) A_u p_A,u^*,
    Q_T^*=sum_(u<=T, non-B) p_A,u^*.

RSG1 gives exactly the compensated jump-killing formula and
integral p_A^*(K-j)dw=q. RSG2 gives the exact fresh-seed product

    E[C_h(t)|P,C_B]
      =(1/2)sum_(t-h<u<=t,non-B) A_u p_A,u^*
                    product_(v<u,non-B)(1-p_A,v^*/2)
      >=(1/2)exp(-Q_T^*)J_h^*(t).                       (RSG3)

The killing-symbol lower bound, the exponential moment of Q_T^*,
and the negative-moment argument therefore have the SAME form as
LRC/SRG, with the retained lower constant substituted for lambda.
Their constants are uniform over the outer clock. Known outer jumps
can change the physical path and hence A_t; that is permitted in the
actual predictable killing argument and adds no missing term.

For example a general SRG gauge scriptL, with z_h/scriptL(z_h)=K/h,
gives, for every fixed 0<p<1 and the corresponding admissible receiver,

    integral_S (b_h^c)^(-p) d rho^c
                                 <=C_p scriptL(z_h)^p,       (RSG4)

for almost every full marked clock c. Here rho^c is the original
physical occupation under that clock, and b_h^c is the actual recent
density relative to rho^c after averaging only A seeds. Source times
are in the same fixed interior band as SRG. Power and log-integrable
receivers retain their more explicit h-rates. Exponential cohorts
still dominate e^(-1) times the recent rectangular cohort.

## RSG6. Labeled source logarithms and common observation

Let O_c be any common Markov observation for the old/recent/source
pair which has the uniform physical-velocity shift moderation needed
by TCP: compact receiving increments change its kernel by at most a
fixed factor. The fixed rational velocity observation, with any common
spatial smoothing, is the principal example. A clock-dependent Gaussian
convolution of that SAME rational observation preserves its vertical
shift moderation. No unrelated observation or physical direction is
substituted.

RSG4 and the split-source Jensen argument in SRG/TCP give, conditionally
on c, the same negative receiving-source logarithm bound. If a conditional
source mass is tiny, its normalization cost is of the form M log(C/M),
which is uniformly bounded over 0<=M<=C. Thus integration over c gives

    integral S_rec,ext log_-(n_h,ext/mu_ext)
                         <=L_rec log scriptL(z_h)+C,          (RSG5)

with the FULL outer label retained. The constants do not depend on
the clock realization or on the common spatial smoothing width.
As in TCP, use the source-restricted denominator before coarsening
and pay its comparison with the whole denominator by the elementary
finite-mass logarithmic bound.

The coarser (t,q) clock version follows also directly by conditional
Jensen for the negative inverse moments and positive observation.
One is not interchanging a nonlinear physical current with clock
averaging: only the convex source-density estimate is coarsened.

## RSG7. Two-channel preservation and the exact limitation

Suppose a first divergent cohort and the outer subclock have already
been fixed with a categorical budget leaving a lower stable floor.
Add SRG's small singular receiver as a refinement of the remaining
category. This preserves the joint marginal of the original path,
first-channel labels, and outer clock EXACTLY. Both component whole
populations still lie between rho and 2rho under each clock, so TCP's
entropy comparison and source domination apply with the label retained.
Choose the slow gauge using the unchanged first component's divergent
entropy (or its unchanged unlabelled lower bound). Then RSG5 becomes
subleading compared with the actual labeled two-channel divergence.

The budget assumption is explicit. A previously saturated first
receiver cannot automatically be combined with a new positive outer
channel on the same marks. For a bounded first receiver near zero,
one can choose the infinite outer subclock supported in a sufficiently
small mark ball and leave room for the singular auxiliary receiver;
for an exact full Gaussian variance clock, the required global budget
must already hold. No silent rescaling of a frozen first channel is
performed.

This closes a labeled-source premise for a RETAINED LOWER SUBCLOCK
convention. It neither pays MFC's current-versus-terminal heat direction
mismatch nor establishes strict entropy absorption. CIS still excludes
a generic pointwise raw-information cap. The full complementary non-A
clock remains a different observation for which fresh A seeds can be
identified, and RSG must not be cited as solving that earlier convention.

Inputs: lower_activity_quantitative_retained_coverage.md;
lower_activity_singular_receiver_gauges.md;
lower_activity_two_channel_entropy_preservation.md;
carrier_packing_two_gaussian_hidden_innovation.md, TGI2.

## RSG8. Matching conditional Fourier averaging for an infinite subclock

The same full marked infinite-clock convention also supports CFA's
unweighted Fourier estimate. This extension needs a precise subtraction:
when sigma>=1 the selected physical marks must NOT be summed absolutely.
Let S_B be their symmetric-truncation Levy integral with deterministic
compensator j(w)dw dt. Its compensated small-jump part has finite L2
bracket on each compact horizon; its large jumps are locally finite.
It has a cadlag version measurable in the full marked outer PRM.

Under that full clock, regard its realized cadlag path as known and put

    Vtilde_t=V_t-[S_B(t)-S_B(t0)],
    Xtilde_t=X_t-integral_(t0)^t[S_B(u)-S_B(t0)]du.

Then Xtilde'=Vtilde. The remaining compensated jumps have density K-j
by RSG3. Their symmetric small-mark truncations converge in conditional
L2 with a uniform tail bracket bound C epsilon^(2-sigma), so Vtilde
is a semimartingale with precisely those remaining characteristics
under almost every conditional law. No new continuous martingale or
drift is introduced in the limit. The original V under full-clock
enlargement need not itself be a semimartingale: a known infinite-
variation selected path is being added to Vtilde. CFA/RTA is applied
to Vtilde, not to that possibly non-semimartingale sum.

Consequently the unweighted conditional time-L2 spatial Fourier bound
of CFA holds with this complete infinite marked subclock retained,
after its fixed positive elapsed margin. The original X differs by
a known absolutely continuous spatial path and hence only by a
unit-modulus temporal Fourier phase. A global lower floor gives the
global version; a local floor uses the same CPC small-horizon scope.
Finally, coarsening from full (t,q,w) marks to the (t,q) clock is a
conditional expectation in the Hilbert space L2(dt); Jensen preserves
the uniform bound. No Gaussianity of the remaining endpoint is used.

Thus the retained-lower-subclock source gauge and conditional Fourier
averaging can be placed on the SAME actual clock convention. This
compatibility still provides neither the unmatched current/terminal
heat comparison nor a strict entropy coefficient.
