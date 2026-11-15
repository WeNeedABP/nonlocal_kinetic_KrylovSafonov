# Posterior projection preserves the native entropy source floor and exposes one paired refit

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **NPP**, version 1.
Status: exact projected-current and endpoint reduction; independent
audit requested. The displayed paired posterior refit is unpaid.

NRE can be projected through a fine full-phase observation without
assuming a modulus for F or small conditional variance of the sheared U.
The source floor survives by the immutable-label classifier budget.
An exact joint-convex calculation retains a positive OUTPUT Bregman
cost. It also produces one grouped sender/receiver refit. This refit
must be estimated together with the projected row current; the raw
NRE cost and the output cost are not counted twice.

## 1. Keep the bounded-ground law and every actual source

Use NRE v1 exactly. In particular, the auxiliary shear law is the
fixed subdensity pi(e)=p_a(e)1_(|e|<=R), and each true source cohort
has initial measure rho_e(v)B_i(ds,dx,dv), full continuation under
the genuine q^(g_e) ground law, and the immutable bit i.

Keep s,e,T as REVEALED coordinates. The observation never reveals i.
Every source s is an initial face for its own full cohort. Integrating
these identities in the literal B_i includes every counted source;
it does not replace source injection by an unproved mixture derivative.
Every later physical reset remains inside that cohort's full generator.

Write c,d,b for the actual, sheared and difference natural rows,

    c(r,z,w)=q(r,z,w)g_e(v+w)/g_e(v),
    d(r,z,w)=q_e(r,z,w)g_e(v+w)/g_e(v),
    b=c-d.                                             (NPP1)

These rows have the canonical natural compensation. They need not be
increment-even. Their paired interpretation comes from the underlying
ORIGINAL even q and q_e; the receiving ground is never discarded.

Let V=(f,h), with

    f=eta+(1-2eta)F,
    h=eta+(1-2eta)H_e,
    H_e=U at S_e^T,              0<eta<=1/4,

and let Phi(V)=D_Bern(f||h). NRE7 says, componentwise along the actual
c law,

    D_c V=L_b V +(-k G_e,0)dr+(-k,0)dK,
    k=1-2eta,                                           (NPP2)

where the last expression is a semimartingale finite-variation
statement and K may be singular in physical time. The martingale
parts and all full physical jump products remain present.

## 2. One honest observation and its own conditional means

In free coordinates y=(x-rv,v), put ell_r w=(-r w,w).
Choose a full-phase Student probability kernel k_epsilon on R^(2d)
with exponent M>2d+beta for one fixed beta>0. It has bounded relative
derivatives at each positive epsilon and a beta moment of order
epsilon^beta.

For each cohort let N_epsilon be one independent random vector of
that density, fixed in free coordinates, and observe

    O_r=(X_r-rV_r,V_r)+N_epsilon.                    (NPP3)

Thus an actual velocity mark w shifts O by ell_r w. Let M_r denote
the cohort's uncolored actual weighted phase measure in free
coordinates. Define

    P(r,o)=int k_epsilon(o-y) M_r(dy),
    u(r,o)=E[V(r,Z_r)|O_r=o]
          =int k_epsilon(o-y)V(r,z)M_r(dy)/P(r,o).    (NPP4)

Both coordinates of u lie in [eta,1-eta]. The same original prior
M_r is used for both f and h. Define the projected functional

    E_proj(r)=int P(r,o) Phi(u(r,o))do.              (NPP5)

All expressions are homogeneous in the finite cohort mass. At zero
mass they are zero. Conditioning additionally on s,e,T is understood
throughout.

The output u is smooth in o at fixed epsilon with derivative bounds
depending on epsilon but not on an individual field derivative:
differentiate the positive convolution quotient and use |V|<=1 and
the relative kernel bounds. This is a statement about the posterior,
not a spatial modulus for the underlying F or H_e.

## 3. Source information survives projection without a sheared-field trace

Here is a finite-measure lemma. Let I be binary, F,H in [0,1], and
Y any observation. Set

    A=int |H-I|dmu,       d_F=int |F-I|dmu,
    R_I=int Var(I|Y)dmu.

