# Moving velocity-frame symmetries without a frame-derivative bound

Date: 3 November 2026. Author: /root.
Status: complete proper-class candidate; independent reconstruction requested.
Abbreviation: MVF. The unrestricted target remains unresolved.

The fixed symmetry theorem BVS explicitly excluded matrices depending on
time or position. A stronger finite averaging identity cancels the new
quadratic terms. The remaining unbounded part of the linear drift is
skew-symmetric, so it cannot distort the velocity metric. This gives a
moving-frame extension with no bound on any derivative of the frame.

## MVF1. Exact extra assumptions and conclusion

Retain the authoritative bounded classical f, domains, increment-even
kernel, stable constants, bounded source and essential-norm conventions.
Write sigma=2s and q=1+sigma. Fix orthogonal matrices R_j and weights
p_j>=0 summing to one. Assume the two finite algebraic identities

    sum_j p_j R_j=0,                                      (MVF1)

    sum_j p_j R_j^T Q(R_j w)=0 for every w and every
    homogeneous quadratic vector map Q:R^d -> R^d.        (MVF2)

A homogeneous quadratic map has components
Q_a(w)=sum_(b,c) Q_(a,b,c) w_b w_c; its coefficients are arbitrary,
with the harmless symmetry Q_(a,b,c)=Q_(a,c,b).

Let b(t,x) and O(t,x) be C1 on the original equation base region,
with O orthogonal, |b|<=1/8 and ||D_x b||<=L. Assume that

    G(t,x,w):=f(t,x,b(t,x)+O(t,x)w)

satisfies G(t,x,R_j w)=G(t,x,w) for |w|<7/8 and every j.
No bound is imposed on b_t, O_t, or any spatial derivative of O.

Then there are beta>0 and C, depending only on d,s,lambda,Lambda,
such that

    ||f||_(C^(beta/q)(target))
      <=C(1+L)^(beta/sigma)(||f||_infinity+||h||_infinity).
                                                               (MVF3)

As in RCG/BVS, beta can be decreased to be below min(1,sigma).
The constants do not depend on the number of symmetries, their weights,
the individual matrices, or derivatives of the moving frame. The exact
solution identity and MVF1--2 are additional premises, not consequences
of the target's kernel assumptions.

In dimension two, the five rotations through angles 2 pi j/5,
j=0,...,4, with equal weights satisfy MVF1--2 and do not contain -Id.
Thus the theorem covers a spatially and temporally rotating fivefold
velocity pattern about b, without central inversion.

## MVF2. Full chain rule in the moving frame

At a fixed (t,x) put

    D=D_x b,
    a=O^T(b_t+D b),
    Omega=O^T(O_t+sum_i b_i partial_(x_i)O),
    Omega_i=O^T partial_(x_i)O,
    A=O^T D O+Omega,
    Q(w)=sum_i (O w)_i Omega_i w.                       (MVF4)

Differentiating O^T O=Id shows that Omega and each Omega_i are
skew-symmetric. The map Q is homogeneous quadratic in w; its size
may depend on the completely unbounded spatial frame derivatives.

For clarity, hold the PHYSICAL velocity v fixed while applying T.
Since w=O^T(v-b), differentiating O^T O=Id gives, at v=b+O w,

    T w=-O^T[b_t+(b+O w).D_x b]
         -O^T[O_t+(b+O w).D_x O]w
       =-a-Aw-Q(w).

Consequently the exact source identity is

    Tf(t,x,b+O w)
      =G_t+(b+O w).D_x G-[a+A w+Q(w)].D_w G.          (MVF5)

This includes every center and frame derivative. It uses no equation
or coefficient regularity. The transport sign is the original target's
plus-v spatial sign.

## MVF3. Average at actual symmetry sources

The R_j are fixed in the frame coordinates, so the exact symmetry of G
implies G_t(R_jw)=G_t(w), D_xG(R_jw)=D_xG(w), and
D_wG(R_jw)=R_j D_wG(w). Apply MVF5 at the actual physical velocities
b+O R_j w and average. MVF1 cancels both O R_j w.D_xG and
a.R_j D_wG. MVF2 cancels the ENTIRE quadratic contribution. The result is

    sum_j p_j Tf(t,x,b+O R_jw)
      =(partial_t+b.D_x)G-(Abar w).D_wG,
    Abar=sum_j p_j R_j^T A R_j.                        (MVF6)

In particular no spatial derivative of O remains except inside the
linear skew matrix contributed by Omega. This is an equality before
any inequality or absolute value is taken.

Write Sbar=(Abar+Abar^T)/2. Orthogonality gives

    Sbar=sum_j p_j R_j^T O^T [(D+D^T)/2] O R_j,
    ||Sbar||<=L.                                       (MVF7)

The skew part of Abar need not be bounded structurally and need not
vanish. No such bound will be used. For example rotations in dimension
two commute with the skew generator, so it would be incorrect to claim
that their average always removes Omega.

## MVF4. True tails and the common extremal interval

Use RCG's radial cutoff chi, equal to one on B_(13/16), supported in
B_(7/8), and set Ghat=chi G, extended by zero. It is invariant under
every R_j. Since O is orthogonal, the physical-to-frame mark change
preserves the original isotropic stable bounds and increment evenness
at EACH actual source. It does not equate different original rows.

For |w|<3/4 the physical source has |b+O w|<7/8. First discard the
true exterior at physical mark radius 1/16 with error C Lambda M,
where M=||f||_infinity. Only the continuous local velocity derivatives
are then used to promote the essential-source inequalities to every
source in this compact. Restore the bounded cutoff tail afterward.
This is exactly the RCG/VRH essential-norm argument, and orthogonality
does not change any radius or constant.

