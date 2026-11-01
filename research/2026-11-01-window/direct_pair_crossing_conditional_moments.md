# Conditional moments and exponential bounds for actual crossing cohorts

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved actual-law conditional estimates. The basic exponential
bound uses upper activity only. The delayed small-window improvement
also uses lower-active conditional PTC. Neither estimate identifies an
arbitrary current crossing-source label with an earlier source tag.

The critical product source is
`carrier_packing_pair_trace_critical_power.md`, blob
`cdbcd4881298f109696a9eb5c22033c47f103713`, independently audited in
`direct_pair_crossing_time_frostman_audit.md`.

## PCM1. A nonnegative additive functional with conditional future control

Use D=X-X', W=V-V', and the bounded monotone transform
Y=psi_(2B)(V)-psi_(2B)(V'). Write

    Y=Y_0+N+Q,
    |Y|<=M_B,       |dQ/dt|<=C_B,
    d<N>/dt<=K_B.

For bounded stopping times S<=U<=T and an F_S-measurable real level z,
define the random nonnegative functional

    A_delta(S,U;z)
      =delta^(-1) integral_S^U
                        1_(z<D_t<z+delta)Y_t W_t dt.          (PCM1)

The conditional product identity gives

    E[A_delta(S,U;z)|F_S]<=C_0,
    C_0=2M_B+C_B T,                                         (PCM2)

uniformly in delta,z,S,U and the full actual history. The same level
is frozen throughout the functional. After an intermediate stopping
time it remains known, so PCM2 applies to every remaining piece.

Consequently, for every integer n>=1,

    E[A_delta(S,U;z)^n|F_S]<=n! C_0^n.                       (PCM3)

For a direct induction, write a_t for the nonnegative integrand and use

    (integral_S^U a_t dt)^n
       =n integral_S^U a_t (integral_t^U a_r dr)^(n-1)dt.

The earlier factor a_t is F_t-measurable; its predictable version is
obtained by using velocity left limits, which changes no dt integral.
Apply the inductive conditional future bound, then PCM2. Localization
and monotone convergence justify the calculation without assuming the
moments in advance. This is an elementary conditional additive-functional
argument and uses no Markov property.

It gives, for 0<=theta<C_0^(-1),

    E[exp(theta A_delta)|F_S]<=1/(1-theta C_0).              (PCM4)

## PCM2. An all-parameter exponential bound from bounded martingale jumps

There is also a bound for every theta>=0. Let F=F_(z,delta) be the
spatial ramp and put

    M_delta=integral_(S,U] F(D_t)dN_t.

The product identity gives pathwise

    A_delta<=2M_B+C_B(U-S)-M_delta.                        (PCM5)

The martingale M_delta has no continuous martingale part, its jumps
have magnitude at most L=2M_B, and its predictable bracket rate is at
most K_B. For |x|<=L,

    exp(-theta x)-1+theta x
       <=kappa_theta x^2,
    kappa_theta=[exp(theta L)-1-theta L]/L^2.

This follows by the exponential series and |x|^j<=x^2 L^(j-2).
Jump Ito and conditional Gronwall, first stopped and then passed to
the limit by Fatou, imply whenever U-S<=h,

    E[exp(-theta M_delta)|F_S]<=exp(kappa_theta K_B h).

Equivalently one may use the compensated-jump exponential
supermartingale and the deterministic upper bound on its cumulant.
Combining with PCM5 proves

    E[exp(theta A_delta)|F_S]
       <=exp[theta(2M_B+C_B h)+kappa_theta K_B h],          (PCM6)

for every theta>=0, uniformly in delta and z. The bounded transform
controls large velocity jumps, so no exponential or polynomial moment
of the original velocity has been assumed.

For a random F_S-measurable level, its ramp after S is a bounded
predictable parameterized integrand. Bounded simple-parameter
approximation proves the same identities. All constants are independent
of the realized level, allowing unbounded levels by truncation.

## PCM3. Weighted path events and the limitation of this conclusion

For any future event E, let p_E=P(E|F_S). Conditional Holder and PCM3
already give uniform bounds proportional to p_E^(1-1/n). More sharply,
fix theta>0 and let C_theta be the right side of PCM6. Conditional
Markov and layer-cake integration give

    E[1_E A_delta|F_S]
       <=integral_0^infinity min(p_E,C_theta exp(-theta u))du
       <=(p_E/theta)[1+log(C_theta/p_E)],                   (PCM7)

with the value zero when p_E=0. Thus small actual path-event
probabilities control these random crossing functionals.

This does not give arbitrary-source occupation domination. A Borel
source set may have very small occupation while a path visits it with
large probability; its crossing contribution can be concentrated during
those short visits. The zero-row FCS diagnostic has uniformly bounded
crossing functionals and still violates that source implication. The
distinction is not repaired by taking higher moments.

## PCM4. Lower-active delayed crossing traces have small-window moments

Assume now the positive stable lower floor. Let tau be a bounded source
stopping time, ell>0 a delay, and I=[tau+ell,tau+ell+h] an available
future interval with h<=1. Let z be F_tau-measurable and let
T_delta(tau;ell,h,z) be the bounded-patch, right-oriented p-power
pair tube trace defined in `direct_pair_crossing_conditional_restart.md`,
with p>=2. Define

    M(ell,h)=min(1,h^beta ell^(-(1+sigma)beta/sigma))+h.

Then for every integer n>=1,

    E[T_delta(tau;ell,h,z)^n|F_tau]
                          <=n! C_p^n M(ell,h),             (PCM8)

where C_p is structural and independent of delta, ell,h, and the
conditioned history (within the fixed horizon).

To prove this, first use the outgoing-segment argument from CPT:
the sum Z_y(S,U) of bounded-patch right-moving visit speeds at a level
y is bounded pathwise by liminf_(delta->0) A_delta(S,U;y). Conditional
Fatou and PCM3 give conditional n-th moments at most n! C_0^n.

For a fixed c>0, stop at the first visit to y in I with speed at least
c. On that event the sum of all subsequent such visit speeds is
bounded by Z_y starting at this stopping time. Its conditional n-th
moment is uniformly bounded. Before that first visit it contributes
zero. The lower-active first-visit estimate in the restart note gives

    E[Z_(y,c)(I)^n|F_tau]<=n! C_0^n C M(ell,h).

Decrease c to zero and use monotone convergence. On the bounded
velocity patch, the area-formula level weight W^(p-1) is at most
(2B)^(p-2)W. Finally, convexity gives

    [delta^(-1) integral_z^(z+delta) Z_y(I)dy]^n
       <=delta^(-1) integral_z^(z+delta) Z_y(I)^n dy.

Conditional Fubini proves PCM8, with the fixed first-visit constant
absorbed into C_p^n. This argument uses actual same-history restarts
and retains all crossings after the first. It does not impose a
future event inside martingale isometry or jump compensation.

For theta C_p<1, summing the moments with n>=1 also gives

    E[exp(theta T_delta)-1|F_tau]
                   <=M(ell,h) theta C_p/(1-theta C_p).      (PCM9)

## PCM5. Source-tagged annular cohorts retain these moment bounds

Let tau_i be first-particle jump triggers in A_r={r<=|w|<=2r},
with predictable source tags H_i=1_F(tau_i,X_tau_i,V_(tau_i-)).
Take ell=r^sigma and h=b r^(1+sigma), with r,b<=1, and retain only
triggers whose future windows are available. For arbitrary levels
z_i measurable at tau_i, conditional PCM8 followed by actual annular
compensation yields

    r^sigma E sum_i H_i
       T_delta(tau_i;r^sigma,b r^(1+sigma),z_i)^n
                            <=n! C_p^n b^beta R(F).         (PCM10)

The first-visit factor is b^beta, and the error h is bounded by it
because beta<1. The shell rate r^(-sigma) is canceled by the explicit
normalization. Constants are uniform in delta and r. Only H_i is
compensated, after the conditional moment bound has been applied;
the future random trace is never treated as a predictable source test.

PCM10 supplies L^n control for actual source-tagged delayed crossing
cohorts and every finite n. It remains a tagged-source result. Paying
an arbitrary source indicator evaluated at the later crossing itself
requires the separate diagonal source-control argument still missing
for the unrestricted lower-active class.
