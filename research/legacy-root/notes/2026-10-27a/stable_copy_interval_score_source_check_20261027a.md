# Interval components give pointwise scores for kinetic stable copies

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete auxiliary candidate; self-checked source application and
adaptation; independent reconstruction requested. This note supplies a
stronger band-score estimate than SCP originally used. It also applies
to OSC's one-sided copies, with no angular ellipticity assumption outside
the retained interval.

## ISS1. The primary theorem actually used

Source: Haojie Hou and Xicheng Zhang, *Heat kernel estimates for nonlocal
kinetic operators*, arXiv:2410.18614v2, 4 December 2024,
https://arxiv.org/html/2410.18614v2 . Read: assumption (1.4), definitions
(1.10)--(1.12), Theorem 1.1, Remark 1.3, and the proof's large/small jump
decomposition. This application uses only the additive isotropic choice
kappa=1, which satisfies (1.4), with the paper's alpha equal to sigma.

Let p_1 be the density of `(integral_0^1 L_s ds,L_1)` for an isotropic
sigma-stable velocity process. Theorem 1.1 gives, for beta=d+sigma,

    c N_beta(z)<=p_1(z)<=C N_beta(z),
    |D^j p_1(z)|<=C_j N_beta(z),     j=1,2,
    N_beta(x,v)=(1+|(x,v)|)^(-1-beta)
                   (1+inf_(s in [0,1])|x-sv|)^(1-beta).

All constants in this additive specialization depend only on d,sigma
and the fixed generator normalization. No state-dependent kernel theorem
is invoked here. The time-inhomogeneous extension mentioned in the
paper's Remark 1.2 is NOT used.

## ISS2. Translation comparison derived from that profile

Write g(x,v)=inf_(0<=s<=1)|x-sv|. For any phase increment e,

    |g(z+e)-g(z)|<=sqrt(2)|e|,
    (1+|z|)/(1+|z+e|)<=1+|e|.

Since beta>1, these two elementary inequalities and their reversals give

    p_1(z+e)<=C (1+|e|)^(2 beta) p_1(z).               (ISS2.1)

The exponent is `(1+beta)+(beta-1)=2beta`. The derivative part of ISS1
also gives `|D^j p_1|<=C_j p_1`, j=1,2. In particular the global
logarithmic gradient is bounded. No ratio of the prior density appears.

## ISS3. A stable slope interval is an invertible free-kinetic component

Fix real constants u_1<u_2 and c_*>0. Define a symmetric stable phase
law Q_h whose characteristic exponent is

    Psi_(Q_h)(xi,eta)
       =c_* integral_(u_1 h)^(u_2 h) |eta+r xi|^sigma dr.

Let ell=(u_2-u_1)h. Start with the standard free-kinetic pair at horizon
ell, dilate both components by c_*^(1/sigma), and apply the shear
`(x,v)->(x+u_1 h v,v)`. The resulting characteristic exponent is exactly
the displayed one. This proves the representation, including negative
u_1. Reflection of x changes the sign of every slope and is harmless.

Its density q_h therefore satisfies

    |grad_v q_h|<=C h^(-1/sigma) q_h,
    |grad_x q_h|<=C h^(-1-1/sigma) q_h,                 (ISS3.1)

and the analogous second derivative inequalities, with the corresponding
products of anisotropic powers. A vertical derivative of the sheared
density includes a term `u_1 h grad_x`, whose scale is exactly
h^(-1/sigma), so it causes no loss. Moreover,

    q_h(z+(0,w))<=C(1+|w|/h^(1/sigma))^M q_h(z),
    M=2(d+sigma).                                    (ISS3.2)

A general phase shift has the same estimate with the norm of its
anisotropically normalized coordinates. Constants may depend on the
fixed interval and its fixed positive amplitude; these are chosen once
as structural parts of the copy.

## ISS4. Convolution preserves every required pointwise inequality

