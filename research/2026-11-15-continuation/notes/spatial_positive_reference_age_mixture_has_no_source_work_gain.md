# A positive velocity-age mixture has the same source/work scale

Date: 2026-11-15 UTC. Author: `/root/spatial_trace`.
Abbreviation: **PAM**, version 1.
Status: proved calibration of the BSL kernel and BSA comparison;
independent audit requested. The actual spatial increment remains open.

This note answers one limited parameter question. On a small source-age
block, averaging the positive velocity smoothing age can enlarge the
explicit ballistic source floor. It enlarges the paid future-curvature
coefficient by the same factor. This calculation neither rules out a
signed parameter identity nor bounds the actual spatial remainder.

## 1. Separated compact geometry and exact kernel

Use the natural Student ground and true product receiver

    g(v) ~ <v>^(-d-sigma),
    eta(v) ~ <v>^(-2d-2sigma),       0<sigma<2.

Fix compact source and output position sets K_x,K_y of positive finite
size, with

    0<delta <= |y-x| <= D<infinity
                    for all x in K_x, y in K_y.             (PAM1)

Fix a compact receiving velocity set K_z of positive Lebesgue measure.
Let the physical age satisfy `h<=u<=2h`, with h sufficiently small
depending on these fixed sets. The inverse ballistic source velocity is

                         v_*=(y-x)/u.

Hence `c/h<=|v_*|<=C/h`, and `|v_*-z|~1/h` uniformly for z in K_z.
Choose one auxiliary receiving ball `Omega_h=B_(C_0/h)` large enough
to contain all these v_* with a unit buffer, as well as K_z.
This is solely the domain of a positive reference average; it does not
truncate the physical process, its receiving marks, or its curvature.

For reference age `h<=a<=1`, define

    Z_(a,h)(v)=int_(Omega_h) p_a(v-z)g(z)dz,
    Fbar_(a,h)(t,y,v)=
       Z_(a,h)(v)^(-1) int_(Omega_h) p_a(v-z)g(z)F(t,y,z)dz.

The exact BSL source density, before integrating the original source
position/birth measure, is

    K_(a,u,h)(x;y,z)
       =u^(-d) eta(v_*) p_a(v_*-z)g(z)/Z_(a,h)(v_*).
                                                               (PAM2)

No original birth time or initial velocity is relabeled in this formula.

## 2. Uniform two-sided scale of the source kernel

The following constants are uniform in h,u,a and the displayed compact
variables. They may depend on the fixed sets, dimension, order, and
Student parameters. First,

                         Z_(a,h)(v_*) ~ g(v_*).                (PAM3)

For the upper bound, extend the nonnegative integral to all velocities
and use `P_a g<=C g` for `0<a<=1`. For the lower bound, integrate on
`|z-v_*|<=1`, which lies in Omega_h. The ground is comparable to
g(v_*) there, and the stable law puts a uniformly positive mass in
the unit ball for all `a<=1`. Thus no growing-ball loss occurs.

Stable two-sided kernel estimates, and `|v_*-z|~1/h`, give

    p_a(v_*-z) ~ a h^(d+sigma),
    g(v_*) ~ h^(d+sigma),
    eta(v_*) ~ h^(2d+2sigma).

Together with `u~h` and the positive upper/lower bounds for g on K_z,
these prove

              c a h^(d+2sigma) <= K_(a,u,h)(x;y,z)
                                  <= C a h^(d+2sigma).         (PAM4)

This is a separated-source calibration. It does not claim the same
scale when y approaches the source position x.

Let rho_h be ANY probability measure on `[h,1]` and write

                            abar_h=int a rho_h(da).

The exact positive mixed source kernel is the rho_h integral of PAM2,
so PAM4 yields

             K_(rho,u,h)(x;y,z) ~ abar_h h^(d+2sigma).          (PAM5)

For a common observation-time block of length comparable with h and
retained two-color source masses at least m_h on the corresponding
birth strip, the BSL argument therefore gives a common floor of size

                  c m_h abar_h h^(d+2sigma).                  (PAM6)

The parameter m_h is retained. If the original birth-time strip is
shrunk with h, this note does NOT assert a uniform positive native
lower bound on its mass. PAM6 is the per-source-mass kernel calculation.

## 3. The actual work coefficient has the same age factor

Let H be a nonnegative Bellman error field with the exact native
conditional estimates, at a genuine source S,

    E[H(t,Z_t)|F_S] <= C H(S,Z_S),
    E[int_S^(S+2h) A_g H(t,Z_t)dt |F_S]
                                      <= C H(S,Z_S).           (PAM7)

The complete curvature `A_g` is the BSA/NGB centered object. The
conditional estimate is on the actual full natural continuation.

