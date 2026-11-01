# Stable regularization of the finite-activity diagnostic

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: CHECKED auxiliary proof. Independent reconstruction:
`stable_diagnostic_labeled_entropy_audit.md`, verdict NO_GAP_FOUND
within the stated additive scope. This is not formal verification.
This is an additive-law calibration, not a proof of the unrestricted target.

## SDE1. What is proved

Put `sigma=2s` and `alpha=sigma/2 in (0,1)`. Let the non-A clock be a
Poisson random measure on `(0,T] x (0,q_max]` of deterministic intensity
`dt nu(dq)`. Assume

    integral (1 wedge q) nu(dq)<infinity,
    nu(dq)>=c q^(-1-alpha)1_(0,q_0](q)dq,                 (SDE1)

for fixed `0<q_0<=q_max<infinity` and `c>0`. Attach mutually independent
centered Gaussian velocity increments with covariance `q I_d` to its
atoms. Independently add an A channel of deterministic rate `kappa`,
with independent centered increment law `rho(dw)` of finite second
moment. The A and non-A increments are ADDITIVE: their laws do not depend
on the evolving state or its history. Start from an arbitrary probability
law on phase space, independent of both future noises; no density or
moment of this initial law is assumed. Position obeys `dX=V dt`.

Let `W_t=2^(-N_A(t))`, `G_t=2-W_t`, and allow any measurable accepted
birth weight at an A event satisfying

    0<=b_r<=W_(r-)/2<=1/2.                               (SDE2)

Acceptance may depend on the entire incoming history and the actual A
endpoint. It need not factor through the current state. Require births
to vanish before a fixed `a>0`. Define

    Z_h(t)=(1/h) sum_(A events r<=t) exp(-(t-r)/h)b_r.