Suppose a centered stable Levy measure N_h dominates the slope-interval
measure used in ISS3. Its probability law factors as Q_h*R_h, where
R_h is the independent infinitely divisible remainder. If k_h is its
density, convolution and positivity show

    |grad_v k_h|<=C h^(-1/sigma) k_h,
    k_h(z+(0,w))<=C(1+|w|/h^(1/sigma))^M k_h(z),        (ISS4.1)

as well as the spatial and second derivative versions. For example
`grad_v k_h=(grad_v q_h)*R_h` and the first inequality is integrated
against the positive probability R_h. The same proof transfers the
pointwise shift comparison. R_h may be singular; it need not have a
density or a moment. Convolution with any hidden prior preserves the
shift and derivative inequalities once again.

In particular, if the dyadic band measure N_h-N_(h/2) dominates such
an interval component, the band density b_h has the POINTWISE score
bound

    |grad_v log b_h(z)|<=C h^(-1/sigma).               (ISS4.2)

This is stronger than an integrated L4 score bound. It was obtained by
extracting one independent component, not by claiming that the entire
band has an everywhere positive angular Levy density.

## ISS5. Check the two copy families used in this investigation

For OSC (`one_sided_stable_copy_energy_geometry_20261027a.md`), choose
R=2 and a smooth nonincreasing a equal to A on [0,1], strictly decreasing
on (1,2), and zero on [2,infinity). Its full directional Levy measure is

    N_h = integral_0^(2h) a(r/h) (D_r)_#nu_sigma dr,
    D_r w=(r w,w).

It dominates a constant-amplitude slope interval contained in (0,h).
The band is

    N_h-N_(h/2)
       =integral_0^(2h) [a(r/h)-a(2r/h)](D_r)_#nu_sigma dr.

The bracket is nonnegative and is bounded below by a positive constant
on, for example, any fixed closed subinterval of `(3/4,1)` in r/h.
Thus ISS4 applies BOTH to the full copy and its dyadic band, in every
dimension. Reflection gives the negative-slope family as well.

For SCP (`compatible_stable_copy_sublinear_passive_budget_20261027a.md`),
each one-coordinate-plane density has the same slope-integral expression,
with its stipulated a on the entire real line. The difference
`a(u)-a(2u)` is strictly positive on any fixed compact interval with u>1.
Extract a constant-amplitude one-dimensional kinetic interval there.
Each band factor inherits ISS4.2; taking the product over the finitely
many coordinate planes gives the claimed d-dimensional vertical score
bound, with structural constant. The full SCP copy already had its
required pointwise estimates, but the same argument can supply them.

The external theorem is therefore applied only to an additive isotropic
component at a fixed interval; its presence is verified by a direct
nonnegative Levy-measure subtraction in each case.

## ISS6. Exact improvement of the posterior derivative debit

Let P be any probability, F in [0,1], and let p_h,m_h be the copied total
law and its posterior color. Write

    E(h)=Var(E[F|Z+G_h]),
    e(h)=E(h/2)-E(h)>=0.

The channel decomposition is exact. If Y has law P*k_(h/2),
A=m_(h/2)(Y), and B_h is independent with density b_h, then O=Y+B_h and

    E[A|O]=m_h(O),
    E|A-m_h(O)|^2=e(h),
    grad_v m_h(O)
      =E[(A-m_h(O)) grad_v log b_h(B_h)|O].

Use conditional Cauchy--Schwarz and ISS4.2, then integrate O. This proves

    integral p_h |grad_v m_h|^2 <= C h^(-2/sigma) e(h). (ISS6.1)

There is NO square-root loss of e. The bound is valid for atomic,
singular, and absolutely continuous priors alike. It does not require
a positive lower bound on an atom's mass. The score is evaluated at the
actual independent band noise before conditioning and is pointwise
bounded, so rare posterior events do not invalidate the estimate.

This is an auxiliary observation theorem. A positive passive-current
bound using it, and a paid actual-law entropy rectangle, are separate
claims. No complete target resolution is asserted in this source check.
