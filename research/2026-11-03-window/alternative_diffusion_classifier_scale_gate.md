# The remaining sharp-profile classifier ratio in the diffusion route

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: exact audit of the available classifier estimates, not a
counterexample to a stronger original-profile argument.

## DCG1. Normalization and a geometrically feasible copy scale

Fix the target order 0<sigma<2. Suppress original marks larger than a
small physical velocity radius R and run the retained law for physical
time tau_R=R^(sigma-2). Normalize time by tau_R, velocity by one, and
position by tau_R. The normalized row is

    R^(sigma-2) 1_(|w|<=R) k |w|^(-d-sigma),

so its maximal jump is R and its covariance is uniformly elliptic.
The finite suppression likelihood is bounded above by exp(C R^-2),
exactly as SD3. The initial normalized phases remain in a fixed compact;
their spatial coordinates shrink by tau_R^(-1).

CGL's Gaussian power estimate is available at normalized copied horizons
h0>=C_* R^2. Its physical spatial Gaussian width is comparable to

    delta_phys=tau_R h0^(3/2).

For h0=R^theta this tends to zero precisely when

    theta>2(2-sigma)/3.

There is a nonempty interval 2(2-sigma)/3<theta<2. Thus the geometric
requirement of small PHYSICAL spatial noise is compatible with the
coarse Gaussian Lindeberg bound. This compatibility by itself does not
pay the binary classifier error.

## DCG2. The sharp exponent survives in the classifier denominator

Let U_alpha be the SAME original sharp profile and let q_alpha(t,x)
be a velocity receiver average of its clipped values. Suppose, on the
actual retained population and after all velocity/source flags have
been specified, one has an absolute receiver estimate

    integral_good |q_alpha(t,X_t)-I|dt <=D_R alpha.   (DCG2.1)

Here D_R is allowed to depend on the fixed cutoff; this is the type of
linear-alpha information delivered by the bounded likelihood or DLS.
The original sharp spatial modulus is

    |q_alpha(t,x)-q_alpha(t,y)|
              <=exp(C0 alpha)|x-y|^(alpha/(1+sigma)). (DCG2.2)

This is written in physical position. In normalized position its
prefactor is multiplied by tau_R^(alpha/(1+sigma)).

If the near-zero/near-one classification threshold is e in (0,1/8),
their PHYSICAL spatial separation is at least

    r_e=[(1-2e)exp(-C0 alpha)]^((1+sigma)/alpha).

For the Gaussian error at width delta_phys to be small in a uniform
near-set classifier, one takes e at most a constant times

    alpha S_R,    S_R=log(1/delta_phys).

With that admissible choice, Markov's inequality applied to (DCG2.1)
produces the receiver term

    C D_R/S_R.                                      (DCG2.3)

The factor alpha has canceled. Sending alpha to zero first, with R
fixed, does not remove D_R from this term. With h0=R^theta,

    S_R=[3theta/2-(2-sigma)] log(1/R)+O(1).

Thus the available explicit envelope D_R<=C exp(C R^-2), used as an
upper-bound constant, does not give a vanishing classifier estimate on
this polynomial copied scale. This is a limitation of that AVAILABLE
bound, not a lower bound on the actual risk or a proof that D_R must
grow exponentially on the true family.

In particular a statement that "C_R alpha is absorbed by choosing alpha
smaller at each fixed R" is insufficient for this specific trace: its
classification threshold also has size alpha times the spatial logarithm.

## DCG3. What PST actually uses

PST5's original-law O(alpha) receiving bound uses three precise facts:

1. The ORIGINAL U(t,Z_t) is an exact martingale with terminal absolute
   prediction error O(alpha), including its overshoot.
2. The weighted source clock samples ACTUAL receiving jumps. Capping
   it at past mass one bounds its pathwise mass by two.
3. The receiving weight cancels the FULL original row on two expanding
   velocity balls. Its sampling rate is proportional to R_v^(-sigma),
   and the rare saturated-clock flag is discarded before threshold
   division.

Under a no-large-proposal law the original profile generally acquires
a finite drift, and removed receiving marks are no longer actual events.
One cannot apply PST5.1 unchanged to those virtual receivers. Transferred
positive full-original-row receiving energy remains a useful budget, but
quadratic energy of size D_R alpha alone supplies only a square-root
absolute error unless an additional near-extremal argument is proved.
It does not automatically reproduce the linear-alpha capped POSTvalue
identity with an R-independent coefficient.

DLS2--5 does reconstruct the changed-law source and stopped profile
fidelity through a downward one-sided drift. Its exact inequality has
the form j<=q_R Y+e_R. The discounted supermartingale pays the drift,
but undoing the discount retains exp(q_R T). DLS5 explicitly reruns the
classifier with its ORIGINAL alpha-scale denominator and retains this
cutoff-dependent factor. Therefore redoing that proof directly under
the changed law is an already checked action, not by itself a cure for
the ratio in (DCG2.3).

## DCG4. A simple endpoint diagnostic for the loss factor

The following finite-state example is only a diagnostic for generic
martingale/overshoot transfer, not an admissible kinetic row or a target
counterexample. Start at A and jump once to an absorbing B at rate q.
For alpha>0 define

    U(t,A)=alpha(exp(qt)-1),    U(t,B)=-alpha.

Then partial_t U(t,A)+q[U(t,B)-U(t,A)]=0, and U(t,B) is constant.
Thus M_t=U(t,Z_t) is an exact original martingale, M_0=0, and

    E|M_t|=2alpha(1-exp(-qt))<=2alpha,
    E[M]_T=alpha^2(exp(qT)-1).

If alpha<=exp(-qT), its range lies in [-alpha,1] and its original
quadratic variation is at most alpha. Suppressing that one channel
leaves the path at A and produces

    E_suppressed |M_T|=alpha(exp(qT)-1).

This shows why exact original martingality, a linear-alpha endpoint
budget, and a small negative overshoot do not alone imply a cutoff-
independent linear-alpha coefficient after suppression. It does not
rule out improvement using the full receiving geometry or the actual
kinetic equation, which are absent from this diagnostic.

## DCG5. Exact reopening requirement

CGL supplies a new quantitative coarse occupation estimate. To use it
with the original sharp family, one still needs an estimate that avoids
(DCG2.3), for example an original receiver/profile trace whose effective
coefficient is o(log(1/R)) at the feasible physical noise scale, or a
different information balance paying the lower copied face without this
near-zero/near-one classifier. No such statement is proved here.

## Exact inspected sources

* SD, `../../fixed_order_small_jump_diffusion_occupation_20261027a.md`,
  594586eb126f0f7e219687fdefefd6939fffda12, entirely read.
* PST, `../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
  3bbea01809952f61915f6758eaa86d7ff5164f93, entirely read; especially
  PST2.6, PST3.2--3 and the exact capped POSTvalue identity PST5.1--5.4.
* DLS, `../2026-10-30-window/cutoff_downward_scalarization_linear_rate.md`,
  4720d89cb3be3ae937a8e9641c4c021af403046c, entirely read.
* SGM, `../2026-10-30-window/cutoff_kinetic_scale_gaussian_comparison.md`,
  6980ce4e8cde88f6e69b307609f688544cbc0020, entirely read; its different
  scalarization comparison already records an analogous explicit
  exponential-cost versus logarithmic-classifier gate.
* CGL, `alternative_coarse_gaussian_density_lindeberg.md`,
  30ccb3719267ffb6905b01a80228fee0fa2039a1; new coarse Gaussian density
  estimate whose independent audit remains separate.
