# Native KKT gradients, compatible kinetic geometry, and a controlled fast-noise dilation tail

Date: 2026-11-18 UTC. Author: /root/forecast_energy.
Identifier: **FKG30**, version 1.
Status: proposed complete auxiliary estimates and a compatible conditional
variant of FGH30. Independent audit requested. The moderate-noise native
dilation/reserve comparison remains unproved.

The active fixed deadline is 2026-11-18 22:15:50 UTC. This source is preserved
directly through GitHub because the execution filesystem is unavailable.

## 1. Work on the actual alive original-color bands

Use FGH30's SAME RHI folded law, immutable bit and first-own-gray/true-box
stop. At every live sender,

    I=0 => W<g_stop,
    I=1 => W>1-g_stop,
    g_stop+(delta+eta)<=1/2.

For every a in [-eta,delta+eta], the lower-color loss is therefore only

    x0(a,W)=(a-W)_+,

and the upper-color loss is only

    x1(a,W)=(delta-a+W-1)_+.

There is no hidden opposite hinge at an alive sender. Put

    q>=3 an integer,
    ell_i=2^(q-1)(xi/delta)^q,
    ui=2^(q-1)(xi/delta)^(q-1).                      (FKG1)

The raw label derivative has magnitude (q/delta) ui.
Let O=dist(W,[0,1]).

Let G(y,z)>0 be ANY common positive observation kernel normalized by
integral G(y,z)dy=1. It need not be a Gaussian or a convolution.
Define the actual minimum-risk decision by

    a_y minimizes sum_i integral ell_i(a,W(z)) G(y,z) mu_i(dz)

over [-eta,delta+eta]. The measures mu_i are the actual alive original-color
submeasures, without a reweighting or normalization. A measurable minimizer
may be selected. If the risk is zero, its q-power first variation is zero.

Only OUTER POWER p=1 is used in the kernel-uniform estimates below. A varying
factor B(y)^(p-1) for p<1 cannot be inserted for free.

## 2. Exact paired power bound and the KKT balance

For any opposite-color pair on which both xi are positive,

    x0+x1=delta-W0+(W1-1)<=delta+O0+O1.

Thus, also when one of the xi vanishes,

    u0 u1
       <=[1+(O0+O1)/delta]^(2(q-1))
       <=Theta0 Theta1,
    Theta_i=(1+2Oi/delta)^(2(q-1)).                  (FKG2)

The factor 2 in Theta is convenient for boundary decisions. It is harmless
in the paired estimate.

At a fixed output set

    Hi=integral ui G dmu_i,
    Fi=integral Theta_i G dmu_i.

The KKT conditions give

    interior decision: H0=H1;
    left endpoint a=-eta: H0>=H1;
    right endpoint a=delta+eta: H1>=H0.               (FKG3)

All factors q/delta cancel from these comparisons. They are the true
decision derivatives, including the constrained endpoints.

## 3. A uniform backprojected gradient estimate, including rare channels

Let fi(y,z)>=0 be any measurable test for color i. On an interior decision,
write H=H0=H1. If H=0 the gradient term is zero. Otherwise FKG2 implies

    ui(z) H <=Theta_i(z) F_(1-i).

Cauchy--Schwarz in the original color measure then gives

    [integral fi ui G dmu_i]^2
       <=[integral fi^2 ui G dmu_i] H
       <=F_(1-i) integral fi^2 Theta_i G dmu_i.       (FKG4)

Exactly the same estimate holds at a boundary for the color whose gradient
mass is SMALLER, by H_i/H_(1-i)<=1.

At the left endpoint, the remaining lower-color gradient is supported on
W0<-eta, and x0<=O0. Hence

    u0<=(2O0/delta)^(q-1)<=Theta0^(1/2).

The joint-measure Cauchy bound controls that color directly. The right
endpoint is reflected. After splitting the output space into the three
decision regions and integrating FKG4, one obtains, for example,

    integral dy integral fi ui G dmu_i
       <=[sqrt(M_(1-i))+sqrt(m_i)] sqrt(K_i(fi)),     (FKG5)

up to an inessential fixed factor for the partition, where

    m_i=mu_i(total),
    M_i=integral Theta_i dmu_i,
    K_i(fi)=integral dy integral fi(y,z)^2 Theta_i(z)G(y,z)dmu_i(z).

This holds for arbitrary current priors and arbitrarily rare posterior
channels. There is no 2^q loss, output-density floor, or inverse minority
mass. It is specifically a consequence of the true minimizing decision.
It is not valid for an independently selected decision.

For a test depending only on the original state, K_i(fi)=E_(mu_i)fi^2 Theta_i.
For tests depending on observation noise, their actual kernel second moment
remains in K_i. No conditional posterior tail bound is assumed.