Then

    A<=int |E[H-F|Y]|dmu+d_F+4R_I.                 (NPP6)

Proof. Write r=E[I|Y] and a=E[H|Y]. Since H is bounded between zero
and one, conditionally

    E|H-I|<=|a-r|+2min(r,1-r)
                         <=|a-r|+4r(1-r).

For r<=1/2 the first inequality follows from E|H-I|<=a+r and
a+r<=|a-r|+2r; the other case follows by complementing H and I.
Finally |a-r|<=|E(H-F|Y)|+E(|F-I||Y).

The Bernoulli Pinsker inequality, in the needed normalization, is

    D_Bern(p||q)>=2(p-q)^2.

For completeness, at fixed q the second p derivative is
1/[p(1-p)]>=4, while the value and first derivative vanish at p=q;
two integrations give this inequality. Consequently NPP6 and
Cauchy--Schwarz imply

    int P D_Bern(eta+k E[F|Y] || eta+k E[H|Y])
       >=2k^2 (A-d_F-4R_I)_+^2/mu(1).              (NPP7)

No conditional variance of H is assumed or estimated.

Apply this to the FULL initial source measure, including its revealed
coordinates s,e,T and its true weight rho_e. GSL's common source
kernel gives A>=c_src>0, and the source F error is at most C_R d_src.
Therefore the projected entropy has a fixed positive source floor
whenever the source label risk R_I(epsilon) is small.

That risk has the same integrated logarithmic bound as LFB. At a
source time s, reconstruct the noisy physical position from NPP3:

    X_observed=O_a+s O_v
              =X+N_a+s N_v.

The full displacement has beta moment at most C epsilon^beta,
uniformly over the bounded source-time strip. No velocity moment
of the latent source is required for this formula.

The true source spatial decoder has linear error

    sum_i int B_i |theta_alpha(s,x)-i|<=C alpha+o_j(1).          (NPP8)

This is the literal constant-rate product-source compensator applied
to NLA's counted complete-law spatial fidelity. Multiplication by the
bounded rho_e and integration in pi,e,T change only C_R. All postexit
continuations already belong to NLA's complete bound.

Use the original sharp decoder, with the same native approximation
order as LFB. At epsilon=exp(-z), z_0<=z<=c_*/alpha, its level sets
at heights b alpha z and 1-b alpha z have separation at least
c exp(-z/4). The nearer-set classifier based on X_observed therefore
has error at most

    C_R int_source 1_(|theta_alpha(s,X)-I|>b alpha z)
                                     +C_R exp(-c_beta z).      (NPP9)

The first term retains the actual level error; it is not replaced
by a separate Markov bound at every scale. Integrating z and using
Tonelli gives

    int_(z_0)^(c_*/alpha) R_I(exp(-z))dz<=C_R+o_native(1).       (NPP10)

All source times, colors and full noise tails are included. The
finite-stage approximation errors are removed at fixed alpha and
positive minimum floor as in LFB; no approximation rate in j is
asserted. This proof concerns CLASSIFIER risk at the source. It
does not claim that F at a noisy physical point is close to I.

One convenient nonselective order is

    L_alpha=alpha^(-p),     0<p<1/2,
    z in [L_alpha,2L_alpha],
    epsilon_z=eta_z=exp(-z).                        (NPP11)

For small alpha the whole interval lies in the LFB range. Its
minimum positive floors are fixed BEFORE the classical limit.
By NPP7 and NPP10, the average of the projected initial face over
dz/L_alpha has a structural positive lower bound as alpha decreases
to zero. Indeed the set where R_I exceeds any fixed small threshold
has bounded z measure, while the averaging interval has length
L_alpha tending to infinity. This avoids choosing a floor after
an individual trajectory or classical approximant is inspected.

CRF is not used to assign a modulus to F in this argument. The
already established source F fidelity and the original theta
classifier are the precise inputs.

## 4. Fine face and native errors remain paid

Joint convexity of Phi gives, at the terminal anchor,

    E_proj(T)<=E D_eta(F_T,H_(e,T)).