The isotropic extremal operators commute with R_j on Ghat. Averaging
the upper and lower inequalities separately, and using MVF6, yields

    M^-Ghat-H_* <= (partial_t+b.D_x)G-(Abar w).D_wG
                                      <=M^+Ghat+H_*,
    H_*=||h||_infinity+C Lambda M.                       (MVF8)

At these sources chi=1 on a neighborhood, so the displayed derivatives
of G and Ghat coincide. Frame derivatives at the discarded exterior
never appear. Bounded measurable exterior velocity values suffice.

## MVF5. Only the symmetric part controls the matrix flow

Follow x_s'=b(s,x_s) backward from a comparison point, on the same strip

    H0=min(1/16, log(51/50)/(1+L)).

Solve the ordinary matrix equation

    P_s'=-Abar(s,x_s)P_s,              P_t=Id.           (MVF9)

For each fixed strip all coefficients are continuous and bounded on
its compact path, since b,O are C1. Their individual bounds may be
arbitrarily large; existence is all that is needed from those bounds.
For every fixed vector y,

    d/ds |P_s y|^2=-2 <P_s y,Sbar(s,x_s)P_s y>.

MVF7 therefore implies

    e^(-L|s-t|)|y|<=|P_s y|<=e^(L|s-t|)|y|,
    ||P_s||, ||P_s^(-1)||<=51/50.                       (MVF10)

This is a singular-value estimate. It is valid without commutation in
time and without a bound on the skew part. Applying a norm Gronwall
estimate to the full Abar would introduce an unnecessary frame-speed
dependence and would not prove the stated theorem.

Now U(s,y)=Ghat(s,x_s,P_s y) has ordinary derivative exactly equal
to the middle expression of MVF8. Under the linear mark substitution
w=P_s z, the Jacobian and singular-value bounds give stable constants

    lambda_* =lambda (51/50)^(-(2d+sigma)),
    Lambda_* =Lambda (51/50)^(2d+sigma).                 (MVF11)

Increment evenness remains exact. The original time and position
dependence becomes arbitrary measurable time and velocity dependence
in this ordinary nonlocal parabolic extremal sandwich. No time
regularity of P or transformed coefficients is required by VRH.

## MVF6. Domain margins, quantitative estimate and original time bridge

Every RCG geometric buffer is unchanged: (51/50)(47/64)<3/4;
physical |v|<=9/16 gives |O^T(v-b)|<=11/16<23/32. The center flow
stays in the same spatial patch because |b|<=1/8. Orthogonal changes
of frame introduce no new spatial displacement.

Apply the audited ordinary parabolic estimate at radius

    r=min(1/512,(H0/2)^(1/sigma)).

Its rescaling gives a velocity beta-Hölder bound with constant
C[(1+L)^(beta/sigma)M+||h||_infinity], uniformly on the enlarged
physical interior patch used by RCG. At the final comparison time
P_t=Id, and O(t,x) preserves the distance between two physical
velocities. The same-time velocity estimate therefore has no frame
derivative in its constant.

Finally apply the inherited VM25/VSI velocity-to-joint interpolation
to the ORIGINAL kinetic equation for f. This supplies the Euclidean
beta/(1+sigma) estimate MVF3. It is important that this step does not
compare G or U at two moving-frame times: doing that would reintroduce
O_t or D_x O. The original-equation interpolation already has the
required physical transport and true-tail bounds.

## MVF7. The fivefold example and the precise novelty boundary

For R(theta) in dimension two, each matrix entry is a linear
combination of exp(i theta) and exp(-i theta). Averaging at the five
angles 2 pi j/5 kills frequencies +1 and -1, proving MVF1. Every
entry of R(theta)^T Q(R(theta)w) is a cubic polynomial in those
entries. Its frequencies belong to {-3,-1,1,3}; none is a multiple
of five. Their averages are zero, proving MVF2 for every quadratic Q.
No member is -Id because pi is not a multiple of 2 pi/5.

For comparison, threefold rotation satisfies MVF1 but can retain a
cubic frequency. BVS's fixed-frame threefold example is valid; MVF
does not extend it to an arbitrary moving frame by this argument.
The central-inversion pair automatically satisfies MVF2, but in that
case the physical symmetry is frame independent and RCG already applies.

Exact dependencies read and used:

- BVS, root_balanced_velocity_symmetry_holder.md,
  39db3185418fc75846af293c9901400f910e18fa, with independent receipt
  counter_audit_balanced_velocity_symmetry.md,
  5a07b3ed1b5a69dbb634c40ef1b2e0002211eddb.
- RCG, root_reflection_center_graph_holder.md,
  b8c41cd05eab40f9d0088b3f62fd8ec48707d37d, and its complete ordinary
  estimate, true-tail localization and inherited VM25 dependencies.

The new content is the complete moving-frame chain rule, its quadratic
averaging cancellation, and replacing the full matrix bound by its
symmetric-part bound. The general solution lacks these exact symmetry
identities, so the unrestricted mathematical target is still open.

## Post-audit scope clarification

The theorem above was independently reconstructed at frozen blob
f8d40d09da8b99a9385b266c15641b782f132afc in
counter_audit_moving_velocity_frame.md. No analytic assertion above is
changed by this addendum. In dimension two, conjugating C3 or C5 by
an orthogonal frame leaves the same cyclic group as a set. The moving
fivefold example therefore does not, by itself, enlarge the fixed-frame
symmetry class. The separate TFD note
counter_tangential_frame_divergence_holder.md proves the sharper
tangential-quadratic criterion, the divergence-only planar conclusion,
and a genuinely moving tetrahedral example. DVS separately treats
all-dimensional simplex symmetry and a one-sided divergence bound.
