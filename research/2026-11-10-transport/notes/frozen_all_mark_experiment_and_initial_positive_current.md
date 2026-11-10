# A frozen all-mark experiment controls the initial positive current

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **FPI**. Status: new auxiliary statistical lemma; independent
audit requested. This is a synthetic frozen conditional experiment, not an
actual physical jump law or a completed native potential.

## 1. Relation to the existing static experiments

CSM constructs a curvature selector with finite Hellinger information even
when its selected raw mark count is infinite. SCE repairs posterior-score
preservation for a finite-cutoff adaptive two-flag experiment. Its exact
learning derivative is evaluated under the UPDATED history prior. Changing
the cutoff changes its adaptive rule, so that note does not assert a
single consistent full-mark adaptive history.

Here the two conditional rates are instead frozen at the INITIAL readout
and initial posterior. This gives one consistent Poisson experiment on
all mark bands. A matched compensated statistic quantitatively compares
its finite-learning risk reduction with the INITIAL selected current.
No score assertion is made after the synthetic history is revealed.
The experiment differs from SCE's fixed-latent acceptance scheme: repeated
conditional rates have been frozen after averaging over that latent law.

## 2. A binary Poisson experiment with sigma-finite mark intensity

Let I be Bernoulli with u=P(I=1) in (0,1), and write U=u(1-u).
On a sigma-finite mark space (E,nu), let lambda_0,lambda_1 be
nonnegative rates whose restrictions to an increasing exhaustion have
finite integrals. Define

    a=(1-u)lambda_0+u lambda_1,
    b=lambda_1-lambda_0,
    H=int (sqrt(lambda_1)-sqrt(lambda_0))^2 dnu < infinity,
    S=int_(a>0) b^2/a dnu.                                  (FPI1)

Use zero integrand when a=0, where both rates vanish. Cauchy--Schwarz
with weights u and 1-u gives

    (sqrt(lambda_1)+sqrt(lambda_0))^2 <= a/U,
    U S <= H.                                               (FPI2)

Thus S is finite. Conditional on I=i, observe a Poisson random measure
on [0,h] x E with deterministic intensity ds lambda_i(e)nu(de).
This construction exists on the sigma-finite space and its finite-band
restrictions are consistent. Infinite total count is allowed.

Let Q_h be the Bayes Brier risk after observing that full history.
Then

    h U^2 S/(1+h U S) <= U-Q_h
                               <= U(1-exp(-hH)),             (FPI3)
    Q_h >= U exp(-hH).

The first inequality is the new finite-learning comparison used below.
The upper inequality is the standard affinity estimate, reconstructed
here for the present consistent experiment.

## 3. Matched statistic and exact second moment

At a finite mark cutoff define the centered statistic

    Z_h=int_0^h int b/a [dN_s-a dnu ds].

The centering is at the fixed mixture rate a. Under conditional law i,

    E[Z_h|I=i]=h(i-u)S,
    E Var(Z_h|I)=h S.

The first formula uses lambda_i-a=(i-u)b. Therefore

    E Z_h=0,
    Var(Z_h)=hS+h^2 U S^2,
    Cov(I,Z_h)=h U S.                                       (FPI4)

All formulas pass to the full mark space in L2 under the mixture:
the missing-band S tends to zero, its conditional variances average to
h times that quantity, and its conditional means have square of order
h^2 U times its square. This also defines the displayed centered
stochastic integral without requiring int |b| dnu to be finite.
Equivalently, under each tag use its own compensated Poisson integral
plus the finite deterministic mean h(i-u)S.

Since Z_h is measurable with respect to the full observed history,
orthogonal projection and Cauchy--Schwarz imply

    U-Q_h=Var(E[I|history])
         >= Cov(I,Z_h)^2/Var(Z_h)
         =h U^2 S/(1+h U S).                                (FPI5)

If S=0, both sides are zero and the claim is immediate. This argument
does not replace the posterior at positive learning time by its initial
value.

For the other direction, finite-band Poisson laws have affinity
exp(-hH_band/2), by their likelihood expansion. Independence of disjoint
mark bands gives the full product affinity exp(-hH/2). This remains
valid when one rate vanishes on a set: no mutual absolute-continuity
assumption is needed. Relative to a common dominating law with
conditional densities p_0,p_1,

    Q_h/U=int p_0 p_1/[(1-u)p_0+u p_1]
          >=(int sqrt(p_0 p_1))^2=exp(-hH).

The inequality is Cauchy--Schwarz and the denominator has integral one.
This proves FPI3. The same conclusion can be obtained by increasing
finite-band sigma-fields and bounded-posterior martingale convergence.

## 4. Freeze the SCE selector at one common noisy readout

Use SCE's initial common-copy setting. At a readout o let u=P(I=1|o),
U=u(1-u), and for each even mark pair put

    eta_i(o,w)=E[q(Z,w)|I=i,O=o],       0<=eta_i<=M_0,
    a_0=(1-u)eta_0+u eta_1,
    c=U(eta_1-eta_0),
    d=[u(o+w)+u(o-w)-2u(o)]/2,
    e=[(u(o+w)-u(o))^2+(u(o-w)-u(o))^2]/2,
    T_w=2 c d-(a_0+c_0)e,             c_0>=0.               (FPI6)

