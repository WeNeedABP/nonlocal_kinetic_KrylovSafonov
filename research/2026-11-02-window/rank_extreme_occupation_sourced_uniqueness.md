# Extreme controlled occupations preserve the graph and identify dominated source continuations

Date: 2026-11-02. Author: /root/rank_source, developing the Choquet and
randomized-source suggestions of /root.
Status: candidate theorem with complete auxiliary proof; independent
audit requested. Its conclusions are stated below without asserting a
universal Borel-right family. The exact Hölder target is not resolved.

## EOS1. The global compact convex class

Retain ABR's scalar bounded-jump setup, compact metrizable even-row
action space K, and controlled generator A^k on
D=C_c^infinity(R^2)+constants. Fix a finite horizon [0,T] and the
original initial phase probability mu_0, with

                mu_0(|x|+|v|^6)<infinity.

Let C be the set of pairs (mu,xi) such that:

- mu is a weakly continuous probability curve on [0,T], starting at
  this FIXED mu_0;
- xi is a positive finite measure on [0,T] times R^2 times K, with
  time-state marginal dt mu_t(dz);
- for every f in D and every t,

 mu_t(f)-mu_0(f)=integral_[0,t] A^k f(z)xi(ds,dz,dk).       (EOS1)

The control distribution is retained as a measure on K. It is not
replaced by its mean row when defining C. This distinction will be
essential in EOS3.

No artificial moment or cost budget is imposed on C. The moment bound
needed for compactness follows from the row itself. With
W=1+sqrt(1+x^2)+v^6 and the concave smooth cutoffs in ABR4,

          A^k chi_R(W)<=C chi_R(W), uniformly in k,R.

EOS1 and Gronwall give mu_t(chi_R(W))<=exp(Ct)mu_0(chi_R(W)). Fatou
therefore gives

                 sup_(t<=T) mu_t(W)<=C_T mu_0(W).          (EOS2)

This estimate holds for EVERY member of C. In particular it does not
exclude the positive perturbations used later by imposing a saturated
external bound.

The class is convex and compact metrizable in the product of uniform
weak convergence of mu_t and weak convergence of xi. Indeed EOS2 gives
uniform tightness. For each f in a countable smooth determining core,
the functions t->mu_t(f) are equi-Lipschitz, because
sup_(z,k)|A^k f(z)|<infinity. A diagonal Arzela--Ascoli argument, followed
by the uniform tightness, gives uniform weak compactness of the curves.
The action space is compact, so the xi are tight as well. Their
time-state marginal identity passes to the limit. The generator is
bounded jointly continuous in (z,k), and xi has Lebesgue time marginal;
therefore the integral up to t in EOS1 also passes to the limit. This
proves closedness and compactness.

One may embed this class in the locally convex product of the real
continuous functions t->mu_t(f_j), and the weak measure coordinates
xi(g_j), for countable separating test families. Thus it is a compact
metrizable convex subset of a locally convex topological vector space,
as required by the Choquet theorem.

Every point of C has an actual cadlag martingale realization. Disintegrate
xi=dt mu_t eta(t,z,dk) and apply the exact Kurtz--Stockbridge
Corollary 1.12 used in ABR. ABR's proper Lyapunov cutoff argument pays
physical compact containment. The resulting law has the phase curve
mu and the Borel barycentric feedback row. This observation also
reconstructs all the kinetic characteristics, H6 bounds and, after
buffering, the small-mark concentration consequences on each component.

## EOS2. Use the original deterministic feedback occupation as barycenter

ABR supplies a whole-graph actual law with the original marginals mu
and deterministic Borel feedback row bar k(t,z). Its controlled-FP
point is

       xi(dt,dz,dk)=dt mu_t(dz) delta_(bar k(t,z))(dk).     (EOS3)

In particular it is a member of C. Suppose its ordinary graph is
v=u(t,x), with u Borel. Apply the metrizable Choquet theorem to the
point (mu,xi). There is a probability pi on extreme points
(mu^theta,xi^theta) of C whose barycenter is (mu,xi).

The precise primary theorem checked in this run is Bishop--de Leeuw,
*The representations of linear functionals by measures on sets of
extreme points*, Annales de l'Institut Fourier 9 (1959), Theorem 4.2,
printed pages 316--317:

https://www.numdam.org/item/AIF_1959__9__305_0.pdf

It supplies a probability carried by the extreme points of a compact
metrizable convex set. No nonmetrizable boundary assertion is needed.

## EOS3. Barycentric equality preserves BOTH Borel supports

Define the nonnegative Borel costs on time-state-action space

 c_1(t,x,v,k)=1_(v!=u(t,x)),
 c_2(t,z,k)=1_(k!=bar k(t,z)).                           (EOS4)

Their integrals against xi are zero. Choquet barycentric equality for
the xi-coordinate is equality of finite Borel measures: continuous
test functions determine those measures. Tonelli therefore extends
that equality to each cost in EOS4. Hence, for pi-almost every theta,

 integral c_1 dxi^theta=integral c_2 dxi^theta=0.          (EOS5)

