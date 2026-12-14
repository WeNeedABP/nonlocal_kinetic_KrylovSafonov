# A mass-sensitive corollary of the saved reverse-Holder reserve

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **MSB38**.
Status: complete auxiliary corollary, self-reconstructed; independent
audit requested. No complete rough-row current is inferred.

## 1. Existing mechanism and the exact refinement

The bounded-loss Gaussian mass/log moment mechanism already appears
in FOA37, Section 2,
research/2026-11-23-selected-repair/notes/potential_filtered_overlap_osgood_noise_averaging.md,
blob deb1c513c5ee68d50119e7c7a89df67818d9356e. It is not claimed
as a new entropy inequality here.

BRH37,
research/2026-11-23-selected-repair/notes/root_reverse_holder_uniform_relaxed_gaussian_reserve.md,
blob 3f6f2d6eb3dfa164570f1538d93228dfdcc96fff, proves its exact
conditional physical-entropy reserve but then bounds the base-noise
moment by G_max^p M. PFD37,
challenge_actual_posterior_pair_fisher_defect.md,
blob 0a41d8a227e676702e62adc39c707ef93e7b151f, uses that same coarse
base-noise bound. Those full source sections and FOA's proof were read.

The corollary below replaces that particular defect by the actual
power mass times its bounded-density logarithm. It retains BRH's
actual source, conditional noise entropy, and full stable scale.

## 2. Exact data and statement

Let mu be any finite positive measure on R^n with mass M>0.
Let nu=f mu be nonzero, with 0<=f<=F_max<infinity. For a positive
Gaussian covariance Gamma and physical map L assume

    L^T Gamma^(-1)L=kappa^2 I_d.

Take 0<r<=1/4 (r is the power exponent in this note) and put

    P=K_Gamma mu, A=K_Gamma nu, R=A/P,
    I=int P R^r,       U=F_max^r M,
    V=r(1-r)int P R^r |L^T grad log R|^2.             (M1)

Thus 0<I<=U. Use BRH's same relaxed value

    Bcal_r(h)=I+(1-r)I_h
       -(2-r)int B^(1+e) B_h^(-e)dnu,
    I_h=int P(y)R(y+h)^r dy,
    B=K_Gamma(R^(r-1)), B_h(z)=B(z+h),
    e=r/(2-r).                                       (M2)

In particular Bcal_r(h)>=0, as proved sourcewise in BRH.

For every fixed b>=4 there are positive constants c_(d,b),C_(d,b),
uniform in all these data and in r, such that for the centered
physical Gaussian W with covariance b/(r kappa^2) I_d,

    E Bcal_r(LW)
       >=c_(d,b)kappa^(-2)V
              -C_(d,b) r I log(e U/I).               (M3)

For beta=sigma/2 in (0,1), the corresponding full isotropic stable
bound is

    int Bcal_r(Lw)nu_sigma(dw)
       >=c_(d,sigma) r^beta kappa^(sigma-2)V
         -C_(d,sigma) r^(1+beta)kappa^sigma
                                           I log(e U/I). (M4)

The stable integral keeps all physical marks. For an identically
zero colored measure the slot is omitted and both sides are zero.
The continuous value of x log(eU/x) at x=0 is zero.

## 3. The exact weighted base-noise measure

Let E=Gamma^(-1/2)L/kappa, so E has orthonormal columns, and write

    X(z,y)=E^T Gamma^(-1/2)(y-z) in R^d.

On (z,y) define the original Gaussian probability measure

    dZeta=M^(-1)mu(dz)K_Gamma(y-z)dy,

and the actual weighted-base probability measure

    dQ=I^(-1)mu(dz)K_Gamma(y-z)R(y)^r dy.             (M5)

The variable X under Zeta is exactly a standard d-dimensional
Gaussian. Its law is independent of the original source z in
this representation, even if mu has no spatial moments.

The literal density is

    dQ/dZeta=M R(y)^r/I<=U/I.

Therefore

    Ent(Q|Zeta)<=log(U/I).                            (M6)

