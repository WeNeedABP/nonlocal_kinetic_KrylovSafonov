# Critical Gaussian sector moments from bounded endpoint cutoffs

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **GCM27**, version 1.
Status: auxiliary consequence of the audited GEL/GLG endpoint bounds;
independent audit requested. The unrestricted target remains open.

Write p_0=D+sigma and retain the actual Gaussian product cohort,
all original records, the full natural row, and its actual flag.
This note makes a fixed-dimension threshold explicit. It does not
identify a projected law with a lower-dimensional natural law.

## 1. Endpoint and maximal tails used

GEL27's bounded-cutoff argument gives, uniformly at deterministic
ages t in [0,H],

    P(|V_t|>r)<=C_H r^(p_0+2) exp(-2a r^2),     r>=r_0.   (GCM1)

GLG27 gives the distinct maximal estimate

    P(V_*>r)<=C_H exp(-a r^2),
    V_*=sup_(birth<=s<=t)|V_s|.                           (GCM2)

No exponent 2a maximal estimate is asserted. For each fixed b>=0,
choose L>sqrt(2) and split V_* at Lr. Gaussian tail integration in
GCM2 gives

    E[<V_*>^b; |V_t|>r]
      <=(1+Lr)^b P(|V_t|>r)+E[<V_*>^b;V_*>Lr]
      <=C_(H,b) r^(p_0+b+2) exp(-2a r^2).                 (GCM3)

Increasing r_0 absorbs the strictly faster second exponential. This
uses only a union bound and does not assume independence of the
endpoint and the maximum.

Consequently, for every rho>p_0+b+4,

    sup_t E[e^(2a|V_t|^2)<V_t>^-rho <V_*>^b]<infinity.  (GCM4)

Indeed the derivative of e^(2ar^2)<r>^-rho is bounded by
C r^(1-rho)e^(2ar^2) for large r. Layer cake with GCM3 leaves
the integrable power r^(p_0+b+3-rho). The compact region is paid
by the maximal polynomial moment. At equality the resulting
upper estimate is logarithmically divergent, so no endpoint
equality case is included.

## 2. Critical sector and full characteristic consequences

The GAC full matrix sector satisfies

    K(v)=m(v)^T Gamma(v)^-1 m(v)
            <=C e^(a|v|^2)<v>^-p_0,
    |m(v)|<=C e^(a|v|^2)<v>^(1-p_0),
    tr Gamma(v)<=C e^(a|v|^2)<v>^(2-p_0).                 (GCM5)

Thus GCM4 implies the deterministic-time critical estimates

    sup_t E[K(V_t)^2 <V_*>^b]<infinity   if p_0>b+4,
    sup_t E[|m(V_t)|^2 <V_*>^b]<infinity if p_0>b+6,
    sup_t E[(tr Gamma(V_t))^2 <V_*>^b]<infinity
                                             if p_0>b+8. (GCM6)

More generally an additional endpoint factor <V_t>^q in the first
line is allowed whenever p_0>b+q+4. These are true critical L2
statements with the displayed polynomial decay. They do not claim
E exp(2a|V_t|^2)<infinity, and they do not apply the natural generator
directly to that forbidden exponential test.

For example, if D+sigma>4, the time-integrated GSN sector L2 bound
has a deterministic-time counterpart. If D+sigma>8, the full drift
and quadratic characteristic have deterministic-time L2 bounds.
This improves a quantitative compactness modulus in that fixed
dimension; it is not a communication or density theorem.

## 3. Birth-anchored Student conditioning at the critical exponent

This subsection uses a Student observation solely to record the
exact endpoint improvement of GEL's existing clock. Let its exponent
be beta>m. The birth-anchor convolution comparison from BAM/GEL
weights a numerator by a fixed polynomial of the displacement
X_t-X_birth. Since that displacement is bounded by H V_*, GCM6
with b=beta gives

    E_i[K(V_t)^2 | Y_epsilon=y]<=C epsilon^-beta,
                                              p_0>beta+4,
    E_i[K(V_t)^2 |V_t|^2 | Y_epsilon=y]
                                <=C epsilon^-beta,
                                              p_0>beta+6. (GCM7)

The lower likelihood still comes from a bounded-displacement event
of positive probability, exactly as in BAM. First condition on the
true birth anchor inside the proof, then integrate its numerator and
denominator before taking the quotient. Neither the anchor nor S is
added to the observation. Constants in GCM7 retain the fixed profile,
age buffer, dimension, and Gaussian ground.

If p_0>beta+6, GEL's conditional color means satisfy |mu_i|^2<=C ell,
ell=1+log(1/epsilon). Hence for Z=b.(V-mu_i),

    E_i[K^2 Z^2 |Y]<=C epsilon^-beta ell |b|^2.

The exact binary residual split and Cauchy--Schwarz then give

    E_y[K Z_I^2]
       <=C epsilon^(-beta/2) ell^(1/2)
                         |b| (b^T W b)^(1/2).

GEL's same-output actual last-reset floor W>=c epsilon ell^-1/2 Id
therefore yields

    E[e^2 K]
       <=C epsilon^(-(beta+1)/2) ell^(3/4) R.             (GCM8)

For the binary residual part use E_i K<=C epsilon^-beta/2 and
tau^2 r<=R_y. For its slope part use b^T W b<=R_y. Thus GCM8
is the theta=1/2 endpoint of GEL's earlier theta>1/2 interpolation,
now valid under the explicitly stronger fixed-dimension inequality.

The full affine clock may use eta=(beta+1)/2 and the same all-m
accelerated observation schedule, with the log power 3/4 retained.
Its exact Student boundary debit (beta-m) Delta z is unchanged.
This sharpening does not remove that remaining observation loss
or prove a positive zero-noise face.

## Sources

- GEL27 v2, `joint_current_gaussian_endpoint_upgrade_and_linear_affine_clock.md`,
  blob `486f6907661add1641c6785cfb8a856c9f8c3af7`.
- GLG27, `root_localized_reciprocal_ground_change_and_gaussian_path_tails.md`,
  blob `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`.
- GAC27, `joint_current_gaussian_affine_matrix_sector_and_weighted_clock.md`,
  blob `c5ed7b56f27c1e7e12edbe338dce85758e9c38df`.
- BAM27, `audit_pressure_birth_anchored_student_conditional_moments.md`,
  blob `411ff2a60d1f636cd59959d7b51bb281222bd43a`.

The next question remains a signed joint Gaussian observation/force
identity. A finite critical moment is not a substitute for retaining
the same posterior weighting in that identity.