Fix one such extreme point. Then

 xi^theta=dt mu^theta_t(dz)delta_(bar k(t,z))(dk),
 mu^theta_t{v=u(t,x)}=1 for almost every t.               (EOS6)

Thus the component retains the SAME Borel phase row and the SAME
physical graph, although its marginal curve can differ from the
original one. Its initial phase distribution remains exactly mu_0.

This argument does not require the zero-cost subclass to be closed.
Compactness belongs to the GLOBAL controlled-FP class. Zero Borel
cost passes through equality of the barycentric occupation measures,
not through a weak limit of zero-cost laws. Retaining the full action
measure in EOS3 ensures that c_2 really has zero cost; retaining only
the mean row would not suffice.

Use EOS1's superposition to choose an actual law P for this component.
Write mu_t for mu^theta_t from now on, L_t=A^(bar k(t,.)), and
m(dt,dz)=dt mu_t(dz). The law solves this fixed deterministic-feedback
martingale problem. Its own genuine annular source can be attached as
in ABR5. No assertion is made that it retains the old path histories.

## EOS4. Extremality forces homogeneous dominated-flow uniqueness

Let rho^1_t and rho^2_t be finite nonnegative weakly continuous
solutions of the SAME fixed-row forward equation on [s,T], with
rho^1_s=rho^2_s and rho^i_t<=C mu_t. Their masses need not be one.
Set delta_t=rho^1_t-rho^2_t after s and zero before s. Then delta is a
weakly continuous signed solution of the homogeneous forward equation
on [0,T], with zero initial measure and zero total mass.

For sufficiently small epsilon>0,

 mu^+_t=mu_t+epsilon delta_t,
 mu^-_t=mu_t-epsilon delta_t                             (EOS7)

are probability curves. Their action measures are
dt mu^+_t delta_(bar k(t,z)) and dt mu^-_t delta_(bar k(t,z)).
They satisfy EOS1 and belong to C. Positivity follows from
-C mu_t<=delta_t<=C mu_t; there is no additional moment constraint
to obstruct this perturbation. Their midpoint is the extreme point
fixed in EOS3, so they coincide. Consequently rho^1=rho^2.

This is a direct jump-equation proof of restricted uniqueness. The
related extremality/restricted-uniqueness mechanism in
Rehmeier--Rockner (2025), Lemma 3.5 and Theorem 3.4, was also inspected:
https://link.springer.com/article/10.1007/s10959-025-01428-7 .
Their diffusion/nonlinear-process theorem is not being imported as a
right-process theorem for the present jump law.

## EOS5. The same uniqueness holds with a common birth source

Let beta be a finite positive measure on [0,T] times phase. Suppose
rho^1,rho^2 are finite nonnegative sourced forward flows, with
rho^i_t<=C mu_t, satisfying for every f in D

 rho^i_t(f)=integral_[0,t] f(z)beta(ds,dz)
                      +integral_0^t rho^i_s(L_s f)ds.     (EOS8)

The convention includes a possible source atom at zero. The two
source atoms cancel in delta=rho^1-rho^2. For each core test f,
delta_t(f)=integral_0^t delta_s(L_s f)ds, so delta_t(f) is continuous.
Uniform tightness from |delta_t|<=2C mu_t upgrades this to weak
continuity of the signed curve. Also delta_0=0 and delta_t(1)=0.
The same positive perturbations EOS7 are therefore legitimate points
of C. Extremality gives rho^1=rho^2.

The individual source flows may jump when beta has a time atom. Only
their difference needs to be continuous. No artificial smoothing of
the genuine birth measure is used.

## EOS6. Upgrade from sourced flows to full born-path measures

A born path consists of a birth time b in [0,T], its phase state z_b,
and a cadlag phase path on [b,T]. Before b it is recorded as a separate
cemetery symbol. The joint space of this metadata and the killed-before-
birth path is standard Borel.

Consider two finite positive measures Q^1,Q^2 on this space such that:

1. They have the same birth measure beta(db,dz_b).
2. Conditional on birth, their future paths solve the fixed-row
   martingale problem L from that time and state.
3. Their alive marginals at each deterministic t are bounded by
   C mu_t.

Then Q^1=Q^2. Here is the full cylinder argument, since equality of
one-time sourced flows alone would not justify this conclusion.

First multiply either born-path measure by any bounded nonnegative
function psi(b,z_b). The resulting source measures still agree and
the alive marginals remain dominated. EOS5 identifies their one-time
alive marginals. Thus the joint law of birth metadata and the state
at any one deterministic observation time agrees.

Next fix t_1<...<t_n and bounded nonnegative phase tests f_j<=1. Split
the birth time into the intervals (t_(j-1),t_j], with the evident
initial interval [0,t_1], and the interval after t_n. Before birth the
observed cemetery values are deterministic. On a given birth interval,
EOS5 identifies the weighted state law at the first observation after
birth. Multiply by that first f_j. The two weighted future measures
now solve the homogeneous fixed-row equation from t_j with the same
initial submeasure and remain dominated by C mu_t. EOS4 identifies
their state laws at the next observation. Iterating proves equality
for the entire product and the birth test psi. Birth after t_n is
handled directly by equality of beta.