NRE18 then bounds the complete projected terminal face by

    C_R log(1/eta)d_src.                             (NPP12)

The same result holds after all revealed source and anchor coordinates
are integrated. It does not require a uniform full-phase trace.

In the differentiated perspective P Phi(u), the native error in
NPP2 is tested only by partial_f Phi(u). Since u lies in
[eta,1-eta]^2,

    |partial_f Phi(u)|<=C log(1/eta).

Thus the complete G_e and singular K errors have total variation at
most

    C_R log(1/eta)[d_src+sqrt(M_src d_src)],          (NPP13)

uniformly in the observation epsilon. In the averaged order NPP11,
these errors and the terminal face tend to zero:
L_alpha(alpha+sqrt(alpha)) tends to zero after the native passage.

The derivative in the h coordinate is not bounded by a logarithm;
it belongs to the full current below and is not estimated as a
native error.

## 5. Exact projected sector identity

At fixed r,o,w use the abbreviations

    V=V(r,z),         V_+=V(r,x,v+w),
    u=u(r,o),         u_+=u(r,o+ell_r w),
    e_0=V-u,          e_+=V_+-u_+,
    K=k_epsilon(o-y).

The symbol e_0 here is a two-coordinate posterior error, not the
auxiliary Galilean shear. Define posterior rows under the SAME prior,

    cbar(r,o,w)=E[c(r,Z_r,w)|O_r=o],
    dbar(r,o,w)=E[d(r,Z_r,w)|O_r=o],
    bbar=cbar-dbar.                                  (NPP14)

The positive dbar retains the original q_e ellipticity with its true
posterior receiving-ground factor. It is not a row averaged under a
shifted latent prior.

Let B_Phi(u_+|u)=Phi(u_+)-Phi(u)-grad Phi(u).(u_+-u).
The exact current in d E_proj is

    J_proj=Z_proj+S_proj+R_proj,                     (NPP15)

where

    Z_proj=int P(r,o) int bbar(r,o,w)
                                [Phi(u_+)-Phi(u)]nu(dw)do,

    S_proj=int P(r,o) int dbar(r,o,w)
                                  B_Phi(u_+|u)nu(dw)do >=0,

    R_proj=int M_r(dy) int K do int {
         c [grad Phi(u_+)-grad Phi(u)].e_+
              + b grad Phi(u).(e_+-e_0) }nu(dw).     (NPP16)

All mark integrals have the same complete paired convention.
In particular R_proj is ONE GROUPED sender/receiver expression.
Splitting it into separate integrals of constant posterior errors
against the infinite small-mark rate is not legitimate.

Here is a direct derivation. If

    L_u(V')=Phi(u)+grad Phi(u).(V'-u)

is the supporting affine function, differentiating the homogeneous
perspective gives the mark contribution

    int M K int {
        c[L_(u_+)(V_+)-L_u(V_+)]
                          +b grad Phi(u).(V_+-V) }nu.          (NPP17)

The first term follows by shifting the observation output in the
incoming K factor. The field drift NPP2 supplies the second term.
The optimized posterior derivatives are centered by NPP4; no
derivative of the optimizer itself is inserted.

Now use the exact identities

    L_(u_+)(V_+)-L_u(V_+)
      =B_Phi(u_+|u)
           +[grad Phi(u_+)-grad Phi(u)].(V_+-u_+),

    V_+-V=(u_+-u)+(e_+-e_0),

    grad Phi(u).(u_+-u)
                    =Phi(u_+)-Phi(u)-B_Phi(u_+|u).

The coefficient of the output Bregman remainder is c-b=d.
Taking the same-prior conditional expectations proves NPP15--16.

This is a second exact sector cancellation. It keeps a positive
OUTPUT cost and exposes the price of replacing latent field values
by output posterior fields. It does not retain the raw NRE S_eta
as an additional independent positive term.

At fixed eta and epsilon, the output fields and all their output
derivatives are bounded. The full current NPP17 is well defined
using the native A_gF and Gamma_QF, the fixed-stage smooth H_e,
the canonical small-mark pairing, and the full bounded natural
large-mark rate. The grouped remainder in NPP16 can equivalently be
defined as the difference of NPP17 and its first two finite paired
terms. No independent absolute integrability of its ungrouped
constant-rate pieces is asserted.

