# Original close records force a quantitative spatial color-smoothing loss

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

This note converts the audited LCO original-law record into a precise
Gaussian spatial-overlap statement and an equivalent posterior-color
loss. It uses no density regularity of the original populations and no
infinitesimal posterior-variance identity. The upper bound on that
spatial loss remains the missing interface to RV6.

Complete inputs read: LCO `linear_common_observation_20261026.md`, frozen
`8db3f925876f50a5b2fa577e886c017cff45bb2d`, and RV1--8 in
`relative_variance.md`, frozen `854be8fe588980b148089e34f8250469fbaabb62`.

## OCS1. A general close-coupling convolution lemma

Let nu_0,nu_1 be finite nonnegative measures on a clock-position space
I times R. Let pi be a nonnegative coupling submeasure whose clock is
the same in both coordinates, whose position marginals are dominated
by nu_i, and whose support satisfies |x_0-x_1|<=l. Write m=pi(1).
Convolve only in x with the centered normal density k_l of variance l^2.
Then

    overlap(k_l*_x nu_0,k_l*_x nu_1)>=c_G m,
    c_G=2 Phi(-1/2)>0.                              (OCS1.1)

Here overlap denotes the total mass of the greatest common submeasure;
the definition is independent of a choice of dominating measure. Clock
disintegrations may use any common finite dominating clock measure.

For a fixed pair with |x_0-x_1|<=l, the overlap of its two translated
normal densities is exactly 2 Phi(-|x_0-x_1|/(2l))>=c_G. Pointwise,
the minimum of two integrals is at least the integral of the pointwise
minimum. Apply that inequality to the same coupling pi on each clock
fiber, integrate in x and in the clock, and use marginal domination.
This proves OCS1.1 even when the original measures are singular.

## OCS2. Application to the SAME original LCO populations

Use LCO's original coupled law P^c and its fixed gate interval I=[g,T].
For the present individual occupations use LFD/SOR's unrestricted global
interlacing realization: turn the reserved common channel off when either
source leaves its comparison region, and continue each coordinate with
its original extended kernel until that coordinate's OWN exit. This
also supplies continuation after the OTHER coordinate's exit. It agrees
with LCO before the common exit, which is all its record uses.
Let nu_i be the clock-position occupation of marginal i, stopped at its
OWN exit from the common domain:

    nu_i(dr,dx)=1_I(r) P^c(r<tau_i, X_i(r) in dx)dr.

The physical process can be continued after the first common event for
this definition; each marginal generator is still original. The LCO
pre-first-common measure uses the additional restrictions r<theta,
r<tau_0 wedge tau_1 and |X_0-X_1|<l. Therefore its clock-position
coupling pi_l has marginals at most q nu_i, where q is LCO's fixed
common-channel rate. Its mass is m_l>=c_obs l. OCS1 yields

    overlap(k_l*_x nu_0,k_l*_x nu_1)
                       >=(c_G/q)m_l>=c_0 l.       (OCS2.1)

No independence of the two original coordinates is used. This is an
overlap of their individual actual occupation marginals after a known
spatial Gaussian channel. It is not overlap before that channel.

## OCS3. An exact binary-posterior formulation with exits retained

Let H=T-g. Choose a label L in {0,1} with probabilities 1/2 each,
choose r uniformly in I, and sample original marginal L at age r,
stopped at its own domain exit. On an alive sample observe (r,X_r,V_r).
On an exited sample reveal L through a separate cemetery symbol. This
last convention only enlarges the available prediction information and
prevents any assertion that exit mass itself mixes.

Let W be the observation that keeps (r,X_r) on alive samples and the
same cemetery symbol on exited samples. Let W_l replace X_r by X_r+lG
on alive samples, with an independent standard normal G; on exited
samples it leaves the cemetery symbol unchanged. Define

    beta=E[L|W],     beta_l=E[L|W_l],
    B=E beta^2,      B_l=E beta_l^2.

The Gaussian channel is independent of L conditionally on W. Thus

    J_x(l):=B-B_l=E|beta-beta_l|^2>=0,
    1/2-B_l=E Var(L|W_l).                          (OCS3.1)

The two conditional laws of W_l have alive parts H^(-1)k_l*nu_i and
disjoint cemetery parts. For any binary equal-prior experiment, its
Bayes squared-error risk is at least one quarter of the overlap of
those two conditional laws. Hence OCS2 gives

    E Var(L|W_l)>=c_0 l/(4H).                     (OCS3.2)

This is precisely the algebra behind RV6.2, applied AFTER the spatial
Gaussian channel. It uses finite conditional expectations alone.

## OCS4. Actual solution energy nearly predicts the spatial color

Suppose 0<=f<=1 is the same normalized classical observable used by LCO,
with low/high initial gaps and actual backward drift error included in
delta. Let the original stopped laws satisfy the standard same-law
budgets

    E_i f_i_gap(r wedge tau_i)<=delta,
    E_i integral_0^(T wedge tau_i) Gamma_K(f)(r,Z_i(r))dr<=C_E delta.
                                                           (OCS4.1)

Here f_i_gap is f for i=0 and 1-f for i=1, with physical time t_star-r
and the triggering exit state retained. These are the existing original
optional-stopping and carré-du-champ budgets, not an assumed posterior
chain rule. The constants below may depend on the fixed clock interval.

On alive states |V|<R with R=3/4, let

    b_f(r,x)=|B_R|^(-1) integral_(B_R) f(t_star-r,x,u)du.

Jensen and the stable lower bound imply, for every admitted source v,

    |f(t_star-r,x,v)-b_f(r,x)|^2
                         <=C_(lambda,R,sigma) Gamma_K(f)(r,x,v).
                                                           (OCS4.2)

For the sampled binary experiment use b_f(r,X_r) as the predictor of L
on alive samples and the exact revealed label on cemetery samples.
Since |L-f|^2<=|L-f| and the latter is the corresponding nonnegative
gap, OCS4.1--2 show

    E Var(L|W)
      <=E|L-b_f(r,X_r)|^2 1_alive
      <=2 delta+(2C C_E/H)delta<=C_1 delta.         (OCS4.3)

The full velocity ball in b_f is essential. No conditional velocity
density or lower mass of a velocity subset is required.

Combining OCS3.1--2 with OCS4.3 gives the quantitative lower bound

    J_x(l)>=c_2 l-C_1 delta,       0<l<=h.         (OCS4.4)

Thus for l=delta^a, 0<a<1, the spatial Gaussian channel must erase at
least c l of ORIGINAL-population binary information, despite the small
actual outgoing solution energy. The assertion is a lower bound on
spatial smoothing loss, not a counterexample to observability.

## OCS5. The precise upper interface still needed

An upper estimate on J_x(l) supplied by the actual kinetic evolution,
small solution energy, and the fixed clock interval would now be usable
without any Lebesgue-density compactness. For instance any uniform
bound J_x(l)<=C delta^theta at one fixed sufficiently small l>0 would
contradict OCS4.4 as delta tends to zero. A bound only by an arbitrary
constant, or only a vertical smoothing estimate such as RV8, does not.

SCB pays the change of solution color inside a frozen current jump, but
its remaining current-location prior depends on jump size and residual
interpolation time. FPV controls the clock covariance-scale integral
only for a fixed prior. OCS4.4 does not remove that difference, and
Gaussian overlap OCS2.1 cannot be called the unsmoothed overlap required
in RV6.1. No target conclusion is claimed.
