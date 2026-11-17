# One-projection time averages have a uniform Besov density

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **PAV27**, version 1.
Status: complete proposed actual-law auxiliary theorem; independent audit
requested. No time-retaining spacetime density or target theorem is claimed.

The inherited velocity-slab barrier and an off-resonant kinetic test give
more than a bound on one spatial Fourier frequency. For one fixed scalar
spatial projection, its time-averaged occupation has a positive-order L1
translation modulus, hence a uniformly bounded Lp density for some p>1.
Physical time is integrated against a fixed differentiable weight. That
restriction is material and is retained throughout.

## 1. Actual full-row law and the existing slab input

Let (X_t,V_t), 0<=t<=H, be an existing conservative kinetic semimartingale,
X_t=X_0+int_0^t V_s ds. Its velocity has no continuous martingale part and
has zero canonical drift under symmetric truncation. Its predictable
increment-even jump row satisfies, at every actual source before a
stopping time tau<=H,

    lambda<=q_t(w)=q_t(-w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.             (PAV1)

The row can depend on retained history. Every true stopping endpoint,
including an actual velocity overshoot, is retained. No law is rebuilt.
Let I be any immutable initial bit. It can be correlated with the initial
state and with the later predictable row. The uncolored assertion is the
same proof without the bit multiplier.

Fix a unit e in R^d and a real c in a fixed bounded interval. Assume the
initial velocity has a uniformly bounded q0 moment, for a suitable q0<sigma
strictly above the power p0 in the inherited VS barrier. Bounded initial
velocities or a Gaussian initial receiver suffice. The initial position
needs NO moment or density assumption.

VS1--VS3 of
`research/legacy-root/notes/undated/velocity_slab.md`, blob
`3f65b913c359299715b94c7002dc9d2f8d9a5619`, give an exponent beta>0 and

    E int_0^tau 1_(|e.V_t-c|<=r) dt <= C r^beta,
                                             0<r<=1.       (PAV2)

Its constants depend only on the structural bounds, H, the declared bound
on c and the initial moment. The same upper estimate holds for either
color by domination. VS proves the slab estimate using the projected
barrier (r^2+|e.v-c|^2)^(p0/2), p0<sigma, and the full lower stable tail.
The q0>p0 moment pays the true stopped endpoint. This proof does not apply
unchanged to a law whose large marks have been deleted; PAV1 retains the
FULL original row.

For a nonnegative eta in C^1([0,H]) define the finite scalar projected
occupation

    m_i(A)=E int_0^tau eta(t)1_(I=i)
                    1_(e.X_t-ct in A)dt.                 (PAV3)

Write Y_t=e.X_t-ct, so Y'=e.V-c. Constants below may depend on
||eta||_infinity and ||eta'||_1. A compactly supported time weight is
allowed but not required. The true initial and terminal time faces will
be included explicitly.

## 2. An off-resonant positive measure has a BV density

Choose a smooth function chi:R->[0,1], zero for |r|<=1 and one for
|r|>=2. For 0<delta<=1/2 put

    chi_delta(v)=chi((e.v-c)/delta),
    f_delta(v)=chi_delta(v)/(e.v-c),                      (PAV4)

with the smooth zero extension near e.v=c. Direct differentiation gives

    ||D_v^j f_delta||_infinity<=C_j delta^(-1-j), j=0,1,2,
    (e.v-c) f_delta(v)=chi_delta(v).                       (PAV5)

The actual FULL even generator obeys the uniform bound

    |L_(q_t) f_delta(v)|<=C Lambda delta^(-1-sigma).        (PAV6)

Indeed pair w and -w, use the second derivative in PAV5 for |w|<=delta,
and the supremum bound for |w|>delta. The two integrals are respectively
C delta^(-3)delta^(2-sigma) and
C delta^(-1)delta^(-sigma). Both tails are retained, and no first-moment
bound of the stable measure is used.

Define the positive off-resonant measure m_(i,delta) by inserting
chi_delta(V_t) into PAV3. For phi in C_c^infinity(R), the stopped product
formula for eta(t)phi(Y_t)f_delta(V_t), multiplied by the original bit,
gives EXACTLY

    int phi'(y) dm_(i,delta)(y)
      = E[1_(I=i) eta(tau)phi(Y_tau)f_delta(V_tau)]
        -E[1_(I=i) eta(0)phi(Y_0)f_delta(V_0)]
        -E int_0^tau 1_(I=i) eta'(t)phi(Y_t)f_delta(V_t)dt
        -E int_0^tau 1_(I=i) eta(t)phi(Y_t)
                                  L_(q_t)f_delta(V_t)dt. (PAV7)

Transport in Y contributes chi_delta phi' by PAV5. There is no derivative
of the measurable row. The stopped martingale is true: f_delta is bounded,
its small-jump square increment is integrable by PAV5, and all large marks
have finite intensity. Spatial localization is removed using the bounded
transport factor in PAV5. The actual terminal velocity is never replaced
by a clipped velocity.

Every term on PAV7's right is a finite signed measure acting on phi. Thus

    |D_y m_(i,delta)|(R)<=C_eta delta^(-N),
    N=1+sigma,                                           (PAV8)

where the initial/terminal contributions of order delta^(-1) are included
in this bound. A finite measure on R whose distributional derivative is
also a finite measure is a BV function times Lebesgue measure. One direct
proof is to convolve both measures with an approximate identity, use the
uniform L1 norm and variation bound, and take local BV limits; the measure
limit identifies the resulting density. Hence

    m_(i,delta)=rho_(i,delta)(y)dy,
    ||rho_(i,delta)||_1<=H||eta||_infinity,
    Var(rho_(i,delta))<=C_eta delta^(-N).                  (PAV9)

This is a complete spatial-frequency statement on this scalar projection,
not a bound whose constant counts Fourier modes.

## 3. Pay the discarded slab and obtain total-variation translations

The residual measure is positive and PAV2 implies

    ||m_i-m_(i,delta)||_TV
      <=||eta||_infinity E int_0^tau
                         1_(|e.V_t-c|<=2delta)dt
      <=C_eta delta^beta.                                 (PAV10)

Here ||.||_TV is the total mass norm of a signed measure; no factor-one-half
probability convention is being used. The BV translation inequality and
the triangle inequality give, for |h|<=1,

    ||T_h m_i-m_i||_TV
         <=C_eta[delta^beta+|h|delta^(-N)].                (PAV11)

Choose delta=|h|^(1/(N+beta)) for sufficiently small h, and use the total
mass bound for the remaining bounded h range. With

    eta_* = beta/(1+sigma+beta) in (0,1),

we obtain

    ||T_h m_i-m_i||_TV<=C_eta |h|^(eta_*).                 (PAV12)

This is uniform in the entire predictable full-row class with the stated
initial moment bound, in the original color, and in the spatial prior.
There is no conditioning on survival and no future event in a compensator.

Convolving m_i with a smooth probability approximate identity and integrating
PAV12 shows that the convolution converges in total variation at rate
C r^(eta_*). Since each convolution is absolutely continuous, so is m_i.
Write its density as rho_i. We have proved the concrete Besov bound

    ||rho_i||_1<=H||eta||_infinity,
    sup_(0<|h|<=1) |h|^(-eta_*)
                    ||rho_i(.+h)-rho_i||_1<=C_eta.          (PAV13)

No density was assumed before deriving the estimate.

## 4. An elementary Lp consequence and compactness

For every

    1<=p<1/(1-eta_*),

PAV13 implies a uniform bound ||rho_i||_p<=C_(eta,p). Here is a direct
proof that avoids importing an endpoint Besov embedding. Use Gaussian
mollifiers G_r of variance r^2. PAV13 gives

    ||rho_i-rho_i*G_r||_1<=C r^(eta_*).

The Gaussian semigroup identity gives

    rho_i*G_r-rho_i*G_(sqrt(2)r)
                  =(rho_i-rho_i*G_r)*G_r.

The left side therefore has L1 norm at most C r^(eta_*) and L-infinity
norm at most C r^(eta_*-1). Interpolation yields its Lp norm at most
C r^(eta_*-1+1/p). Summing the geometric scales r=2^(-j/2) is legitimate
precisely when eta_*-1+1/p>0. The coarse mollified density is in every
Lp by its finite mass. The resulting series converges in Lp and in L1
to rho_i, proving the claim.

In particular, for every nonnegative measurable F in L^(p')(R),

    E int_0^tau eta(t)1_(I=i)F(e.X_t-ct)dt
                          <=C_(eta,p)||F||_(p').          (PAV14)

This is a one-projection, fixed-time-weight source bound. It is not a
bound for a general F(t,x).

For a family with tight projected occupations, PAV13 also gives L1
precompactness of these densities. This follows by first using a common
compact spatial cutoff, then a common mollification scale via PAV13,
and then compactness of the bounded smooth convolutions on that compact
set. Thus weak convergence of this particular family of projected,
time-integrated measures upgrades to strong L1 convergence along a
subsequence. Tightness is an explicit premise; no spatial moment was
hidden in the translation estimate.

## 5. Limits and precise relation to earlier results

1. Physical time was integrated against eta in PAV3. The constants in
   PAV7 depend on its time derivative. The proof does NOT give a uniformly
   integrable density of dt Law(X_t), nor a fixed-time density, nor a bound
   uniform over arbitrary rapidly varying time tests. For example a measure
   dt delta_(x=t) has an absolutely continuous x marginal while remaining
   singular in spacetime. That illustration is not a native-law example.

2. Only one scalar projection e.X-ct is observed. Smooth densities of
   separate scalar projections do not imply a joint density in several
   spatial coordinates. No conditional velocity-spread statement given X
   is inferred from the unconditional slab input PAV2.

3. The actual natural Gaussian law does not satisfy PAV1's original even
   row bounds. Applying an equivalent original-law change can preserve a
   fixed zero event, but does not automatically preserve a uniform prelimit
   quantitative fidelity rate. PAV is directly available for the original
   full-row CPB/GSM laws and their designated existing original-law limits.

4. ASO/ACH/ABG already prove stronger conclusions for specified autonomous
   classes by additional clock or path arguments. PAV assumes no autonomy
   of the row but gives only the stated time-integrated projection estimate.
   It is not a new unrestricted Holder theorem or an enlargement of those
   inherited proper-class conclusions.

5. AFH's bound in
   `research/2026-11-14-continuation/notes/actual_spatial_fourier_decay_after_observation_time_averaging.md`,
   blob `f24368bf15fd78968162cf35c53affddc9630f0d`, controls L2 in observation
   time per Fourier frequency and does not yield an Lp spatial density by
   itself. PAV instead uses a real-space BV decomposition after a FIXED
   differentiable time average. Neither estimate subsumes the other's full
   time scope. The missing time-retaining same-clock communication remains.

The next actionable interface is to combine PAV's strong projection
compactness with a paid material-time estimate for the actual complete
scalar decoder. DPC27 identifies that temporal primitive term explicitly;
PAV does not bound it merely by changing to Fourier notation.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