These cylinders, with rational observation times and the terminal
time included, determine the born-path Borel measure. Signed bounded
tests follow by linearity. This proves the assertion. It also proves
uniqueness of an ordinary martingale superposition with the component
marginals, as the special case of a common deterministic birth time.

## EOS7. Randomized stopping rules have one conditional future law

Allow an enlargement of the filtration under which the SAME phase
law P still solves its fixed-row martingale problem. Independent
initial randomization, and the independent at-jump source marking in
ABR5, are examples. Let tau be any stopping time in [0,T] or the
cemetery value, and let 0<=H<=1 be measurable at tau.

Push H dP forward to the actual born path starting at tau, on
{tau<=T}; call this Q_H. Its birth measure is

              beta_H=E[H delta_(tau,Z_tau); tau<=T],       (EOS9)

and its alive marginal is E[H 1_(tau<=t)delta_(Z_t)]<=mu_t.
Optional stopping of the actual fixed-row martingales proves EOS8.
Conditional future laws given the birth time and state solve the
same deterministic-feedback martingale problem. This is exactly where
a merely adapted, history-dependent row would be insufficient.

Let K_(b,z) be a regular conditional law of the UNWEIGHTED actual
future born path given (tau,Z_tau)=(b,z). It is defined beta_1-almost
everywhere. Define the comparison born-path measure

                       tilde Q_H=beta_H(db,dz)K_(b,z).

Since beta_H<=beta_1, this is a valid mixture of the same future
martingale solutions and tilde Q_H<=Q_1. Its alive marginals are
therefore also bounded by mu_t. It has exactly the same birth measure
as Q_H. EOS6 proves

                         Q_H=tilde Q_H.                  (EOS10)

Equivalently, every bounded measurable function F of the birth time
and the ENTIRE future phase segment satisfies

 E[H F(tau, future); tau<=T]
       =E[H K_(tau,Z_tau)F; tau<=T].                      (EOS11)

This is future conditional independence from the enlarged past at
this stopping rule, given its physical time and phase state. It
includes full future path functionals, not just one-time tests.

## EOS8. Compare two sampling clocks on their common state support

Let tau_1,tau_2 be two stopping rules in the SAME actual filtration,
enlarged jointly by independent initial randomizations. This does not
assert joint compatibility of two arbitrary unrelated enlargements.
Choose an additional fair
initial coin I and use tau=tau_I in the jointly enlarged filtration.
The phase martingale problem is unchanged. Apply EOS11 with H also
containing 1_(I=i).

The conditional future kernel for each sampling rule must then agree
with the mixed rule's kernel on its own birth measure beta_i. This
can be made simultaneous on a countable determining family of future
cylinders and hence on the full future Borel sigma-field. In particular,
if beta_1<<beta_2, the two sampling kernels agree beta_1-almost everywhere.

An independent uniform time S on a fixed interval has birth measure
equal to a constant multiple of m on that interval. A randomized
inverse level of a continuous adapted increasing clock A, with level
uniform on [0,L], has birth measure

 (1/L) E[1_(A_t<=L) delta_(t,Z_t)dA_t],                   (EOS12)

with cemetery mass if the level is never reached. Whenever the
expected phase measure of the clock is dominated by C m, EOS12 is
dominated by C m/L. Thus EOS8 rigorously compares its full future
kernel to the ordinary-time future kernel, including clock sampling
at singular random times. No dt-only germ assertion is substituted
for this comparison.

## EOS9. Scope of the conclusion and clock application

The theorem constructs an extreme whole-graph component with the same
fixed Borel feedback row and initial law, and proves dominated sourced
path uniqueness and the two-clock comparison on it. It does NOT claim
that the original prescribed marginal curve is preserved by selecting
one component. Its buffered spatial nonatomicity is recomputed from
the retained global small-mark lower floor: FTC2 in
`current_small_mark_completion_concentration.md` applies PTC5.2 in
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`
to each newly selected actual law. The resulting spatial bound
C(r/t^(1+1/sigma))^beta, with the finite-tail completion factor included
in C, gives nonatomicity at EVERY deterministic positive time and
uniform nonatomicity on buffered compact time intervals. This is not
an inheritance of nonatomicity through a Choquet barycenter; that
inference alone would be false. It does NOT construct a universal Borel-right family or
claim a general closure theorem for Markov laws. MSO's fixed-marginal
countertest remains valid.

The comparison in EOS8 is exactly the additional input used by the
companion root clock-energy theorem: localize a continuous L2 intrinsic
clock to a bounded mean phase density, compare inverse-clock sampling
with uniform-time sampling, then apply the continuous finite-variation
square identity to their difference. That argument can identify the
regular anchored crossing clock without a separate right-process
perfection theorem. Its energy and limit passages are audited in that
companion note; they are not hidden in a claim of full strong Markovity.

All velocity/source/pressure objects for the selected component are
recomputed from its actual law and its own independent partner. The
global stable small-mark floor, bounded-jump/H6 assumptions and
buffered concentration remain the ones of ABR/AES/PPA. Nothing here
removes the separate singular-pressure or signed nonlinear-current
obligations of the exact research problem.