For every probability Q absolutely continuous with respect to Zeta,
the entropy variational inequality follows directly from Jensen:

    E_Q H<=Ent(Q|Zeta)+log E_Zeta exp(H).

Apply it to H=|X|^2/4. The original Gaussian exponential moment is
E_Zeta exp(|X|^2/4)=2^(d/2). Hence

    I E_Q|X|^2
       <=I[4log(U/I)+2d log 2].                      (M7)

The left side of M7 is EXACTLY

    int P(y)R(y)^r E_(base posterior at y)|X|^2dy.

No colored posterior has been substituted for the base posterior,
and no unweighted source marginal has been substituted for Q.
This is the only refinement needed in the saved BRH proof.

## 4. The retained colored physical entropy and Fisher comparison

Use BRH's exact physical-fiber entropy D_phys: whiten Gamma,
condition on the transverse noise, retain its actual Euler tilt,
and integrate the standard d-dimensional Gaussian relative entropy
against the source/fiber weight. Its total weight is I.

BRH Sections 3-6 prove, with the same source law and a uniform
constant c_ent(d,b)>0,

    E Bcal_r(LW)>=c_ent r D_phys.                    (M8)

That argument is unchanged. In particular it uses reverse Gaussian
Holder only under the covariance condition b>=4 and does not assume
a Gaussian Euler posterior.

The same Gaussian entropy/exponential test on each colored
physical fiber gives the exact colored own-noise bound

    ColoredMoment<=4D_phys+2d(log 2)I.               (M9)

At each output the directional score L^T grad log R is kappa times
the difference of the colored and base posterior means of X,
up to an irrelevant common sign. Conditional Jensen and the squared
triangle inequality therefore give

    V<=2r kappa^2(ColoredMoment+BaseMoment)
      <=8r kappa^2 D_phys
           +8r kappa^2 I[log(U/I)+d log 2].           (M10)

The factor 1-r was bounded by one; all constants are uniform for
0<r<=1/4. Combining M8-M10 proves M3, for example with
c_(d,b)=c_ent/8 and a corresponding dimensional multiple of c_ent
for C_(d,b).

Finally, BRH's full-mark density domination is unchanged:
nu_sigma dominates a positive structural multiple of
r^beta kappa^sigma times the W-density. Since Bcal_r is
nonnegative, multiplying M3 by this domination proves M4.

## 5. Integrability and what was actually used

BRH's Section 8 already verifies the finite Gaussian source/fiber
norms, exact joint identities and finite broad Gaussian average
for every nonzero bounded f and every finite original mu. Those
hypotheses are precisely M1. M7 gives an additional finite bound
for the weighted base moment, including arbitrarily small I.

The colored moment M9 and M8 then imply the same legitimate
Fisher comparison as in BRH. One may first use positive regularized
features and finite source restrictions if desired; the exact
existing BRH passage, or the direct bounded-density argument M5,
supplies the stated generality. No unverified source-position
moment or lower colored-mass bound is introduced.

This corollary does not bound a rough source-dependent row's
covariance remainder. It changes only the mass error in the
constant-row independently relaxed reserve.

## 6. A useful Moreau specialization

For a Moreau slot with source exponent m=2/r and optimized source
s in [0,1], use f=s^m. Then F_max^r=(ess sup s)^2<=1, so U<=M.
Writing I=N_r(s), M4 may use the weaker convenient error

    C r^(1+beta)kappa^sigma I log(e M/I).             (M11)

If the native feature is b and the penalty is k>=1, testing the
source decision s=0 gives

    c[I+k int(b-s)^2dmu]<=c k int b^2dmu,
    c=(k+1)/k.

In particular

    I<=k int b^2dmu.                                 (M12)

The function x log(eM/x) is increasing for 0<x<=M. Thus any honest
upper bound B on k int b^2, truncated at M if necessary, yields
the explicit mass-sensitive defect B log(eM/B). This is a
same-prior bound. It is not a statement that the slot's Fisher is
bounded by its native mass without the retained entropy reserve.