Temporal differentiation can be justified for the L1 density and
the two L1 weighted densities before taking their perspective.
The latter have continuous finite-variation contributions from K,
with bounded total mass. The perspective derivatives are bounded
on the cone eta P<=A_f,A_h<=(1-eta)P. The continuous BV chain rule,
or a time regularization followed by its exact finite-measure limit,
therefore retains the full K measure. Stochastic jumps have already
been included in NPP17. No extra physical-time atom is omitted.

## 6. The exact closing question after projection

Integrate NPP15 over every full cohort, anchor, shear and the complete
physical interval [s,T], and use the original source and fine faces.
Then average z as in NPP11. Writing angle brackets for precisely
these integrations gives

    c_proj+<S_proj>
       <=o_native(1)-<Z_proj+R_proj>,              (NPP18)

with c_proj>0 structural. The next sufficient inequality is

    <Z_proj+R_proj>
             >=-epsilon_0 <S_proj>-o_native(1),
    epsilon_0<1.                                    (NPP19)

This is UNPROVED. It is now an exact posterior problem with legal
fine and source faces and logarithmic native error cost. The previous
invalid substitution of actual translated F by a fine classifier is
not needed to state it.

There are two distinct remaining comparisons:

1. dbar in NPP14 averages q_e under the actual prior M_r. A shifted
   forward comparison would average it under a shifted prior.
   DPR20--21 identifies that row-prior refit exactly.

2. R_proj retains both components of the field posterior error.
   Source classifier control and native fidelity pay a variance
   estimate for F. They do not by themselves pay the sheared H_e
   component, its receiving conditional prior, or its h score.

For the quadratic choice Phi(V)=(h-f)^2, NPP16 reduces to an
explicit second-moment refit and recovers the corresponding raw
variance identity. For Bernoulli relative entropy the positive joint
cost is stronger but its h score can be large. No Jensen estimate
for a four-argument jump remainder is silently assumed.

The elementary full-velocity smoothing estimate supplied by NRE's
positive raw cost concerns PHYSICAL velocity changes at fixed x.
The shear and posterior refit concern the different direction
(X,V)->(X-(T-r)e,V+e). These two directions agree only at the
terminal anchor. Their interior discrepancy is the actual
time-integrated kinetic obligation in NPP19.

## Exact sources and provenance

- NRE v1, spatial_native_relative_entropy_sector_with_logarithmic_fidelity_cost.md,
  8d185f432e44d26ada0ae25adb15f09420c35fca;
  root audit 28c9ce1908c6c93b5990b3c16ff3c1ca325e63fc.
- DPR v1, spatial_degrounded_forward_comparison_and_posterior_refit.md,
  0ab6fc70c9513878c7310e5d66fcce354c24391e;
  root audit 631669c25680b6cb3d2f23210d1b560a7039db8c.
- GSL v1, 03a0b2b480ae49193e12665f8cb1baeb61fc7044:
  literal source kernel and the unchanged complete fine face.
- LFB v2, ../../2026-11-10-transport/notes/integrated_logarithmic_fine_budget_and_critical_clock.md,
  c70dd6a3dca90da8b3718f11048982872a779bbe:
  sharp-level separation, complete logarithmic layer cake and order.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, and PSM,
  a587239eee669bbd9123bab553df0b750a4c59f7:
  true counted source spatial and Bellman fidelity.
- CQS v1, ../../2026-11-14-continuation/notes/coupled_cost_square_cancellation_in_the_actual_observation_ledger.md,
  6db574d98f38d25abb49f70eb1efd498c6ee1c97;
  audit eb75a02423f02b743ad0d61a46d0de04d21a36ff:
  the earlier warning against counting a raw and refitted square twice.

The source-projection inequality was derived here and independently
checked algebraically by /root before this version was frozen.
The exact projected sector identity NPP15--17 is newly derived.
No unrestricted regularity theorem or target counterexample is claimed.

Fixed authorized window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