An indicated linear mark-to-output map may replace w throughout.
All source/receiving values in this frozen current are the specified
ones of its actual initial posterior. Choose M>=2M_0 and define

    G_w=c^2/a_0+c^2/(M-a_0),
    p(o,w)=(T_w)_+/G_w if G_w>0, and zero otherwise.          (FPI7)

The identity T_w=G_+-J with J>=0 gives 0<=p<=1. Its initial
two-flag information gain is exactly pG_w=(T_w)_+.
At u=0 or 1 set p=0 and interpret all subsequent quantities as zero.

On the enlarged mark space (w,flag), freeze the conditional rates

    lambda_i(o,w,+)=p(o,w)eta_i(o,w),
    lambda_i(o,w,-)=p(o,w)[M-eta_i(o,w)].                    (FPI8)

They are deterministic functions of the INITIAL o and tag hypothesis i
for the entire learning interval. They are not recomputed from the
revealed history, nor evaluated along an evolving physical trajectory.

Let

    A(o)=int (T_w(o))_+ nu(dw),
    H(o)=int p[(sqrt eta_1-sqrt eta_0)^2
              +(sqrt(M-eta_1)-sqrt(M-eta_0))^2]nu(dw).

The S of FPI1 for FPI8 satisfies U^2 S=A(o). Thus FPI3 gives

    h A(o)/(1+h A(o)/U) <= U-Q_h(o)
                                      <=U(1-exp(-hH(o))).    (FPI9)

In particular the initial current is compared with a finite-learning
gain on one all-mark experiment. No factor nu(K) or no-event atom
is needed.

## 5. Native positive-copy scale and integrated bound

Suppose the initial copied posterior has the relative paired-curvature
bound used in CSM/SCE:

    |delta_w^2 u|/[u(1-u)] <= C |w|^2/ell^2,   |w|<=ell.

The coefficient bounds, FPI7, and the square-root denominators give

    H integrand <= pG_w/U^2=(T_w)_+/U^2
                  <=M_0 |delta_w^2u|/U,

while the separate large-mark bound is 2M. Hence for the full stable
measure nu(dw)=|w|^{-d-sigma}dw,

    H(o)<=C ell^{-sigma},       A(o)<=U H(o).               (FPI10)

For a genuine kinetic or ballistic copy with effective ell=tau^{1/sigma},
this is C/tau. This only uses the INITIAL common-copy score. The
synthetic posterior after learning need not retain that score.

Let P(do) be the initial finite output population, R=int U P,
and Q_h=int Q_h(o)P(do). Taking h>0 independent of o gives

    exp(-C h/tau) R <= Q_h <= R,
    [h/(1+C h/tau)] int P(do) int (T_w)_+nu(dw)
                                   <=R-Q_h<=R.             (FPI11)

At h=epsilon tau the potential Q_h remains comparable to R, and

    int P int (T_w)_+nu
           <=(1+C epsilon)/(epsilon tau) [R-Q_h].          (FPI12)

These bounds are uniform in finite mark cutoffs, and in fact arise from
one consistent full-mark frozen experiment. They apply to a frozen
binary current whenever its coefficient and copy-score premises hold.

## 6. Exact limitation and next executable obligation

FPI removes a static finite-count normalization and gives a quantitative
comparison with the INITIAL positive current. It does not identify
the experiment with the actual common kinetic law. The synthetic
conditional rates FPI8 have already averaged the latent coefficient;
their repeated marks are conditionally independent given (I,O).
That is different from repeatedly testing one fixed unknown latent Z.

Most importantly, a derivative in learning length h is not a derivative
in native physical time or copy age. Along a varying (c,tau), the
initial population, conditional eta_i, selector p and chosen h all vary.
FPI11 alone does not bound those variations or give a logarithmic
telescope. Its right side has the same critical 1/tau factor if one
replaces the risk reduction by its size R.

A closing use must prove a signed physical/copy derivative for THIS
frozen-experiment potential, retaining changes of the conditional rates,
selector and learning length, or a valid same-prior scale comparison.
Neither is proved here. No full source refit, native receiver trace,
occupation density or target Hölder estimate is inferred.

Exact prior sources read completely:
- CSM, ../../2026-11-09-signed-current/notes/curvature_selected_mark_information_clock.md,
  blob bfd13423a1af65528770783aa64daa8212e48007.
- SCE, ../../2026-11-09-signed-current/notes/static_two_outcome_selection_preserves_copy_scores.md,
  blob 30d4bf1ccdd13ad233d9881c22319e839360a485, with independent audit
  34f0fd67e1546bc065f6d9b1516574a95834334c.
- PMN, ../../2026-11-09-signed-current/notes/probability_mark_normalization_retains_critical_label_action.md,
  blob 07baeac69ee3203a15e67b79a809827a5c9bb664, for the reason a
  bounded potential does not remove moving-scale terms automatically.

This proof was written directly through the functioning GitHub connector
after the local runtime outage. No local execution or numerical test is
claimed. The fixed research deadline remains 2026-11-10 14:34:19 UTC.