Given the COMPLETE non-A clock `omega` on `[0,T]`, let `mu_t^omega`
and `n_(h,t)^omega` be endpoint laws weighted by `G_t` and `Z_h(t)`.
Convolve both in current velocity with any one common probability
kernel (in particular RDG's fixed rational `p_R`); no position
convolution is needed. Denote their resulting densities by `m,n`.
Then

    sup_(0<h<=1) integral_a^T dt E_omega
                 integral n log(n/m) dx dv <infinity.   (SDE3)

The constant depends only on `a,T,d,kappa`, the A second moment, and
the clock parameters in SDE1. It is uniform in the initial law and
in all acceptance rules satisfying SDE2. The negative entropy part
is also bounded uniformly, since `r log_-(r)<=1/e` and `mass(mu)<=2`.

The clock is retained as exactly the same static observed label as in
RDG6. No entropy of its averaged mixture is substituted for the
conditional entropy.

## SDE2. The lower clock supplies inverse full-phase covariance

Given `omega`, the additive non-A contribution to `(X_t,V_t)` is
centered Gaussian with covariance

    S_t(omega)=sum_(r_j<=t) q_j L_(t-r_j)L_(t-r_j)^T,
    L_l w=(l w,w).                                      (SDE4)

This covariance is finite almost surely under SDE1. The Gaussian
sum converges in conditional L2; together with the centered finite-A
sum it defines the ordinary additive kinetic process. Let

    I_1=[0,a/4], I_2=[a/2,3a/4],
    Q_i=sum_(r_j in I_i)q_j, M=min(Q_1,Q_2).

The variables `Q_1,Q_2` are independent and strictly positive almost
surely. To quantify this, their Laplace transform is

    E exp(-u Q_i)=exp(-|I_i| phi(u)),
    phi(u)=integral(1-exp(-u q))nu(dq).

For `u>=1/q_0`, substituting `z=u q` into SDE1 and retaining `0<z<1`
gives `phi(u)>=c_alpha c u^alpha`. Thus for every `p>0`, Tonelli and
`x^(-p)=Gamma(p)^(-1)integral_0^infinity u^(p-1)e^(-ux)du` yield

    E Q_i^(-p)<infinity,   E M^(-p)<infinity.             (SDE5)

This is the place where the infinite stable small-q LOWER intensity
is essential. A finite clock has a positive probability that `Q_i=0`
and does not satisfy SDE5.

For a scalar pair `(xi,eta)`, weighted Jensen on each band gives

    (xi,eta) S_t (xi,eta)^T
       >=sum_(i=1,2) Q_i ((t-rbar_i)xi+eta)^2,

where `rbar_i` is that band's q-weighted mean. The means stay in
their respective bands and satisfy `rbar_2-rbar_1>=a/4`. The
two-by-two matrix with rows `(t-rbar_i,1)` has determinant of
absolute value at least `a/4` and squared operator norm at most
`2(1+T^2)`. Consequently, uniformly for `a<=t<=T`,

    S_t>= [a^2/(32(1+T^2))] M I_(2d),
    sup_(a<=t<=T) E ||S_t^(-1)||^p <infinity.             (SDE6)

The tensor factor `I_d` gives the same bound in every dimension.

## SDE3. Forced A insertion and endpoint entropy

Let `P_t^omega` be the unweighted endpoint probability law. Conditional
on the initial state and all A jumps, the non-A Gaussian covariance
is the SAME `S_t(omega)`; only the mean changes. For any deterministic
phase translation `y`, joint Gaussian comparison followed by forgetting
the latent initial state and A history proves

    KL(P_t^omega(. -y) || P_t^omega)
       <= (1/2)y^T S_t(omega)^(-1)y.                    (SDE7)

Indeed the two latent laws are identical, and their conditional endpoint
Gaussians have equal covariance and means separated by `y`; their
relative entropy is exactly the right side. Marginalizing is the
log-sum inequality. This also proves SDE7 for arbitrary initial
probabilities, even singular ones with infinite moments. Adding a
common current-velocity observation can only decrease this relative
entropy.

Campbell--Mecke for the independent A Poisson process, after discarding
acceptance using SDE2, gives the measure inequality

    n_(h,t)^omega
       <=(kappa/2) integral_0^t exp(-(t-r)/h)dr/h
                   integral rho(dw) P_t^omega(. -L_(t-r)w).
                                                               (SDE8)

The upper bound intentionally includes all `r`, even those before
the acceptance start `a`; it is still valid. An inserted event changes
the additive endpoint by precisely `L_(t-r)w`, and no other jump
law changes. This exact assertion is the ADDITIVE interface.

Set `c_t=(kappa/2)(1-exp(-t/h))<=c_*=kappa/2` and normalize the
translation mixture in SDE8 to a probability `Q_(h,t)^omega`. The
zero-rate case is trivial. Convexity, SDE7, `|L_l w|^2<=(1+T^2)|w|^2`,
and the finite A second moment give

    KL(Q_(h,t)^omega || P_t^omega)
       <=(1/2)(1+T^2)||S_t(omega)^(-1)||
                                      integral|w|^2rho(dw).     (SDE9)

All these statements survive the common velocity observation.

## SDE4. Arbitrary acceptance does not spoil the upper entropy bound

Use densities `p,q` of the observed `P,Q`. Such densities exist and
are positive because SDE6 gives positive Gaussian covariance at each
`t>=a`. Since `G>=1`, the old density satisfies `m>=p`; SDE8 says
`n<=c_t q`. Pointwise,

    n log(n/m)<=n log_+(n/p)
                  <=c_t q log_+(c_t q/p).

Furthermore

    integral q log_+(q/p)<=KL(Q||P)+1/e,

because `q log_-(q/p)<=p/e`. Therefore

    integral n log(n/m)
       <=c_t [KL(Q||P)+1/e+log_+ c_t]
       <=c_* [C ||S_t^(-1)||+1/e+log_+ c_*].             (SDE10)

Integrate over `omega,t` and use SDE6 to prove SDE3. No bound on the
number of A events, no acceptance regularity, and no unknown initial
velocity moment was used. The cap `h n<=m` remains available from
the original weighted construction but is not needed in this proof.

## SDE5. Consequence for stable-regularized FAD

Suppose this additive system had the SAME source-escape scenario as
RDG: a positive accepted source of mass `L` on a base carrier `E`,
domination by the old population after fixed velocity observation,
and `N_h(E)->0` with the actual narrow recent-source limit. RDG's
uniform-integrability argument would force the exact-base entropy
to diverge. SDE3 rules that out, including after the complete non-A
clock is retained. Thus adding an independent stable Gaussian clock
does remove FAD's obstruction in a mathematically quantitative way.

In the literal FAD choice `E={x=0}`, the contradiction is already
simpler: positive covariance makes every positive-time base marginal
absolutely continuous, so that carrier receives zero source mass.
SDE3 handles arbitrary measurable carriers and history-dependent
acceptance, not only that special hyperplane.

This is not the desired physical-current upper bound for unrestricted
rows. Bounded entropy alone does not upper-bound the signed physical
current; negative source logarithms can compensate that current.
Its role here is to exclude the complete source-escape package in
this actual additive subclass.

## SDE6. Exact failure of the extension to unrestricted rows

For a state-dependent even bounded Gaussian tilt, conditional on the
non-A clock the endpoint law is generally NOT Gaussian or a mixture
with a common Gaussian covariance independent of its latent means.
Writing a lower Gaussian component of each jump does not repair this:
later accepted residual increments depend on the same earlier Gaussian
noise, so their endpoint contribution is not an independent latent
translation. SDE7 is then unpaid.

There is a second independent interface in SDE8. Inserting one finite
A event changes subsequent states and hence all later variable-row
increment laws. Its endpoint distribution is not the original endpoint
law translated by `L_(t-r)w`. Poisson Mecke itself remains true, but
it yields the recomputed adaptive trajectory with the inserted event,
not the translated original trajectory. A proof must estimate that
actual insertion response before applying any entropy comparison.

The lower-clock inverse moments SDE5--6 alone remain facts about the
reference clock. They do not assert common Gaussian smoothing of the
unrestricted actual law. FPR/FPM in the previous window also use a
common reference Gaussian covariance, but estimate rectangle power
losses. The present result estimates the exact current-time labeled
recent entropy directly and allows arbitrary accepted births. It
does not remove the same actual-prior obstruction.

## SDE7. Deterministic time-dependent additive tilts also qualify

The same proof permits independent additive residual noise of any law,
with no moment assumption, by including it in SDE7's latent mean.
It also permits deterministic time-dependent A increment distributions
`rho_r`, with one uniform second-moment bound. Mecke then uses `rho_r`
in SDE8; all subsequent estimates are unchanged.

In particular, suppose each non-A clock atom `(r,q)` has deterministic
even endpoint density `k_(r,q)(w)gamma_q(w)`, where

    integral k_(r,q)gamma_q=1,   0<ell<=k_(r,q)<=L<infinity.

The upper bound ensures the centered residual increments have second
moments bounded by `C L q`; their infinite sum is therefore a defined
additive cadlag process under the same finite-q clock assumption. A
lower normalized density bound alone would not ensure this existence.

Choose `0<theta<min(ell,1)`. Split the normalized endpoint law as

    theta gamma_q+(1-theta)
                         [(k_(r,q)-theta)/(1-theta)]gamma_q.

Attach independent Bernoulli split labels. The Gaussian subclock is a
Poisson thinning of intensity `theta dt nu(dq)` and retains SDE1's
lower small-q activity. Conditional on the original complete clock AND
the split labels, all residual additive endpoints are independent of
the Gaussian subclock marks. Their sum may therefore be included in
the latent mean, and SDE7--10 apply with that subclock covariance.
Its inverse moments are finite after averaging the split labels and
original clock. Finally, forgetting just the split labels is a common
observation and decreases the convex entropy perspective. The bound
thus holds with the ORIGINAL complete non-A clock still observed.

This extension allows arbitrary deterministic measurable dependence on
physical time and clock size. It does not allow the residual endpoint
law to depend on the evolving Gaussian component. That distinction is
precisely why it does not cover unrestricted target rows.

The independent reviewer identified and reconstructed this extension
in the final section of the audit; the explicit formulation here
retains its required independence.

## Next concrete action

Investigate whether the *actual* A-insertion response under a variable
row admits a finite averaged relative entropy after fixed current-
velocity observation, uniformly in insertion age. Any such estimate
must use the subsequent lower non-A activity to pay the changed
future row. A mere translation comparison or a clock inverse moment
bound is insufficient. Failure of that estimate would delimit this
route without refuting the target.