## 4. The finite-power raw-tail payment is uniform

Use the actual high-moment estimate established from AHB in FGH30:

    E O^k <=(C alpha k)^k

for k alpha<=beta/2 after the fixed-alpha classical limit.
Take q=ceil(c log L), delta=D alpha log L, L=log(1/alpha), and define

    kappa=q alpha/delta.

If c/D is sufficiently small structurally, then for all small alpha,

    E Theta_i<=C,
    E[O_i^2 Theta_i]<=C alpha^2.                    (FKG6)

Here is a finite-moment proof that does NOT assume an exponential moment.
Let N=2(q-1). Expand

    (1+2O/delta)^N
       =sum_(k=0)^N binom(N,k) (2O/delta)^k.

For k>=1, binom(N,k)<=(eN/k)^k and the actual k-th moment bound give an
upper bound (C' N alpha/delta)^k for each expectation. A small structural
bound on kappa makes this a summable geometric series. For O^2 Theta,
use the (k+2)-th moment. Its kth summand is bounded by

    C alpha^2 (k+2)^2 (C'' N alpha/delta)^k,

again summable. The condition (N+2)alpha<=beta/2 holds eventually.

It would be INVALID to replace this proof by E exp(c O/alpha)<infinity:
the genuine raw range has a factor R^alpha and only a polynomial phase tail.
The finite-power estimate above keeps the full original tail.

Combining FKG5--6 gives the scale-uniform undershoot price

    integral dy integral O_i ui G dmu_i <=C alpha,
    (q/delta) times that quantity <=C kappa.          (FKG7)

More generally, if fi=O_i Psi(N) and the observation is an independent
normalized-noise channel, then

    (q/delta) integral fi ui G dmu_i dy
                            <=C kappa ||Psi||_(L2(kernel)). (FKG8)

This retains the actual noise moment and is useful when Psi is a polynomial
or a truncated noise score.

### A precise static clipping consequence

Interpolate the actual raw W to clip_[0,1]W at fixed original measures.
The alive own-color bands remain valid, the overshoot decreases, and the
label derivative is bounded by FKG7 along the interpolation. Therefore

    |E_q(raw W;G)-E_q(clip W;G)|<=C kappa             (FKG9)

for the integrated minimized power risk with outer p=1, uniformly in G.

This is a STATIC estimate at each observation. It does not imply a free
bound on a physical-time derivative, a receiving current, or a scale
derivative. Such derivatives must still be kept in an exact signed ledger.

## 5. An additional static comparison with the immutable bit

For exact bit labels the minimized normalized power risk is

    H_q(P0,P1)
      =2^(q-1)[P0^(-1/(q-1))+P1^(-1/(q-1))]^(1-q).   (FKG10)

It is concave, homogeneous of degree one and at most sqrt(P0 P1).
Its partial derivatives obey

    partial_(P0) H_q<=sqrt(P1/P0),
    partial_(P1) H_q<=sqrt(P0/P1).                    (FKG11)

For example the first derivative is
2^(q-1)/(1+x)^q, x=(P0/P1)^(1/(q-1)).
The inequality follows from
(1+x)^(q-1)>=2^(q-1)x^((q-1)/2), leaving a factor 1/(1+x)<=1.

Consequently deleting total original-color mass m from the bit experiment
changes its integrated risk by at most C sqrt(m), uniformly in q and in
the common normalized kernel. Integrate the displayed derivative in one
density and use integral sqrt(P_other Delta P)<=sqrt(m_other Delta m).

On the alive clipped law, write Y_i=|clip W-I|. Native fidelity gives
E Y_i<=C alpha. Delete only the points with

    Y_i>epsilon delta/q,

whose total mass is at most C kappa/epsilon. On the retained set, if the
decision lies in [delta/4,3delta/4], each raw distance is at least its bit
distance times (1-4epsilon/q). Outside this interval the smaller bit loss
has integrated normalized size at most C 2^(-q), while the larger one has
the same relative lower bound. Decisions outside [0,delta] are easier,
since only the larger bit loss is nonzero.

Thus, for small epsilon and q>=3,

    0<=E_q(bit;G)-E_q(clipped W;G)
       <=C[epsilon+sqrt(kappa/epsilon)+2^(-q)].       (FKG12)

The upper comparison is monotonicity of the two own-color distances.
Choosing epsilon=kappa^(1/3), then using FKG9, proves

    |E_q(raw W;G)-E_q(bit;G)|
                         <=C kappa^(1/3)+C 2^(-q).   (FKG13)

This is again static and uniform over the observation. It does not by
itself overcome an accumulated small-scale clock.

## 6. Use a compatible kinetic Gramian

The diagonal scale used for FGH30 is comparable to the correct kinetic
scale but its derivative acts in directions unavailable to a single
instantaneous physical mark. A compatible replacement is

    D_r=(r I_d,I_d)^T,
    Gamma_r=int_0^r s^(2/sigma-1) D_s D_s^T ds.       (FKG14)

Its blocks are

    Gamma_xx=r^(2+2/sigma)/(2+2/sigma) I_d,
    Gamma_xv=r^(1+2/sigma)/(1+2/sigma) I_d,
    Gamma_vv=r^(2/sigma)/(2/sigma) I_d.

It equals S_r Gamma_1 S_r for FGH's S_r, and

    Gamma'_r=r^(2/sigma-1)D_r D_r^T,
    D_r^T Gamma_r^(-1)D_r=(2+4/sigma)r^(-2/sigma)I_d. (FKG15)

The last formula follows by explicitly inverting the displayed 2-by-2
scalar block matrix. Thus all fixed-scale shift, derivative and fine-face
estimates in FNH/FGH persist with structural constants, while the
dilation derivative is now in exactly the true physical mark direction.

For a radial kernel k(z)=kappa(|z|^2), put

    G_r(Y)=det(Gamma_r)^(-1/2) k(Gamma_r^(-1/2)Y),
    z=Gamma_r^(-1/2)Y,
    B_r=r^(1/sigma)Gamma_r^(-1/2)D_r,
    Q=d(1+2/sigma).

Then B_r^T B_r=(2+4/sigma)I_d and the EXACT identity is

    r partial_r log G_r
      =-Q-[kappa'(|z|^2)/kappa(|z|^2)] |B_r^T z|^2. (FKG16)

The center is the same future free chart Xi_t=(X_t+rV_t,V_t).
No fictitious spatial jump or frozen transport remainder is introduced.

## 7. Exact fast/Student split of the compatible dilation

For the scaled mixture k_epsilon=(g+epsilon j)/(1+epsilon), with
g=C_a exp[-(1+|z|^2)^(a/2)] and j=C_m(1+|z|^2)^(-m), let

    omega(z)=g(z)/(g(z)+epsilon j(z)).

Then FKG16 becomes

    r partial_r log G_r
      =-Q
       +omega (a/2)(1+|z|^2)^(a/2-1)|B_r^T z|^2
       +(1-omega)m |B_r^T z|^2/(1+|z|^2).            (FKG17)

The Student term is at most m(2+4/sigma), a structural multiple of the
risk. Only the fast term has an unbounded scaled-coordinate factor.

Moreover

    G_r omega
      =det(Gamma_r)^(-1/2) g(z)/(1+epsilon).          (FKG18)

The small polynomial component does not insert an inverse epsilon into
the actual fast dilation.

## 8. A prior-uniform quantitative fast-noise tail estimate

Use outer p=1 and the same current minimizing decision as sections 1--3.
Let Dil_fast,>R be the NONNEGATIVE contribution of |z|>R to the fast part
in FKG17, integrated against the actual powered native loss. For R>=2,

    Dil_fast,>R(t)
       <= C(1+eta/delta) r^(-1) exp(-c R^a).         (FKG19)

Constants are uniform in the original priors, q, epsilon, alpha and the
observation age, provided the small-kappa moment hypotheses hold.

Proof: write the loss as ell_i=ui Ai with Ai=xi/delta. It is bounded by
Ai<=1+eta/delta+Oi/delta. Apply FKG5 with

    fi=Ai Psi_R(z),
    Psi_R(z)=omega(z)(a/2)(1+|z|^2)^(a/2-1)
                                |B_r^T z|^2 1_(|z|>R).

The noise second moment in K_i satisfies, using FKG18,

    integral k_epsilon(z) Psi_R(z)^2 dz
       <=C integral_(|z|>R) g(z)(1+|z|)^(2a) dz
       <=C exp(-c R^a).

The latent factor is bounded by
E[(1+eta/delta+O/delta)^2 Theta]<=C(1+eta/delta)^2,
using FKG6 and alpha/delta<=C/q. Cauchy in FKG5 proves FKG19.
This proof keeps the normalization 2^(q-1) through the KKT identity;
discarding the optimizer would lose that normalization.

For the fine floor r_f=L^(-sigma K) and any fixed time-weight exponent
gamma, choose R_L by R_L^a=C_tail log L. Taking C_tail sufficiently large,
the horizon integral of r^(-gamma) Dil_fast,>R_L tends to zero, since

    integral_(r_f)^H r^(-gamma-1)dr
          <=C_gamma(1+r_f^(-gamma))

(with the logarithmic interpretation at gamma=0). The remaining fast
dilation is therefore confined to the actual moderate-noise region

    |z|<=C (log L)^(1/a),                            (FKG20)

with physical marks of size comparable to r^(1/sigma)|z|.

This is a genuine quantitative reduction. It does NOT assert that the
remaining contribution in FKG20 is paid by native work.

## 9. Optional fixed heavy component: remove its dilation altogether

There is a second compatible observation worth keeping separate. Let

    G_r^mix(Y)=[g_(Gamma_r)(Y)+epsilon j_fixed(Y)]/(1+epsilon), (FKG21)

where j_fixed is one smooth positive Student density in the unscaled
future free chart, independent of r. Both summands are normalized.
The heavy component carries the SAME actual particle loss; it is not a
refitted population or a deterministic loss added to a particle.

Now only the fast summand is differentiated:

    partial_r G_r^mix
       =(1+epsilon)^(-1) partial_r g_(Gamma_r).        (FKG22)

Thus the full auxiliary dilation is the centered fast expression

    r^(-1) integral actual native risk weight times
      [ (a/2)(1+|z|^2)^(a/2-1)|B_r^T z|^2-Q ]
                                      g_(Gamma_r)/(1+epsilon). (FKG23)

There is no positive Student-dilation clock. Its fine-face contribution is
at most epsilon times the actual q-th loss moment, hence is still paid by
choosing epsilon=L^(-B_mix) sufficiently small.

The full-mark Fenchel estimate remains valid uniformly on
r_f<=r<=H<=1 in the FGH schedule. In normalized fast coordinates,
the log shift still has the uniform bound C|h|^a; the alternative
polynomial ratio now costs

    log(1/epsilon)+Q log(1/r)+C+2m log(1+|h|).

Since log(1/r)<=sigma K log L and q=c log L, this is a fixed-ratio version
of FGH19. Its annulus-first proof gives a structural asymptotic mark
constant once all schedule constants are fixed and alpha is sufficiently
small. The threshold can depend on B_mix,K,c. No derivative of epsilon
is taken in physical time.

The fast-noise estimate FKG19 also remains valid: the exact identity
G_mix omega=g_(Gamma_r)/(1+epsilon) and the finite-noise second-moment
calculation are unchanged. This variant does not itself establish a
sign for FKG23.

## 10. Conditional native ledger and the precise remaining task

All FGH source, coarse, fine and true-exit estimates extend to outer p=1:
the output multiplier is one, the fixed reference is unnecessary, and
the same polynomial-log errors remain a positive power of alpha after
every declared fine-clock weight. One may retain a harmless deterministic
output padding while deriving identities and remove it; no singular
outer-power derivative is needed.

For the scaled mixture in section 7, absorb its bounded Student term into
a structural clock. For the fixed-heavy mixture in section 9, retain the
centered expression FKG23 directly. The genuine native RHI plus power
Fenchel reserve is EXACTLY FGH23 and is not spent a second time.

After FKG19 the unresolved sufficient inequality is the signed,
horizon-weighted comparison of that retained reserve with the moderate-noise
compatible fast dilation in FKG20 (and the favorable normalization term
when retained). It must hold on one actual native folded law and one true
stop over the fixed physical strip.

Raw receiver range caps give additional exact Fenchel surplus when the
unconstrained minimizer A'=A(G/G')^(1/(q-1)) lies outside the actual range.
Those constraints and the actual curvature budget may be used next.
The present source does not claim they already pay the moderate-noise
term. A pointwise scaling diagnostic at fixed physical separation must
not ignore that the fast component dominates only up to
|z|^a of order log L; beyond that region the Student component dominates.

## 11. Provenance and audit scope

Inputs read in full at use points:

- FNH30 v1: dea844896c405a7027642b6d49dd67c5190eb1f7.
- FGH30 v1: e61dc208dbad20ff12859e70775cae676b2cba4b.
- RHI28 v1: 7b8cb6108da54d0dbe763823c233e2c02f381f58.
- RHI independent audit: d8097c88e0ec4f3275ecc2d448f3566360e0f30e.
- AHB exact full-tail range and maximal moment:
  1f03dfed40ed048469ae409ca9921d6bc36be82c.
- CPB v2 true classical folded law and fidelity:
  9c264371414cff9e6206dfe9c9abb6c36147c00d.

The new proved-content candidates are the constrained KKT gradient estimate
FKG5, finite-power uniform native payments FKG6--9, static bit comparison
FKG13, exact compatible geometry FKG14--18, and fast-noise tail estimate
FKG19. The fixed-heavy variant is a precise compatible observation with its
declared mark/fine interfaces. The moderate-noise signed native current
remains a real obligation, and the authoritative target is unresolved.