The receiving reference estimate used in BSA is, uniformly for
`a<=1`,

                 Hbar_(a,h) <= C[H+a A_g H].                   (PAM8)

On NMO's good actual oscillation event,
`|V_(S+u)-V_S|<=A u^(1/sigma)` for `u~h`. Since `a>=h`, the
relative velocity-kernel derivative bound gives one structural
comparison factor, at most
`exp[C A(u/a)^(1/sigma)]<=exp[C A 2^(1/sigma)]`.
NMO is uniform over all source velocities, including the `1/h`
velocities in PAM2. Receiving and true spatial validity buffers
are selected for the fixed h before the native approximation index.

Repeating BSA with reference age a and physical-time averaging scale h
therefore gives

    ballistic_test_a(H)
       <= C(1+a/h) H(S,Z_S) + C X_(a,h)(H)
       <= C(a/h) H(S,Z_S) + C X_(a,h)(H),             h<=a<=1.   (PAM9)

The factor a/h is literal: the reference receiving inequality supplies
`a A_gH`, and the time average divides by h. The complete future
curvature in PAM7 is already integrated in physical time. Neither a
new receiving trace nor an independent residual path is used.

For the mixed positive field

                    Hbar_(rho,h)=int Hbar_(a,h) rho_h(da),

PAM8 integrates to `C[H+abar_h A_gH]`, and the same uniform velocity
comparison remains valid. Thus the direct mixed-field BSA proof gives

    ballistic_test_rho(H)
       <= C(abar_h/h) H(S,Z_S) + C X_(rho,h)(H).                (PAM10)

Here X_(rho,h) is the same actual spatial square-root increment as
BSL10, formed from the MIXED field and the unchanged good event and
future paths. It is not replaced by a field chosen separately for
each actual trajectory.

There is also the useful one-sided inequality

                    X_(rho,h) <= int X_(a,h) rho_h(da).         (PAM11)

Indeed `(sqrt(A)-sqrt(B))^2=A+B-2sqrt(AB)` is jointly convex in
nonnegative A,B; apply Cauchy--Schwarz to the mixed cross term.
This may help if an additional estimate on the actual remainders is
available. It is not an upper bound in terms of native work alone.

## 4. Exact consequence and its limit

Combining PAM6 and PAM10 for the same two-color field and source
weights gives the calibrated ledger

    c m_h abar_h h^(d+2sigma)
       <= C(abar_h/h) d_h + C[X_(rho,h),0+X_(rho,h),1].          (PAM12)

Here d_h is the actual complete source-potential error of PAM7 on
that retained birth family. Dividing by `abar_h/h` shows

    c m_h h^(d+2sigma+1)
       <= C d_h + C(h/abar_h)[X_(rho,h),0+X_(rho,h),1].          (PAM13)

Thus the source-floor/paid-work ratio is the SAME for every positive
reference-age mixture on `[h,1]`. A logarithmic mixing density does
not supply a logarithmic gain in this ratio. Taking a single age h
and taking a single age one are the two endpoint examples of the
same calculation.

This is not an obstruction to a signed age/transport identity, nor to
a proof that the particular mixed remainder is smaller. It only
prevents counting the increase of the positive source floor without
the matching increase of its actual curvature coefficient. The exact
remaining obligation is still an estimate for the native spatial
increment, or a signed identity that pays it on the same occupation law.

## Exact inputs

- BSA, `spatial_age_averaged_velocity_alignment_and_remaining_position_increment.md`,
  blob `de6a219ccfe3f6e143b45888a8a9f766393c4534`; independent audit
  `../audits/alternate_audit_age_averaged_velocity_alignment.md`,
  blob `79dbd0e33771aa703dc49e4e7f505740f75c7c05`.
- BSL, `spatial_all_dimensional_ballistic_source_floor_for_the_same_smoothed_field.md`,
  corrected v1 blob `bcd35c4f6fb5c09314a1252887a9dc293855616a`; audit
  `../audits/alternate_audit_all_dimensional_smoothed_ballistic_source_floor.md`,
  blob `6cf999ee0368e71f8fe330b76bd2d2e7eb2d69da`.
- NMO, `alternate_natural_small_scale_maximal_bound_uniform_in_velocity.md`,
  blob `59ed9f40f7a93c23bfb906d97918acde30c1ba57`; audit
  `../audits/spatial_audit_natural_uniform_small_scale_maximal_bound.md`,
  blob `6ff1f16a2c44167c7f993096f1ebc6358f2e14d4`.
- Stable kernel and Student ground estimates are the same exact SVS
  estimates used and audited in BSA; no large-mark physical cutoff is
  introduced by Omega_h.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
